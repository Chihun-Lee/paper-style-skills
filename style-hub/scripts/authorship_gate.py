#!/usr/bin/env python3
"""저자 게이트 골격 — own/foreign/AI 판정 (파이프라인에서 가장 중요한 단계)

이 파일은 개인정보를 제거한 골격이다. 아래 <꺾쇠> 부분을 본인 환경으로 채운다:
  - OWN_NAMES: 본인 이름의 여러 표기 (한/영/이니셜)
  - COLLAB: 협업자 이름 명단 (파일명·문서 메타데이터 블랙리스트)
  - FOLDER_RULES: 내 아카이브의 폴더 → 저자 판정 규칙

판정 순서(위에서 걸리면 확정): 문서메타 → 출판사PDF → 파일명 협업자 →
파일명 본인 → 폴더규칙 → (남으면 LLM 폴백 대기열).
"""
import os, re, json, zipfile, unicodedata
from collections import Counter

nfc = lambda s: unicodedata.normalize("NFC", s)

# ── 본인 환경으로 교체 ─────────────────────────────────────────
OWN_NAMES = ["<본인이름_한글>", "<본인이름_영문>", "<이니셜>"]
COLLAB    = ["<협업자1>", "<협업자2>", "<협업자3>"]   # 파일명·메타 블랙리스트
AI_FILENAMES = {"CLAUDE.md", "SKILL.md", "README_ai.md"}  # AI 산출물 파일명
AI_PATH_HINTS = ["/.claude/", "/skills/", "<AI가_생성한_노트_폴더>"]

# (경로 부분문자열, 판정, 신뢰도) — 위에서부터 첫 매칭. 경로는 NFC.
FOLDER_RULES = [
    ("<내논문_초고_폴더>",     "own",     0.9),
    ("<내가_쓴_작업중_폴더>",  "own",     0.85),
    ("<받은자료_참고문헌_폴더>", "foreign", 0.9),
    ("<다운로드_폴더>",         "foreign", 0.85),
    # 제안서·보고서처럼 '업계 평균이 목표'인 문서군은 foreign도 해당 레지스터 코퍼스로 씀
    ("<제안서_폴더>",           "unknown", 0.5),
]
# ──────────────────────────────────────────────────────────────

PUBLISHER_PAT = re.compile(
    r"(Elsevier|Springer|Wiley|IEEE|ACS Publications|Nature|IOP|Taylor & Francis|"
    r"SAGE|MDPI|Optica|OSA|American Physical Society|APS|RSC|AIP|iText|Arbortext)", re.I)


def meta_docx(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read("docProps/core.xml").decode("utf-8", "ignore")
        c = re.search(r"<dc:creator[^>]*>([^<]*)</dc:creator>", xml)
        m = re.search(r"<cp:lastModifiedBy[^>]*>([^<]*)</cp:lastModifiedBy>", xml)
        return {"creator": c.group(1) if c else None, "lastModifiedBy": m.group(1) if m else None}
    except Exception:
        return None


def meta_pdf(path):
    try:
        import logging; logging.getLogger("pypdf").setLevel(logging.CRITICAL)
        from pypdf import PdfReader
        m = PdfReader(path).metadata or {}
        g = lambda k: (str(m.get(k)) if m.get(k) is not None else None)
        return {"creator": g("/Author"), "producer": g("/Producer"), "app": g("/Creator")}
    except Exception:
        return None


def name_hit(text, names):
    if not text:
        return False
    t = nfc(str(text))
    return any(n in t for n in names if not n.startswith("<"))  # placeholder 무시


def judge(path, ext, size_bytes):
    """(authorship, confidence, method) 반환."""
    p = nfc(path); fn = os.path.basename(p)

    # 1) AI 산출물
    if fn in AI_FILENAMES or any(h in p for h in AI_PATH_HINTS if not h.startswith("<")):
        return "ai", 0.9, "ai-filename"

    # 2) 파일명 협업자 (본인 이름과 동시 표기면 본인 버전)
    fn_own, fn_collab = name_hit(fn, OWN_NAMES), name_hit(fn, COLLAB)
    if fn_collab and not fn_own:
        return "foreign", 0.85, "filename-collab"

    # 3) 문서 내장 메타데이터
    meta = meta_docx(p) if ext == "docx" else (meta_pdf(p) if ext == "pdf" and size_bytes < 200*1024*1024 else None)
    if meta:
        vals = " ".join(str(v) for v in meta.values() if v)
        if ext == "pdf" and PUBLISHER_PAT.search(str(meta.get("producer", "")) + " " + str(meta.get("app", ""))):
            return "foreign", 0.9, "pdf-publisher"
        if name_hit(vals, OWN_NAMES):
            return "own", 0.95, "doc-meta"
        if name_hit(vals, COLLAB):
            # 최종 수정자가 본인이면 공동작업 후 본인 편집본으로 승격
            if name_hit(meta.get("lastModifiedBy"), OWN_NAMES):
                return "own", 0.85, "doc-meta-lastmod"
            return "foreign", 0.8, "doc-meta-collab"

    # 4) 파일명 본인
    if fn_own:
        return "own", 0.9, "filename-own"

    # 5) 폴더 규칙
    for prefix, auth, conf in FOLDER_RULES:
        if not prefix.startswith("<") and prefix in p:
            return auth, conf, "folder-rule"

    return "unknown", 0.3, "none"   # conf<0.7 → LLM 폴백 대기열로


if __name__ == "__main__":
    # manifest.jsonl(Phase 0 산출)을 받아 저자 판정 부여
    import sys
    stats = Counter()
    for line in sys.stdin:
        rec = json.loads(line)
        a, c, m = judge(rec["path"], rec["ext"], rec.get("size_bytes", 0))
        rec.update(authorship=a, authorship_confidence=c, authorship_method=m)
        stats[a] += 1
        print(json.dumps(rec, ensure_ascii=False))
    import sys as _s; print(dict(stats), file=_s.stderr)

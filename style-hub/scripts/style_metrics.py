#!/usr/bin/env python3
"""문체 정량 지표 추출 — 텍스트 한 조각 → 지표 벡터
생성문 검증(M3 지표 발산)과 프로파일 계산의 공통 근거.
정규식 기반이라 개인 데이터·외부 모델 없이 동작(형태소가 필요하면 kiwipiepy 추가).

M3 발산의 핵심 축은 종결어미 분포 — 무개입 AI는 어떤 문체든 '-습니다 완결문'으로
쓰는 기본 습관이 강해, 개조식·반말·날것 메모에서 여기가 크게 어긋난다.
"""
import re
from statistics import mean

# 종결어미 패턴 (국문). 필요에 맞게 확장.
END_PATTERNS = {
    "-다":      re.compile(r"(?<![습])다[.\s]"),
    "-습니다":  re.compile(r"습니다[.\s]"),
    "-음":      re.compile(r"[가-힣]음[.\s]"),
    "-함":      re.compile(r"함[.\s]"),
}
HEDGES  = re.compile(r"(것으로\s*보인다|판단된다|사료된다|가능성이\s*있다|일\s*수\s*있다|듯하다|것\s*같다)")
ASSERT  = re.compile(r"(이다[.\s]|확인하였다|입증하였다|밝혔다)")
NOMINAL = re.compile(r"[가-힣](음|기|것)[을이가는도로]")
PASSIVE = re.compile(r"[가-힣](되었|되는|된다|되며|지는|해진)")


def metrics_vec(text):
    """텍스트 → 문체 지표 dict. 값은 대부분 1000어절당 빈도."""
    words = text.split()
    nw = max(len(words), 1)
    sents = [s for s in re.split(r"(?<=[.!?다음함])\s+|\n+", text) if len(s.strip()) > 1]
    slen = float(mean(len(s.split()) for s in sents)) if sents else 0.0
    per1k = lambda p: len(p.findall(text)) / nw * 1000
    latin = len(re.findall(r"[A-Za-z]{2,}", text)) / nw
    return {
        "sent_len":       slen,
        "end_da":         per1k(END_PATTERNS["-다"]),
        "end_seubnida":   per1k(END_PATTERNS["-습니다"]),
        "end_eum":        per1k(END_PATTERNS["-음"]),
        "end_ham":        per1k(END_PATTERNS["-함"]),
        "hedge":          per1k(HEDGES),
        "assertive":      per1k(ASSERT),
        "nominal":        per1k(NOMINAL),
        "passive":        per1k(PASSIVE),
        "latin":          float(latin),
        "comma_per_sent": text.count(",") / max(len(sents), 1),
    }


def js_divergence(p, q):
    """두 분포의 Jensen-Shannon divergence (종결어미 분포 비교 등에 사용). 순수 파이썬."""
    import math
    p = [x + 1e-9 for x in p]; q = [x + 1e-9 for x in q]
    sp, sq = sum(p), sum(q)
    p = [x / sp for x in p]; q = [x / sq for x in q]
    m = [(a + b) / 2 for a, b in zip(p, q)]
    kl = lambda A, B: sum(a * math.log(a / b) for a, b in zip(A, B))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)


if __name__ == "__main__":
    import json, sys
    txt = open(sys.argv[1]).read() if len(sys.argv) > 1 else "개조식으로 정리함. 진행 완료함."
    print(json.dumps(metrics_vec(txt), ensure_ascii=False, indent=2))

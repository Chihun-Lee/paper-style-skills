#!/usr/bin/env python3
"""A/B/C 평가 채점 골격 — M1(임베딩 유사도) + M3(지표 발산)

준비:
  - 홀드아웃 문서(프로파일 생성에 안 쓴 20%)의 own 세그먼트를 문체별로 모아 '원문 풀'.
  - 생성문: 홀드아웃 내용을 요약한 지시문으로 A(스킬없이)/C(스킬적용) 생성.
    파일명 규칙: eval_gen/<register>__<promptid>__<A|C>.txt
채점:
  - M1: 생성문을 문체 임베딩해 원문 중심점과 코사인. 단 같은언어·도메인에서 포화되어
        변별력 제한 → 참고용. (모델: StyleDistance/mstyledistance)
  - M3: 생성문 vs 원문의 지표별 절대차. 종결어미 축이 가장 진단적.
        A의 M3 발산이 크고 C에서 줄면 스킬이 작동한 것.

개인 데이터 없음. style_metrics.py와 같은 폴더에 두고 실행.
"""
import os, glob, json
import numpy as np
from style_metrics import metrics_vec

METRIC_KEYS = ["sent_len", "end_da", "end_seubnida", "end_eum", "end_ham",
               "hedge", "assertive", "nominal", "passive", "latin", "comma_per_sent"]


def load_reference_pool(ref_dir):
    """문체별 원문 텍스트 리스트. {register: [text, ...]}
    (실제로는 홀드아웃 세그먼트 jsonl에서 읽는다. 여기선 디렉토리 예시.)"""
    pool = {}
    for f in glob.glob(os.path.join(ref_dir, "*.txt")):
        reg = os.path.basename(f).split("__")[0]
        pool.setdefault(reg, []).append(open(f, encoding="utf-8").read()[:2000])
    return pool


def score(gen_dir, ref_pool, model):
    gens = {}
    for g in glob.glob(os.path.join(gen_dir, "*.txt")):
        parts = os.path.basename(g)[:-4].split("__")
        if len(parts) != 3:
            continue
        reg, _pid, cond = parts
        gens.setdefault(reg, {"A": [], "C": []}).setdefault(cond, []).append(open(g, encoding="utf-8").read())

    results = {}
    for reg, conds in gens.items():
        refs = ref_pool.get(reg, [])
        if len(refs) < 5:
            continue
        ref_emb = model.encode(refs, normalize_embeddings=True, convert_to_numpy=True)
        centroid = ref_emb.mean(axis=0); centroid /= (np.linalg.norm(centroid) + 1e-9)
        ref_p25 = float(np.percentile(ref_emb @ centroid, 25))
        ref_m = np.array([[metrics_vec(t)[k] for k in METRIC_KEYS] for t in refs]).mean(axis=0)

        out = {"ref_centroid_p25": round(ref_p25, 4)}
        for cond in ("A", "C"):
            texts = conds.get(cond, [])
            if not texts:
                continue
            emb = model.encode([t[:2000] for t in texts], normalize_embeddings=True, convert_to_numpy=True)
            m1 = float((emb @ centroid).mean())
            mv = np.array([[metrics_vec(t)[k] for k in METRIC_KEYS] for t in texts]).mean(axis=0)
            m3 = {k: round(float(abs(mv[i] - ref_m[i])), 2) for i, k in enumerate(METRIC_KEYS)}
            out[cond] = {"M1": round(m1, 4), "M3_absdiff": m3}
        if "A" in out and "C" in out:
            out["C_beats_A_M1"] = out["C"]["M1"] > out["A"]["M1"]
            # 종결어미 축 발산이 A→C에서 줄었는가 (핵심 진단)
            end_keys = ["end_da", "end_seubnida", "end_eum", "end_ham"]
            out["ending_divergence_A"] = round(sum(out["A"]["M3_absdiff"][k] for k in end_keys), 2)
            out["ending_divergence_C"] = round(sum(out["C"]["M3_absdiff"][k] for k in end_keys), 2)
        results[reg] = out
    return results


if __name__ == "__main__":
    import sys
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer("StyleDistance/mstyledistance")
    ref_pool = load_reference_pool(sys.argv[1] if len(sys.argv) > 1 else "ref_holdout")
    res = score(sys.argv[2] if len(sys.argv) > 2 else "eval_gen", ref_pool, model)
    print(json.dumps(res, ensure_ascii=False, indent=2))

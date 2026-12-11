#!/usr/bin/env python3
"""특징어휘 추출 — log-odds ratio with informative Dirichlet prior
(Monroe, Colaresi & Quinn 2008, "Fightin' Words")

단순 빈도로 "자주 쓰는 단어"를 뽑으면 '연구·결과·데이터' 같은 무의미어만 나온다.
반드시 대조군 대비 상대적 특이성을 계산한다.

- 대상(target) = 이 문체의 own 세그먼트
- 대조(contrast) = (a) foreign 문서 + (b) 다른 문체의 own 세그먼트
  → (a)는 "남과 다른 나의 습관", (b)는 "이 문체만의 특징". 둘 다 필요.
- 언어가 섞이면 contrast를 target과 같은 언어로 필터할 것 (안 하면 the/and가 특징어로 오검출).

이 파일에는 개인 데이터가 없다. kiwipiepy(국문) 또는 정규식(영문)만 있으면 동작.
"""
import re, math
from collections import Counter

# 영문 불용어 (영어 문체용). 국문은 kiwipiepy 품사 필터로 대체.
EN_STOP = set("""the a an and or but of to in on at for with by from as is are was were be been being
this that these those it its they them their there we our us you your i my me he she his her which who
whom whose what when where why how not no nor so than then thus can could may might must shall should
will would do does did done have has had having if else while into onto over under above below out up
down off about after before between during through against per via such also more most less least very
much many few some any all each every both either neither one two three etc using used use uses based
given within without upon among across toward towards around already still yet however therefore whereas
whether although though because since due only just even further furthermore moreover additionally""".split())


def _tokens(texts, kiwi=None):
    """kiwi가 있으면 국문 형태소(내용어만), 없으면 영문 단어(불용어 제외)."""
    c = Counter()
    for t in texts:
        if kiwi:
            for tok in kiwi.tokenize(t[:5000]):
                # 명사·동사·형용사·부사·외국어·어근만, 1글자 초과
                if tok.tag in ("NNG", "NNP", "VV", "VA", "MAG", "SL", "XR", "VX") and len(tok.form) > 1:
                    c[tok.form] += 1
        else:
            for w in re.findall(r"[A-Za-z][A-Za-z\-]{2,}", t.lower()):
                if w not in EN_STOP:
                    c[w] += 1
    return c


def distinctive_terms(target_texts, contrast_texts, kiwi=None, topk=40, prior=0.01, min_count=3):
    """z-score 상위 topk개의 특징어휘를 반환. [{'term':..., 'z':...}, ...]"""
    yi = _tokens(target_texts, kiwi)     # target
    yj = _tokens(contrast_texts, kiwi)   # contrast
    vocab = set(yi) | set(yj)
    ni, nj = sum(yi.values()), sum(yj.values())
    alpha0 = prior * len(vocab)          # 전체 사전확률 질량

    scores = {}
    for w in vocab:
        if yi[w] + yj[w] < min_count:    # 희귀어 제외
            continue
        aw = prior
        # 로그오즈(대상) - 로그오즈(대조)
        li = math.log((yi[w] + aw) / (ni + alpha0 - yi[w] - aw))
        lj = math.log((yj[w] + aw) / (nj + alpha0 - yj[w] - aw))
        delta = li - lj
        var = 1.0 / (yi[w] + aw) + 1.0 / (yj[w] + aw)   # 분산 추정
        scores[w] = delta / math.sqrt(var)               # z-score
    top = sorted(scores.items(), key=lambda x: -x[1])[:topk]
    return [{"term": w, "z": round(z, 2)} for w, z in top]


if __name__ == "__main__":
    # 사용 예 (더미 데이터) — 개조식 메모 vs 서술형 보고서의 특징어휘 대비
    target = [
        "진행 완료함. 다음 단계 준비 필요함. 일정 확정함.",
        "샘플 선별 완료함. 촬영 예정. 결과 정리 필요함.",
        "회의 준비함. 자료 발송함. 후속 조치 예정함.",
    ] * 4
    contrast = [
        "실험을 수행하였다. 결과를 분석하였다. 유의한 차이를 확인하였다.",
        "본 연구에서는 방법을 제안하였다. 성능을 평가하였다.",
        "데이터를 수집하였다. 모델을 학습시켰다. 정확도를 측정하였다.",
    ] * 4
    try:
        from kiwipiepy import Kiwi
        kiwi = Kiwi()
    except Exception:
        kiwi = None
        print("(kiwipiepy 없음 → 영문 모드로 동작. 국문은 kiwipiepy 설치 권장)")
    for t in distinctive_terms(target, contrast, kiwi, topk=10, min_count=2):
        print(t)

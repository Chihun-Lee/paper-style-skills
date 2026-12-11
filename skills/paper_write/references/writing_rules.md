# 작성 규칙

## 1. 논증의 뼈대

논문 전체가 한 줄로 이어져야 한다. 쓰기 전에 아래 여섯 칸을 한 문장씩 채운다. 채우지 못하는 칸이 있으면 본문을 쓰지 않고 사용자에게 묻는다.

| 칸 | 물음 |
|---|---|
| 공백 | 지금까지 무엇이 안 됐는가 |
| 질문 | 이 논문이 답하는 물음 하나 |
| 착안 | 왜 이 방법이면 되는가 |
| 증거 | 어느 그림·표·숫자가 그것을 보이는가 |
| 범위 | 어떤 조건에서 성립하는가 |
| 함의 | 그래서 독자가 무엇을 할 수 있게 되는가 |

모든 절과 문단은 이 줄 위의 한 지점을 맡는다. 맡은 지점이 없는 문단은 지우거나 Methods, 보충자료로 옮긴다.

## 2. 섹션별 문단 틀

문단 수는 기본값이다. 저널 분량과 내용에 맞춰 조정한다.

**Abstract (150~250단어, 문단 1개)**
1. 분야의 필요 또는 한계 (1~2문장)
2. Here, we + 동사. 무엇을 했는가 (1문장)
3. 방법의 핵심 착안 (1~2문장)
4. 숫자가 들어간 핵심 결과 2~3개 (2~3문장)
5. 쓸모 (1문장). 측정된 사실에서 끝낸다.

**Introduction (4~6문단)**
1. 넓은 배경과 필요
2. 기존 접근 묶음 A와 그 한계
3. 기존 접근 묶음 B와 그 한계. 직접 경쟁 논문은 반드시 인용하고 차이를 한 문장으로 쓴다.
4. 남은 공백. To overcome this limitation 같은 전환
5. Here, we 또는 In this work, we. 방법과 핵심 결과 숫자
6. (선택) 기여 2~4개. 번호 목록은 저널 관행에 맞을 때만.

**Methods**
문제 정의 → 핵심 구성 → 학습·제작·측정 절차 → 평가 지표. 절차는 수동태 과거형으로, 재현에 필요한 수치와 장비를 모두 적는다.

**Results**
소절 하나가 물음 하나에 답한다. 문단 틀은 다음과 같다.
1. 무엇을 확인하려 했는가 (To verify, To investigate)
2. 조건과 비교 대상
3. As shown in Fig. X, 관찰된 결과와 숫자
4. 왜 그런가. 해석은 indicate, suggest, is attributed to로 쓴다.
5. 다음 문단으로 이어지는 한 문장 (선택)

순서는 가장 강한 결과 → 그것을 떠받치는 분석 → 일반성 확인 → 절제 실험 → 한계다.

**Discussion / Conclusion**
1. In conclusion, we 또는 In summary, 무엇을 보였는가. 숫자 포함.
2. 한계와 성립 범위. 한 문단에 모아서 한 번만 쓴다.
3. 다음 단계. 구체적인 실험이나 적용처 하나.
낙관적인 덕담으로 끝내지 않는다.

## 3. 문단 규칙

- 한 문단은 메시지 하나다. 첫 문장이 그 메시지다.
- 4~7문장. 10문장이 넘으면 나눈다. 한 문장짜리 문단은 쓰지 않는다.
- 초안을 쓴 뒤 역개요를 만든다. 각 문단의 첫 문장만 뽑아 이어 읽었을 때 승인받은 한글 개요와 같아야 한다.

## 4. 문장 규칙

목표는 중앙값 20단어 이하, 상위 10%가 30단어 이하, 35단어 초과 0개다. 랩 평균(중앙값 22, 상위 10% 36)보다 조금 짧게 쓴다.

- 한 문장에 생각 하나. 종속절은 하나까지.
- 주어와 동사를 가깝게 둔다. 주어 뒤에 긴 수식이 붙으면 문장을 나눈다.
- 문장 끝에 ", -ing" 구를 달아 해석을 얹지 않는다. 해석은 다음 문장으로 뺀다.
- of를 세 번 이상 잇지 않는다.
- 콜론, 세미콜론, 대시로 두 문장을 붙이지 않는다. 마침표로 끊고 연결어로 잇는다.
- 괄호는 약어 정의, 단위, 그림 번호에만 쓴다.
- 같은 개념은 끝까지 같은 말로 부른다. 동의어로 바꿔 부르지 않는다.
- 숫자는 단위와 함께 숫자로 쓴다. 크기를 말하는 형용사는 숫자로 바꾼다.
- 길이에 변화를 준다. 12단어 이하 문장이 10~30% 섞여야 한다.

긴 문장을 나누는 예:

> ✗ The model is trained with a projection-domain loss that compares the sinograms of the predicted and reference patterns, which explicitly encourages preservation of band geometry and thereby improves downstream indexing, as shown in Fig. 3. (38단어)
>
> ✓ The model is trained with a projection-domain loss. This loss compares the sinograms of the predicted and reference patterns. Therefore, the band geometry can be preserved during restoration. As a result, the indexing success rate increases from 81.2% to 93.5% (Fig. 3). (8, 12, 11, 14단어)

콜론을 없애는 예:

> ✗ We evaluate the model on two datasets: a public Ni collection and an in-house Ti-6Al-4V set.
>
> ✓ We evaluate the model on two datasets. The first is a public Ni collection, and the second is an in-house Ti-6Al-4V set.

## 5. 단어 선택

1. 일반 동사, 형용사, 부사는 `lab_style_profile.md`의 우선 목록에서 먼저 고른다. 1군 동사를 기본으로 쓰고 같은 뜻의 드문 단어로 바꾸지 않는다.
2. 금지어는 쓰지 않는다. 제한어는 논문 한 편에 한 번까지다.
3. 전공 용어는 사용자의 원고, 실험 기록, 목표 저널 논문에 나온 그대로 쓴다. `style-en-academic` 스킬의 분야 용어 목록도 따른다.
4. 약어는 초록과 본문에서 각각 처음 나올 때 풀어 쓴다.

뜻이 같을 때 고르는 순서의 예: show > demonstrate > exhibit > reveal. use > utilize > employ. obtain > achieve > reach. increase, enhance, improve (뜻에 맞게). investigate > study > examine > explore.

## 6. 한국인 연구자 글의 결 (조금만)

문법 오류는 넣지 않는다. 아래 습관을 랩 빈도 수준으로 쓴다.

- 연결어를 문장 맨 앞에 두고 쉼표를 찍는다. However, Therefore, In addition, Furthermore, As a result, On the other hand, In contrast, For example. 전체 문장의 10~20%가 이렇게 시작한다(랩 약 17%).
- can be + 과거분사 틀을 쓴다. can be used to, can be applied to, can be controlled by, can be obtained by.
- 문장을 The, In, This, To, For, As, By로 연다. 분사구문으로 시작하는 문장은 드물게 쓴다.
- respectively, such as, various, due to, by using, compared to, as shown in Fig., in terms of를 쓴다.
- Methods와 Results의 절차는 수동태로 쓴다. 전체 문장의 35~50%.
- we는 주장과 선택에만 쓴다. we demonstrate, we propose, we use, we introduce, we confirm.
- 추측은 can, is expected to, we believe that으로 쓴다. may, might, could는 드물게 쓴다.
- 문단 첫 문장에서 목적을 바로 말한다. To verify, To investigate, To overcome this limitation.

원어민 편집자가 다듬은 듯한 관용 표현, 은유, 재치 있는 대구는 쓰지 않는다.

## 7. 주장의 세기

| 근거 | 쓸 동사 |
|---|---|
| 직접 측정한 숫자 | is, was, increases, show, achieve (헤지 없음) |
| 그림·표로 뒷받침되는 비교 | demonstrate, confirm, verify |
| 해석·원인 | indicate, suggest, is attributed to, can be explained by |
| 일반화·전망 | is expected to, we believe that, can be applied to |

- 헤지는 한 겹만 쓴다.
- 강한 동사를 쓰는 문장에는 숫자나 그림 번호가 있어야 한다.
- 어조를 고치다가 사실, 부정, 범위, 비교 방향, 숫자, 인용을 바꾸지 않는다.

## 8. 사실과 인용

- 사용자가 준 자료에 없는 숫자, 실험, 인용은 만들지 않는다. 필요한데 없으면 `[확인 필요: 무엇]`으로 남기고 목록으로 보고한다.
- 초록, 본문, 표, 그림 설명의 숫자가 서로 같은지 대조한다.
- 인용은 DOI를 CrossRef에서 조회해 제목과 저자가 맞는지 확인한 것만 쓴다. 확인하지 못한 문헌은 자리표시자로 둔다.
- 처음 나오는 방법, 원리, 도구는 원 논문을 인용한다.
- 인용한 문헌이 그 문장의 주장을 실제로 뒷받침하는지 확인한다.

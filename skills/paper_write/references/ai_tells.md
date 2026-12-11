# AI가 쓴 티를 없애는 규칙

단어 금지 목록과 상한은 `lab_style_profile.md` 8절에 있다. 2023년까지의 랩 논문에서 실측한 값이다. 여기에는 단어 밖의 패턴을 적는다.

## 1. 문장부호

- 엠 대시(—)와 문장 중간의 대시(–, -)는 쓰지 않는다. 숫자 범위(10–20 nm)와 복합어 하이픈은 쓴다.
- 콜론은 본문에서 쓰지 않는다. 식을 소개하는 문장과 제목의 부제에서만 허용한다. 1,000단어당 0.3회 이하.
- 세미콜론도 같은 기준이다. 마침표로 끊는다.
- 물음표, 느낌표, 강조용 따옴표, 굵은 글씨, 이탤릭 강조는 쓰지 않는다.
- 괄호 속에 문장을 넣지 않는다.

## 2. 문장 꼴

| 패턴 | 예 | 고치는 법 |
|---|---|---|
| 쉼표 뒤 -ing 꼬리 | ..., highlighting the importance of X | 해석을 새 문장으로 쓰고 indicate, suggest를 쓴다 |
| "X가 아니라 Y" 대조 | not merely A but B, rather than simply A | Y만 직접 말한다 |
| not only ... but also | | 논문 한 편에 한 번까지. 보통은 and나 In addition으로 푼다 |
| 3항 나열 | fast, accurate, and robust | 근거가 있는 항목만 남긴다. 둘이면 둘만 쓴다 |
| 요점 앞의 뜸 | It is worth noting that, It should be emphasized that, Importantly | 지우고 바로 말한다 |
| 한 줄 마무리 | This makes X a powerful tool. | 지운다. 문단은 사실이나 숫자로 끝낸다 |
| 의의 부풀리기 | a significant advance, paves the way for, holds great promise | 측정된 결과와 구체적인 다음 일로 바꾼다 |
| 판에 박힌 서두 | In recent years, X has attracted considerable attention | 구체적인 필요나 수치로 시작한다 |
| 문서 안내 | The rest of this paper is organized as follows | 저널이 요구할 때만 쓴다 |
| 겹친 헤지 | may potentially, could possibly | 한 겹만 남긴다 |
| 빈 강조어 | very, extremely, highly, clearly, truly | 숫자로 바꾸거나 지운다 |
| 신규성 덧칠 | novel, for the first time (근거 없이) | 선행 연구와의 차이를 사실로 쓴다. first는 문헌 확인 뒤에만 쓴다 |
| 동의어 돌려쓰기 | method, approach, technique, strategy를 번갈아 씀 | 한 단어로 고정한다 |
| 인용 몰아넣기 | [1–15] | 주장마다 해당 문헌을 붙인다 |
| is/are 회피 | serves as, stands as, represents | is를 쓴다 |
| 주어 없는 평가 | It is widely recognized that | 누가 보였는지 인용과 함께 쓴다 |

## 3. 리듬

- 문장 길이가 고르면 기계적으로 읽힌다. 짧은 문장과 중간 문장을 섞는다.
- 연속한 두 문장을 같은 말로 시작하지 않는다(The, In은 예외).
- 문단 길이를 모두 같게 맞추지 않는다.
- 모든 문단을 연결어로 시작하지 않는다.
- 문단 구조를 매번 "주장, 근거 셋, 요약"으로 맞추지 않는다.

## 4. 지키는 것

티를 없앤다고 아래를 바꾸지 않는다.

- 숫자, 단위, 수식, 인용, 고유명사
- 근거에 맞춘 헤지(suggest, indicate, is consistent with)를 단정으로 바꾸지 않는다
- Methods의 수동태
- 분야의 표준 용어와 약어
- 저자가 직접 쓴 문장의 뜻

## 5. 절차

1. `scripts/style_check.py`를 돌려 실패 항목을 고친다.
2. 2절의 표를 위에서부터 훑으며 남은 패턴을 고친다.
3. 고친 뒤 숫자와 인용이 처음과 같은지 대조한다.
4. 문단의 첫 문장만 이어 읽어 줄거리가 그대로인지 확인한다.

이 규칙의 목적은 읽기 좋은 글이다. 저널이 요구하는 AI 사용 고지는 사용자가 판단해 따른다.

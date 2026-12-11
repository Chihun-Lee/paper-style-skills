# paper-style-skills

Claude Code skills for writing and reviewing journal papers in a plain, slightly Korean-researcher style, plus a method for building your own writing-style skills from your own documents.

논문 작성·리뷰 스킬 두 개와, 자기 글로 문체 스킬을 만드는 방법론(문체 허브)을 담았다. 스킬 본문은 한국어다.

| 폴더 | 내용 |
|---|---|
| `skills/paper_write/` | 영문 논문 작성 스킬. 한글 문단 개요를 먼저 승인받고 쓴다 |
| `skills/paper_review/` | 논문 리뷰 스킬. 기계 점검과 서로 보지 않는 리뷰어 3명, 반대 역할 |
| `style-hub/` | 자기 문서에서 문체 스킬 묶음과 라우터를 만드는 방법론, 템플릿, 스크립트 |

## 무엇이 다른가

**통계에 맞춰 쓴다.** 한 국내 나노광학 연구실의 논문 150편(2010~2023, 연구실 주도, 한국인 제1저자, 문장 21,556개, 50만 단어)을 세어 자주 쓰는 동사, 연결어, 문장 틀, 문장부호 빈도를 뽑았다. 스킬은 이 목록에서 단어를 먼저 고른다. 그래서 글이 원어민 에세이보다 한국 연구자의 논문에 가깝게 나온다.

| 항목 | 연구실 실측 | 작성 목표 |
|---|---|---|
| 문장 길이 중앙값 | 22단어 | 20단어 이하 |
| 문장 길이 상위 10% | 36단어 | 30단어 이하, 35단어 초과 0개 |
| 콜론 (1,000단어당) | 1.3 | 0.3 이하 |
| 엠 대시 (1,000단어당) | 0.03 | 0 |
| 수동태 문장 | 48% | 25~55% |
| we로 시작하거나 we를 쓴 문장 | 10% | 5~25% |
| 연결어로 시작하는 문장 | 약 17% | 8~22% |

**AI가 쓴 티를 실측으로 거른다.** 흔히 말하는 AI 단어 목록을 그대로 금지하지 않았다. 150편에서 100만 단어당 15회 미만으로 나온 단어만 금지하고, 15~60회는 제한한다. whereas처럼 실제로 자주 쓰는 단어는 허용한다.

**쓰기 전에 한글 개요를 승인받는다.** 문단마다 한두 줄 요약과 근거 위치를 먼저 보여 주고, 승인 뒤에 영문을 쓴다.

**배치 전략에 한계선이 있다.** 유리한 결과를 앞에 두고 덜 중요한 것은 줄이되, 숨기면 안 되는 것 아홉 가지를 정해 두었다(`references/strategy.md`).

**검사기가 있다.** `scripts/style_check.py`는 표준 라이브러리만 쓴다. tex, md, txt, pdf, docx를 읽어 약 40개 항목을 통과/실패로 낸다.

```bash
python3 skills/paper_write/scripts/style_check.py manuscript.tex --all-long
```

## 설치

```bash
git clone https://github.com/Chihun-Lee/paper-style-skills
cp -r paper-style-skills/skills/paper_write paper-style-skills/skills/paper_review ~/.claude/skills/
```

Claude Code에서 "논문 써줘", "초록 써줘", "원고 검토해줘"라고 하면 스킬이 실행된다. `/paper_write`, `/paper_review`로 직접 불러도 된다.

## 자기 연구실 통계로 바꾸기

`skills/paper_write/build/`에 통계를 만든 스크립트가 있다. 자기 연구실 논문 PDF로 다시 돌리면 `data/`와 `lab_style_profile.md`가 바뀐다. 분야가 다르면 이 과정을 권한다. 절차는 `build/README.md`에 있다.

## 문체 허브

`style-hub/`는 논문 밖의 글(메일, 보고서, 제안서, 메모, 메신저)에 쓰는 방법이다. 자기 문서 아카이브에서 문체별 지표와 특징 어휘를 뽑아 `style-<id>` 스킬을 만들고, 라우터 스킬이 글의 수신자와 매체를 보고 문체를 고른다. 개인 문체 스킬 자체는 들어 있지 않다. 방법, 템플릿, 스크립트 골격만 있다. `style-hub/README.md`부터 읽는다.

## 한계

- 통계는 나노광학·메타물질 분야의 한 연구실 것이다. 분야가 다르면 전공 용어가 "연구실에 없는 단어"로 잡힌다. 이 항목은 참고용이다.
- 작성 스킬의 전 과정은 아직 여러 논문으로 검증하지 않았다. 리뷰 스킬은 실제 원고 한 편에 써 보았다.
- 스킬은 초안과 점검을 돕는다. 숫자와 인용의 최종 확인은 저자가 한다.

## 출처와 라이선스

설계에 참고한 공개 스킬은 `skills/paper_write/references/sources.md`에 있다. 원문 문구는 옮기지 않았다. 조사 기록은 `references/github_skill_survey.md`다. 이 레포는 MIT 라이선스다.

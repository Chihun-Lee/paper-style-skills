# 자기 연구실 논문으로 통계 다시 만들기

`data/`와 `references/lab_style_profile.md`는 한 연구실의 논문 150편에서 뽑은 통계다. 이 폴더의 스크립트로 자기 연구실 논문에서 같은 통계를 뽑아 바꿔 넣을 수 있다. 논문 PDF와 추출 본문은 레포에 없다.

## 준비

- `publications.csv`: 열은 `id, num, year, first_author, lab_role, journal, pdf_file`. `lab_role`이 `corresponding-lead` 계열이면 연구실 주도 논문으로 본다.
- PDF 모음과 `pdftotext`(poppler), Python 패키지 `spacy`(모델 `en_core_web_sm`), `wordfreq`.

```bash
export LAB_ARCHIVE=/path/to/archive   # publications.csv와 pdf/ 가 있는 폴더
python3 01_extract.py                 # PDF → _work/txt, _work/meta.json
python3 02_stats.py                   # 품사·문장·문단·연결어·문장부호 통계
python3 02b_vocab.py                  # 표면형 어휘 (3편 이상에서 쓴 단어)
python3 03_report.py                  # 사람이 읽는 보고서와 profile.json
python3 04_build_skill_data.py        # ../data, ../references/lab_style_profile.md 갱신
```

## 손으로 해야 하는 일

- `03_report.py`의 `JARGON`과 `NOUN_GENERAL`은 분야 용어를 가르는 목록이다. 자동 기준으로는 잘 갈리지 않아 품사별 상위 목록을 직접 읽고 채웠다. 분야가 다르면 이 목록을 다시 채운다.
- `01_extract.py`의 `KOR`은 제1저자가 한국인인지 성으로 가리는 목록이다. 다른 집단을 기준으로 삼으려면 이 조건을 바꾼다.
- 작성 목표(`profile.json`의 `targets`)는 실측값보다 조금 엄하게 잡았다. 실측 문장 길이 중앙값은 22단어이고 목표는 20단어다.

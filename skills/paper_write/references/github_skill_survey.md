# 학술 논문 작성·리뷰·그림용 Claude Code 스킬 조사 (2026-12-11)

- 조사 방법: `gh api repos/OWNER/REPO`, `gh api graphql`, `gh search repos`로 별 수·마지막 푸시일·라이선스를 실측했고, SKILL.md·README는 GitHub API로 원문을 받아 읽었다(clone·설치·실행 없음).
- 별 수와 마지막 커밋은 모두 **2026-12-11 확인값**이다. "마지막 커밋"은 GitHub의 `pushed_at`(마지막 푸시일)이다.
- 라이선스의 "없음"은 GitHub가 라이선스 파일을 인식하지 못한 경우다. 이 경우 법적으로는 차용 권한이 명시되지 않은 상태이므로 아이디어만 참고하고 문구·코드를 옮기지 않는 편이 안전하다.
- "읽음" 표시가 있는 레포만 SKILL.md나 README를 직접 열어 봤다. 표시가 없는 레포는 메타데이터와 설명 한 줄만 확인했다.
- 레포 이름 변경 2건을 확인했다. `K-Dense-AI/claude-scientific-skills`는 `K-Dense-AI/scientific-agent-skills`로, `zechenzhangAGI/AI-research-SKILLs`는 `Orchestra-Research/AI-Research-SKILLs`로 리다이렉트된다(둘은 같은 레포).

---

## 축 1. 논문 본문 작성 (구조·논증·섹션별 가이드, LaTeX)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) (읽음) | 56,845 | 2026-12-10 | Apache-2.0 | Nature 계열 저널용 스킬 묶음(작성·윤문·그림·리뷰·응답·인용 검증 등 20여 개) | `skills/nature-writing/SKILL.md`의 라우터 구조: `manifest.yaml`에 축(task·paper_type·section·language·journal)을 선언하고 해당 조각만 읽는다. `nature-shared/core/main-text-discipline.md`(결과를 본문·캡션·Methods·SI로 배분) | 중국어 사용자 중심 문서. Nature 계열 규칙을 저자가 "공식 정책이 아니라 출판 논문에서 뽑은 기본값"이라고 밝힘. 재료 분야 전용 조각은 없음 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) (읽음) | 60,381 | 2026-12-10 | **CC BY-NC 4.0** | 조사→작성→리뷰→수정→마무리 5개 스킬(academic-paper는 12 에이전트, 11 모드) | `academic-paper/SKILL.md`의 Anti-Patterns 표, Citation-Check 모드, Revision 패치 규약, 실패 경로 정의. `evals/` 폴더의 리뷰어 보정용 시험 세트 구성 | 비상업 라이선스. SKILL.md 하나가 70KB를 넘어 토큰 비용이 큼. 인문·사회 논문 쪽 예시가 많음 |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) ARIS (읽음) | 20,705 | 2026-12-02 | MIT | ML 연구 자동화용 마크다운 스킬 80여 개. `paper-write`가 LaTeX를 섹션별로 생성 | `skills/paper-write/SKILL.md`의 5회 감사 패스(군더더기·능동태·문장 구조·용어 일관성·숫자와 인용), "Key Rules"의 주장 보정 규칙, DBLP·CrossRef에서 BibTeX를 받아 오는 절차, 역개요 검사 | ML 학회(NeurIPS·ICML 등) 템플릿 전제. 다른 모델(Codex 등)을 리뷰어로 부르는 MCP 설정이 필요한 단계가 많음 |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (읽음) | 8,954 | 2026-06-23 | MIT | Peng Sida 교수 공개 노트를 ML/CV/NLP 논문 작성 스킬로 정리 | SKILL.md가 5KB로 짧고 `references/`에 섹션별 가이드(introduction·abstract·method·experiments 등)와 예문 은행을 둔 구조. 문단 명료성 검사와 역개요 절차 | 6개월간 갱신 없음. CV 논문 관습(티저 그림·파이프라인 그림)에 맞춰져 있음 |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) (읽음) | 6,183 | 2026-12-07 | MIT | 연구+개발 겸용 설정 묶음(스킬·명령·훅). `ml-paper-writing`이 핵심 | `skills/ml-paper-writing/SKILL.md`의 "Claim ledger gate"(주장 장부를 먼저 만들고 쓰기), 인용 환각 금지 규칙, 학회별 LaTeX 템플릿 폴더, 학회 간 형식 변환 절차 | nature-skills의 스킬 4개를 그대로 포함(중복). 연구와 무관한 개발 스킬이 섞여 있어 통째 설치는 과함 |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) (일부 읽음) | 15,163 | 2026-10-11 | MIT | AI 연구·엔지니어링 스킬 라이브러리. `20-ml-paper-writing/`에 작성·그림·발표 스킬 | `20-ml-paper-writing/ml-paper-writing/SKILL.md`(ARIS와 claude-scholar가 이 글을 바탕으로 삼았다고 명시) | 2개월간 갱신 없음. 논문 관련은 전체의 일부 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) + [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) (읽음) | 60,185 / 2,642 | 2026-12-07 / 2026-11-11 | MIT | 과학 전반 스킬 라이브러리. `scientific-writing`은 증거 기록 → 증거 개요 → 사실 추가 없이 초안의 12단계 | `skills/scientific-writing/SKILL.md`의 "Non-negotiable safety rules"(날조 금지·증거 결합·기밀), 보고 지침(CONSORT 등) 선택 단계, 린트 스크립트 | 의생명 보고 지침 중심. 재료·ML에는 보고 지침 단계가 맞지 않음 |
| [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) | 1,633 | 2026-11-26 | CC BY 4.0 | 수상 논문 문체로 초록·서론·방법·실험을 쓰는 스킬 | 미확인(본문 열지 않음) | 수상 논문 예문을 근거로 한다는 설명만 확인 |
| [WantongC/journal-adapt-writing-skill](https://github.com/WantongC/journal-adapt-writing-skill) (README 읽음) | 784 | 2026-05-15 | MIT | 목표 저널 게재 논문 말뭉치에서 문체 프로필을 뽑아 원고 전용 "동적 스킬"을 생성 | 정적 규칙 + 저널별 동적 규칙의 2층 구조. 결과물이 눈에 보이는 `dynamic_writing_skill.md`라 사람이 고칠 수 있음. **JCR 상위 저널별 맞춤에 직접 쓸 만한 발상** | 7개월간 갱신 없음. 말뭉치 PDF는 사용자가 준비 |
| [labarba/sciwrite](https://github.com/labarba/sciwrite) (읽음) | 1,221 | 2026-11-07 | CC BY 4.0(문서)·별도 코드 라이선스 | Sainani "Writing in the Sciences" 기반의 원고 글쓰기 리뷰 스킬 | `skills/sciwrite/SKILL.md`의 6회 감사 패스와 심각도 단계, "Gotchas" 절, 우선 수정 5건 출력 형식 | 글을 새로 쓰지 않고 검토만 함 |
| [WUBING2023/PaperSpine](https://github.com/WUBING2023/PaperSpine) (README 읽음) | 6,557 | 2026-12-07 | MIT | 참고 논문을 글쓰기 본으로 삼아 분석·그림·원고까지 만드는 스킬 묶음 | 참고 논문의 논증 구조를 따라 쓰되 자기 추정값과 주장 범위는 유지한다는 "followwriting" 발상 | 배포가 ZIP 내려받기 방식. 웹 플러그인은 Windows 전용 |
| [lishix520/academic-paper-skills](https://github.com/lishix520/academic-paper-skills) (README 읽음) | 1,530 | 2026-01-04 | MIT | 전략가(기획)·작성가 2개 스킬 | 표본 논문 8~10편으로 문체 기준을 뽑는 단계, 연구 공백마다 인용 3~5개 요구 | 철학·학제 논문용. 11개월간 갱신 없음 |
| [Leey21/awesome-ai-research-writing](https://github.com/Leey21/awesome-ai-research-writing) (README 읽음) | 36,680 | 2026-08-19 | **없음** | 논문 글쓰기 프롬프트 모음(중→영 LaTeX 번역, 축약, 확장, 윤문 등)과 스킬 목록 | 프롬프트마다 Role·Task·Constraints·Execution Protocol 4단 구성 | 스킬이 아니라 프롬프트 모음. 라이선스 없음. 4개월간 갱신 없음. 중국어 |
| [anthropics/skills](https://github.com/anthropics/skills) | 206,761 | 2026-12-04 | 없음(레포 단위 인식 실패, 스킬별 라이선스 파일 있음) | 공식 스킬 저장소 | 논문 전용 스킬은 없음. `skills/doc-coauthoring`과 `skill-creator`는 스킬 작성 형식의 기준으로 참고 | 학술 글쓰기 내용은 없음 |

### 핵심 규칙 요약 (읽은 것만)

**nature-writing**
- 쓰기 전에 축 값(과제·논문 유형·섹션·언어·저널)을 한 줄로 알려 사용자가 싸게 고칠 수 있게 한다. 승인 대기는 아니다.
- 적용 순서가 고정돼 있다: 핵심 입장(빠진 주장·증거·한계 드러내기) → 논문 유형별 논증 사슬 → 섹션 규칙 → 저널 규칙 → 언어 규칙.
- Results를 쓰거나 본문을 줄일 때는 결과를 기능별로 분류해 본문·캡션·Methods·SI에 배분하고 "가장 짧으면서 충분한 증거 사슬"만 본문에 둔다.
- `static/` 조각을 전부 읽지 말고 선택된 것만 읽는다(토큰 절약).

**ARIS paper-write**
- 인과 척추 하나: 공백 → 질문 → 통찰 → 귀결 → 증거 → 함의. 모든 절이 이것을 전진시킨다.
- 주장은 증거의 실제 범위에 맞춰 보정한 뒤 직접 말한다. 겹겹의 헤지와 방어적 서두는 지운다. 일반적인 단서는 Limitations 한 곳에 모은다.
- 어조 수정이 사실·부정·범위·비교 방향·숫자·수식·인용을 바꾸면 안 된다.
- 5회 감사: 군더더기 치환표, 능동태와 명사화 되살리기, 40단어 초과 문장 분리, "바나나 규칙"(정의한 용어를 동의어로 바꾸지 않기), 초록·표·본문 숫자 일치.
- 참고문헌은 DBLP·CrossRef에서 실제 BibTeX를 받아 오고, 인용된 키만 남긴다.

**Research-Paper-Writing-Skills (Master-cai)**
- 한 문단에 메시지 하나, 첫 문장에 그 메시지를 둔다.
- 절을 쓴 뒤 역개요를 만든다: 주제문을 뽑아 논지와 대응시키고, 대응되지 않는 문단은 고치거나 지운다.
- 초록·서론의 모든 주요 주장을 실험 증거와 대조하는 것을 강제 조건으로 둔다.
- 마지막에 5개 차원(기여·명료성·실험 강도·평가 완전성·방법 타당성) 자기 질문 목록을 답한다.

**K-Dense scientific-writing**
- 증거 기록을 먼저 만들고, 초안 단계에서는 새 사실을 추가하지 않는다.
- 방법과 결과를 대조하는 단계, 인용과 주장을 검증하는 단계가 따로 있다.
- 저자 책임·AI 사용 공개·기밀 처리 점검이 작업 흐름에 들어 있다.

---

## 축 2. 리뷰·리뷰어 시뮬레이션·리비전·rebuttal

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) `nature-reviewer`·`nature-response` (읽음) | 56,845 | 2026-12-10 | Apache-2.0 | 서로 못 보는 리뷰어 3명 + 사후 종합. 응답 스킬은 결정 유형별 리비전 패키지 | `nature-reviewer/SKILL.md`: 불변 리뷰 패킷, 격리된 문맥, 보고서 동결 후 비교, `references/forensic-consistency-audit.md`(산술·지표 범위·집계 수준 감사), `technical-concern-taxonomy.md` 12축 | 리뷰어 격리에 서브에이전트가 필요. 점수 대신 서술형 판정 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) `academic-paper-reviewer` (읽음) | 60,381 | 2026-12-10 | CC BY-NC 4.0 | 5석 패널(저널 적합성 + 방법론·도메인·관점 리뷰어 + 악마의 변호인) + 종합 에이전트 | 악마의 변호인 전용 보고 형식, "CRITICAL은 편집 결정에서 반드시 공개 판정" 규칙, 재리뷰(수정 검증) 모드, 보정(calibration) 모드, Anti-Patterns 7개 | 비상업 라이선스. 저자가 "역할 분리가 독립적 오류 과정임을 뜻하지 않는다"고 한계를 직접 밝힘 |
| [wanshuiyin/…ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `auto-review-loop`·`rebuttal`·`paper-claim-audit` (읽음) | 20,705 | 2026-12-02 | MIT | 다른 모델을 리뷰어로 불러 점수·수정·재리뷰를 반복. 주장 감사는 문맥 없는 새 리뷰어가 수행 | 라운드별 리뷰어 메모리 파일, 원문 응답 보존, 종료 조건, `paper-claim-audit`의 "논문의 모든 숫자를 원본 결과 파일과 대조" 절차와 PASS/WARN/FAIL 판정표 | `auto-review-loop/SKILL.md`가 75KB. 교차 모델 호출 설정이 전제 |
| [claesbackman/AI-research-feedback](https://github.com/claesbackman/AI-research-feedback) `review-paper` (읽음) | 685 | 2026-12-10 | MIT | 목표 저널을 지정해 7개 에이전트가 병렬로 투고 전 심사 보고서를 작성 | 에이전트 분담(문체·내부 일관성과 상호 참조·근거 없는 주장·수식과 표기·표와 그림 설명·심사 평가·기여 6문항), **3단계 검증 패스에서 틀렸거나 사소한 지적을 제거** | 경제학 논문(식별 전략·회귀식) 전제. 문항을 재료·ML용으로 바꿔야 함 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `peer-review` (읽음) | 60,185 | 2026-12-07 | MIT | 증거 범위 안에서 건설적 리뷰 초안을 준비 | 주장-증거 대응표 단계, 방법·통계·재현성·윤리·그림 순서의 점검, 저자용과 편집자용 채널 분리 | 실제 심사 의뢰를 받은 사람용 안전 경계가 많아 자기 리뷰에는 과함 |
| [TobiasLee/Rebuttal-Skill](https://github.com/TobiasLee/Rebuttal-Skill) (README 읽음) | 521 | 2026-11-06 | **없음** | 리뷰 분류 → 실험 계획 → 응답 자료 준비 | 0단계 "rebuttal 대 재투고" 판단, 지적을 원자 단위로 쪼개 숨은 의도를 추정, FATAL~MINOR 심각도, P0~P3 실험 우선순위, "직답 → 증거 → 수정" 응답 구조, 5개 출력 모드 | 라이선스 없음. ML 학회 rebuttal 전제 |
| [Jurio0304/Rebuttal-Skills](https://github.com/Jurio0304/Rebuttal-Skills) | 88 | 2026-11-27 | MIT | ICML·NeurIPS·ICLR 경험 기반 rebuttal 스킬 | 미확인 | 별 수 적음 |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) `paper-self-review`·`review-response` (읽음) | 6,183 | 2026-12-07 | MIT | 투고 전 자기 점검 체크리스트 | 6개 영역(구조·논리·인용·주장 감사·그림과 표·명료성)과 주장 감사 출력 형식 | 체크리스트가 일반적이고 얕다. 채점 기준 없음 |
| [SakanaAI/AI-Scientist-v3](https://github.com/SakanaAI/AI-Scientist-v3) `review-paper` (읽음) | 856 | 2026-12-10 | Apache-2.0 | 자동 파이프라인의 리뷰 관문 | 리뷰 결과를 JSON 계약(status·major_comments의 id·section·issue·evidence·requested_change)으로 내고 원고는 건드리지 않음 | 파이프라인 내부용이라 단독 사용은 어려움 |
| [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) (README 읽음) | 580 | 2026-12-06 | MIT | 증거 고정 글쓰기 + 리뷰. `.docx` 변경 내용 추적 되쓰기 지원 | `manuscript_check.py`, `audit_citations.py`(본문과 참고문헌 양방향 대조), 4회 패스 리뷰 | 별 수 적음. 스크립트 품질 미확인 |
| [bahayonghang/academic-writing-skills](https://github.com/bahayonghang/academic-writing-skills) (README 읽음) | 595 | 2026-12-10 | **PolyForm Noncommercial** | 다 쓴 원고의 형식 검사·문헌 검증·문법·AI 티 제거·`paper-audit` | LaTeX 영문 논문용 `latex-paper-en` | 비상업 라이선스. 저자가 감사 보고서는 참고용이라고 밝힘 |
| [lishix520/academic-paper-skills](https://github.com/lishix520/academic-paper-skills) | 1,530 | 2026-01-04 | MIT | 7개 차원 35점 리뷰어 시뮬레이션 | 점수제 개요 평가(README 기재, 채점표 본문은 미확인) | 방치 상태에 가까움 |
| [poldrack/ai-peer-review](https://github.com/poldrack/ai-peer-review) / [AlexWortega/ai-peer-review-skill](https://github.com/AlexWortega/ai-peer-review-skill) | 160 / 81 | 2026-07-05 / 2026-05-08 | MIT | 여러 LLM 리뷰를 모아 메타 리뷰 | 미확인 | 별 수 적고 갱신 뜸 |

### 핵심 규칙 요약

**nature-reviewer**
- 평가 축 5개: 독창성, 과학적 중요성, 학제 간 독자층, 기술적 타당성, 비전문가 가독성. 12축 기술 우려 분류는 빠짐 점검용으로만 쓴다.
- 리뷰어마다 같은 불변 패킷과 미리 정한 강조점만 준다. 다른 리뷰어의 보고서나 공유 우려 목록은 주지 않는다.
- 보고서를 동결한 뒤에만 비교한다. 겹치는 지적은 독립 리뷰의 증거이므로 다양해 보이게 고치지 않는다.
- 모든 지적에 고정 ID(R1-M1 등), 주장 위치, 증거 위치를 단다. 위치를 모르면 지어내지 않고 "없음"으로 표시한다.
- Major만 "Blocking Yes"가 될 수 있고 지적 할당량은 두지 않는다.
- 리뷰 문장에서 em dash·en dash·콜론을 상투적 구두점으로 쓰지 않는다.

**academic-paper-reviewer (Imbad0202)**
- 악마의 변호인은 "가장 강한 반론" 200~300단어, CRITICAL/MAJOR/MINOR 쟁점 목록, 무시된 대안 설명을 반드시 낸다.
- 종합 단계의 모든 지적은 1단계 리뷰어 보고서로 추적돼야 한다(종합자가 비평을 지어내지 않음).
- 재리뷰는 "모두 반영됨"이라고 쓰지 않고 지적마다 수정 원고에서 독립 검증한다.
- 아첨성 판정 부풀리기 금지: 기준을 증거에 적용해 PARTLY_MEETS·DOES_NOT_MEET로 보고한다.
- 모든 비판에 무엇이·어디서·어떻게 고칠지를 포함한다. 리뷰어는 원고를 고치지 않는다.

**review-paper (claesbackman)**
- 7개 에이전트를 병렬로 돌린 뒤 별도 검증 단계에서 틀린 지적과 사소한 지적을 걸러 낸다.
- 에이전트 2는 본문 숫자와 표, 상호 참조, 용어 표류를 본다. 에이전트 3은 인과 과장과 일반화를 본다.
- 에이전트 7은 기여를 6문항으로 평가하고 "가장 가치 있는 수정 하나"를 꼽는다.

**Rebuttal-Skill**
- 먼저 학회의 생성형 AI 정책을 확인한다. 제출 가능한 완성본이 아니라 저자가 고쳐 쓸 자료를 낸다.
- 값 날조, 계획한 실험을 끝난 것처럼 쓰기, 부정적 결과 숨기기를 금지하고 빠진 정보는 보이는 자리표시자로 둔다.

---

## 축 3. AI 글 티 제거 (humanizer류)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) (읽음) | 79,226 | 2026-11-19 | MIT | Wikipedia "Signs of AI writing" 기반 26개 패턴 탐지·재작성 | 단일 `SKILL.md`(34KB). 6개 묶음 분류, "강한 순서" 번호, 사실 보존 검사 단계, "When not to act" 절 | 일반 산문용. 학술 헤지·수동태를 과교정할 수 있음(academic-humanizer가 이 점을 보완) |
| [AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) (읽음) | 7,447 | 2026-12-10 | MIT(GitHub는 NOASSERTION으로 표시, LICENSE 본문은 MIT + blader 출처 표기) | 논문·학위논문·rebuttal·연구비 제안서용 6층 구조 | **Layer 3 "보존할 것"**(증거에 묶인 헤지, 행위자가 무관한 수동태, we, 정의·수식·인용 키), **Layer 4 주장-증거 규율**, Layer 5 저자 문체·학회 어조 맞추기 | Layer 6은 NSF/NIH 제안서용이라 국내 과제에는 맞지 않음 |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) (읽음, 이미 로컬 설치됨) | 19,561 | 2026-03-17 | MIT | 8개 핵심 규칙 + 빠른 점검 + 5개 차원 50점 채점 | 짧은 SKILL.md(2.6KB) + `references/phrases.md`·`structures.md`·`examples.md` 구조. 35/50 미만이면 재작성 | 9개월간 갱신 없음. "수동태 전면 금지·부사 전면 삭제"는 학술 글에 그대로 쓰면 해롭다 |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) (읽음) | 6,652 | 2026-12-10 | MIT | 감사·재작성 스킬. 탐지 전용·제자리 편집·구조 감사 모드 | **P0/P1/P2 심각도 단계**, 편집 계약, 하위 스킬 `preservation-verifier`(내용 보존 검증)·`false-positive-reviewer`(오탐 재검토)·`voice-preserving-rewriter` | 블로그·LinkedIn 등 비학술 프로필 중심. em dash를 "AI 증거가 아니라 문체 지침"으로 다룸 |
| [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) | 454 | 2026-03-18 | MIT | 과학 글의 AI 티 제거 | 미확인 | 9개월간 갱신 없음 |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) `writing-anti-ai` (읽음) | 6,183 | 2026-12-07 | MIT | stop-slop 규칙 + Wikipedia 패턴의 영·중 통합판 | 영어·중국어 흐름 분리 | 원 출처 둘을 합친 것이라 새 내용은 적음 |
| [junbolian/Academic-Humanizer](https://github.com/junbolian/Academic-Humanizer) | 121 | 2026-10-21 | NOASSERTION(미확인) | 영·중 학술 글 AI 어조 제거 + 사실 보존 검증 | 미확인 | 별 수 적음 |
| [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) | 345 | 2026-11-17 | MIT | 55개 패턴, 0~100 점수, 5가지 문체 | 미확인 | — |

### 핵심 규칙 요약

**blader/humanizer가 잡는 26개 패턴 (6묶음)**
- A 말 대신 연출: "X가 아니라 Y", 한 줄 마무리와 극적 단문, 심오해 보이는 경구, 요점 앞의 뜸들이기, 없는 상대와 논쟁.
- B 규칙적 리듬: 억지 3항 나열, 반복되는 문장 첫머리, 만능 연결부호로 쓰는 대시, 겹친 수식어, 하이픈 복합어 남발, 주어 없는 수동태.
- C 부풀리기와 빌린 권위: 과용 단어, 의의 부풀리기, 모호한 연관, 얕은 -ing 구, 판촉 어조, 출처 없는 권위, is/are/has 회피.
- D 규칙적 서식: 장식용 굵은 글씨, 장식용 제목, 둥근 따옴표.
- E 대화·초안 찌꺼기: 챗봇 말투, 지식 한계 변명, 제목을 첫 문장에서 반복, 문서 자체에 대한 서술.
- F 잘못된 독자: 독자가 아는 것을 다시 설명.
- 절차: 표시 → 재작성 → 사실·이름·숫자·인용이 빠지거나 바뀌지 않았는지 검사 → 최종본. 사용자가 글 표본을 주면 표본이 패턴 목록보다 우선한다.

**academic-humanizer가 추가하는 학술 전용 규칙**
- Layer 2 학술 AI 티 11종: 과장 동사, 의의 과장, 빈 강조어, 신규성 덧칠, 판에 박힌 서두, 접속어 과용, 기여 목록 상투구, 인용 몰아넣기, 모호함으로 하는 헤지, 상투적 강조, 절을 쌓은 긴 문장.
- 보존: "suggests·is consistent with" 같은 보정된 동사를 "prove"로 바꾸지 않는다. em dash만은 전부 없앤다.
- 주장-증거: 근거 없는 주장은 증거 위치를 달거나 약화한다. 모호한 크기는 숫자나 범위로 바꾸고 방법·지표·기준선을 밝힌다. 가장 강한 경쟁 방법과의 비교를 앞에 둔다.
- 숫자·수식·인용은 지어내거나 빼거나 바꾸지 않는다. AI 사용 공개를 회피하는 용도가 아니라고 명시한다.

**avoid-ai-writing 심각도**
- P0 신뢰도 파괴(챗봇 흔적, 출처 없는 귀속, 의의 부풀리기), P1 뚜렷한 AI 냄새(단어 목록, 틀에 박힌 구, 동의어 돌려쓰기, 겹친 헤지 예측), P2 문체 다듬기(대시, 3항, 균일한 문단 길이, 접속 부사).

---

## 축 4. 논문 그림 (matplotlib 출판용, 다중 패널, 색·폰트, 개념도)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) `nature-figure` (읽음) | 56,845 | 2026-12-10 | Apache-2.0 | Python/R 논문 그림 작성·감사·내보내기 + 벡터 개념도 + AI 그래픽 초록 | `static/core/contract.md`(그림 계약: 결론 먼저), `references/multipanel-evidence-architecture.md`, 감사 스크립트 4종(`audit_panel_alignment.py`·`audit_figure_collisions.py`·`audit_pdf_text.py`·`validate_figure.py`), `references/qa-contract.md` | `assets/figures4papers/`는 제3자 자료(CC BY-NC)라 별도 고지 파일이 있음. 충돌 감사는 PyMuPDF 필요 |
| [Alto-R/nature-figure-craft](https://github.com/Alto-R/nature-figure-craft) (읽음) | 374 | 2026-11-03 | MIT(코드)·별도 문서 라이선스 | 차트 종류 선택 + Nature 투고용 그림 제작 2개 스킬 | **"실제 지면에 놓일 크기(landed size)" 기준 설계**, `landed_report()`로 실제 Text 객체의 글자 크기를 검증, 의미별 색 사전, 패널을 따로 내보내 벡터 도구에서 조립, 필수 규칙 표 | 별 수 적음. 지도 그림 비중이 큼 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `scientific-visualization`·`matplotlib` (읽음) | 60,185 | 2026-12-07 | MIT | 정직하고 접근 가능한 출판용 그림 작성·감사 | `scripts/palette_audit.py`(대비·회색조), `export_plan.py`(출판사별 내보내기 계획), `image_metadata.py`, `assets/color_palettes.py`(Okabe-Ito·Paul Tol), `references/journal_requirements.md`(확인 날짜 기록) | "팔레트나 DPI만으로 저널 적합이라고 주장하지 말 것"이라고 스스로 제한 |
| [wanshuiyin/…ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `paper-figure`·`paper-illustration` (읽음) | 20,705 | 2026-12-02 | MIT | 실험 결과에서 그림·표 생성, 다른 모델로 그림 품질 리뷰 | **정확성 규칙(항상 구속)과 지침 규칙(기본값)의 분리**, 공용 `paper_plot_style.py`, 그림 종류 자동 선택표, LaTeX 삽입 조각 생성 | 세리프(Times) 기본으로 ML 학회 맞춤 |
| [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers) | 13,013 | 2026-11-22 | **CC BY-NC 4.0** | 상위 AI 학회·저널 논문 그림의 실제 Python 스크립트 모음 | 스킬이 아니라 예제 코드. 막대·비교·레이더·개념 그림의 실물 참고 | 비상업. 코드를 옮기지 말고 구성만 참고 |
| [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana) (README 읽음) | 7,766 | 2026-12-10 | Apache-2.0 | 참조 기반 다중 에이전트 학술 삽화 생성(검색자·기획자·스타일리스트·시각화·비평가) | 5역할 파이프라인과 비평 반복 구조 | 이미지 생성 모델 API 필요. 참조 세트가 CS 중심이고 통계 그림 코드는 아직 미공개(TODO) |
| [google-research/papervizagent](https://github.com/google-research/papervizagent) | 620 | 2026-02-27 | Apache-2.0 | PaperBanana 원본 공개판 | — | 10개월간 갱신 없음. 후속 개발은 dwzhu-pku/PaperBanana |
| [llmsresearch/paperbanana](https://github.com/llmsresearch/paperbanana) | 2,528 | 2026-09-17 | MIT | PaperBanana 비공식 재구현 | 미확인 | — |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) `academic-plotting` (제목 읽음) | 15,163 | 2026-10-11 | MIT | 구조도는 Gemini 이미지 생성, 데이터 그림은 matplotlib | 차트 종류 결정 안내, 이미지 생성 프롬프트 6절 구조, 색상표 | 구조도가 AI 이미지 생성 의존 |
| [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) `scientific-schematics` (제목 읽음) | 2,642 | 2026-11-11 | MIT | 이미지 생성 모델로 개념도 생성, 문서 유형별 품질 기준(저널 8.5/10)으로 재생성 | 용도별 품질 문턱 발상 | AI 생성 이미지 의존. 저널의 AI 이미지 정책 확인 필요 |
| [lgwrightlab/schematic-figure](https://github.com/lgwrightlab/schematic-figure) (제목 읽음) | 237 | 2026-10-14 | MIT | 코드로 벡터 개념도(SVG/PDF) 작성, 선택적으로 Blender 3D | 접수 → 계획(노력의 대부분) → 제작 → 깊이별 점검 → 전달 | 별 수 적음 |
| [TingxiYu/academic-figure-skill](https://github.com/TingxiYu/academic-figure-skill) | 734 | 2026-07-12 | Apache-2.0 | 데이터 이해부터 그림 생성까지 자동 | 미확인 | 5개월간 갱신 없음 |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) `publication-chart-skill` (제목 읽음) | 6,183 | 2026-12-07 | MIT | pubfig·pubtab 도구 기반 그림+표 작업 흐름 | 엑셀 → 출판용 LaTeX 표 | 외부 패키지 의존 |
| [garrettj403/SciencePlots](https://github.com/garrettj403/SciencePlots) | 9,474 | 2026-06-23 | MIT | matplotlib 스타일 파일 모음(스킬 아님) | `science`·`nature`·`ieee` 스타일 | 스킬이 아니라 라이브러리 |

### 핵심 규칙 요약

**nature-figure**
- 코드 전에 그림 계약을 쓴다: 핵심 결론, 증거 사슬, 원형(archetype), 저널·내보내기 조건. 다중 패널 그림은 Results 수준의 질문 하나에 답해야 한다.
- 기본 rcParams: 산세리프(Arial → Helvetica → DejaVu Sans), 글자 7 pt, 위·오른쪽 축선 제거, 축선 0.8, 범례 테두리 없음, `pdf.fonttype=42`, `svg.fonttype=none`. SVG·PDF·TIFF(600 dpi)로 저장.
- 패널이 둘 이상이면 최종 렌더의 플롯 영역 사각형을 측정해 정렬을 검사한다. 허용 오차 1.5 pt이고 실패하면 내보내기를 막는다.
- 그림을 만들거나 고칠 때마다 PDF 기하에서 글자-글자, 글자-선, 잘림 충돌을 감사한다. 내보낸 PDF의 글자 크기 하한은 5 pt.
- 백엔드(Python/R)는 한 번 묻고 기억한다. 미관으로 임의 선택하지 않는다.

**nature-figure-production (Alto-R)**
- 그림 폭은 88 mm 또는 180 mm. 패널이 지면에서 차지할 폭을 먼저 선언하고 그 배율로 글자와 선 굵기를 계산한다.
- 지면 기준 글자 5~12 pt(목표 9~10.5), 축 라벨·눈금·범례 크기를 같게, 축선·눈금 0.6, 선 1.0, 눈금은 바깥 방향.
- rcParams를 믿지 말고 실제 Text 객체를 훑어 하드코딩된 `fontsize=`와 seaborn 덮어쓰기를 잡는다.
- 금지: 그림자·3D 회전·의미 없는 그러데이션, 래스터 업샘플링. 래스터는 300 dpi 이상, 파일 50 MB 이하.
- 무결성: 모든 표식은 데이터 파일로 추적되고, 오차 막대는 SD·SE·CI와 n을 캡션에 밝힌다.

**ARIS paper-figure**
- 정확성 규칙(제외한 데이터를 요약에 넣지 않기, 캡션 주장을 모든 행과 대조, 조건이 다른 실험군을 동급으로 그리지 않기, n 명시, 렌더 결과를 직접 보고 검증)은 어떤 문체 선택으로도 무효화되지 않는다.
- 지침 규칙: 그림 안에 제목을 넣지 않고 LaTeX 캡션에 둔다, 회색조에서 구분되는 색, 단위 있는 축 라벨, 단일 칸 또는 전체 폭, 벡터 PDF.

**K-Dense scientific-visualization**
- 공통 눈금 위의 위치 부호화를 우선한다. 색은 표식·선 종류·직접 라벨과 함께 중복 부호화한다.
- `layout="constrained"`를 쓰고 그 뒤에 `tight_layout()`을 부르지 않는다.
- 저널 요건은 확인 날짜와 함께 기록하고 투고 직전에 저널 페이지를 다시 확인한다.

---

## 축 5. 인용 검증·문헌 조사 (환각 인용 방지)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [markrussinovich/refchecker](https://github.com/markrussinovich/refchecker) (README 읽음) | 594 | 2026-12-09 | MIT | 참고문헌을 Semantic Scholar·OpenAlex·CrossRef·DBLP·ACL Anthology와 대조하고 LLM 웹 검색으로 날조 의심을 표시 | CLI·웹 UI·HTTP API. 스킬에서 CLI를 부르는 도구로 쓰기 좋음 | 스킬이 아니라 도구(설치 필요). CS 데이터베이스 비중이 큼 |
| [wanshuiyin/…ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) `citation-audit`·`citation-crosscheck` (읽음) | 20,705 | 2026-12-02 | MIT | 모든 서지 항목이 실재하고, 귀속이 맞고, **인용된 문맥을 실제로 뒷받침하는지** 문맥 없는 리뷰어로 검증 | (인용 키, 문맥) 쌍 추출, 판정 표(REMOVE·REPLACE-CONTEXT 등), `--soft-only`(인용을 지우지 않고 문장을 약화), 감사 입력 해시 기록 | 교차 모델 리뷰어 전제 |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) `nature-ref-verifier`·`nature-citation`·`nature-academic-search` (읽음) | 56,845 | 2026-12-10 | Apache-2.0 | 참고문헌을 필드 단위로 다중 출처 대조 | **가장 싼 검사 먼저**: DOI를 CrossRef로 조회해 404면 오류, 200이면 제목·저자·권호·쪽을 대조. 심각도 3단계 표, 20건 초과 시 10~15건씩 병렬 서브에이전트 | 문서가 중국어. 중국 데이터베이스(CNKI) 경로 포함 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) Citation-Check 모드·`deep-research` (일부 읽음) | 60,381 | 2026-12-10 | CC BY-NC 4.0 | 인용 존재·주장-출처 정합·수정 후 재검증, PRISMA 체계적 문헌고찰 | 수정 후 인용 재검사, "정확히 인용했지만 출처 내용을 잘못 옮긴 문장도 오류"라는 분류, 철회 논문 검사(선택) | 비상업 |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) `citation-verification` (제목 읽음) | 6,183 | 2026-12-07 | MIT | 쓰는 중 검증 원칙 4개(선제 검증·정본 메타데이터·정보 일치·주장 검증) | "발견 출처와 권위 출처를 구분" | 참고 안내 수준, 스크립트 적음 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `citation-management`·`literature-review`·`paper-lookup` | 60,185 | 2026-12-07 | MIT | 인용 관리와 문헌 조사 | 미확인(본문 열지 않음) | — |
| [google-deepmind/science-skills](https://github.com/google-deepmind/science-skills) | 3,783 | 2026-11-10 | Apache-2.0 | 과학 데이터베이스 조회 스킬. `literature_search_openalex`·`_arxiv`·`_europepmc` | 문헌 검색을 API별 작은 스킬로 나눈 구조 | 생명과학 데이터베이스 중심 |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | 32,041 | **2025-09-30** | MIT | 주제 조사 후 인용 달린 장문 보고서 생성 | 관점별 질문 생성 발상 | 14개월간 갱신 없음. 스킬 아님 |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) | 31,137 | 2026-11-28 | Apache-2.0 | 범용 심층 조사 에이전트 | 미확인 | 학술 인용 검증 전용 아님 |

### 핵심 규칙 요약

- **nature-ref-verifier**: DOI 해석 가능성 검사를 맨 먼저 한다. Critical은 저자 이름·순서 불일치, 저자 누락, 쪽 차이 5 이상, 제목 핵심어 불일치, DOI가 다른 논문을 가리킴이다.
- **ARIS citation-audit**: 서지 실재 여부, 저자·연도·학회 오류, 판본 불일치, 문맥 오용을 따로 판정한다. 인용되지 않은 항목 탐지는 선택 기능이다.
- **claude-scholar ml-paper-writing**: 검증하지 못한 인용은 쓰지 않고 자리표시자로 남겨 사용자에게 알린다. 검색 도구로 찾은 것과 서지 정본은 다른 단계다.

---

## 축 6. 전체 자동 연구 파이프라인 (아이디어→실험→논문)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 무엇을 하는가 | 차용할 만한 핵심 | 한계/주의 |
|---|---|---|---|---|---|---|
| [wanshuiyin/…ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 20,705 | 2026-12-02 | MIT | 아이디어 발굴 → 실험 → 리뷰 반복 → 논문. 마크다운 스킬만으로 구성 | `research-pipeline`·`experiment-audit`·`novelty-check`·`kill-argument`. 스킬 사이를 파일 산출물로 잇는 방식 | ML 실험 전제. 로컬에 일부(paper-poster 등)가 이미 설치돼 있음 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) `academic-pipeline` | 60,381 | 2026-12-10 | CC BY-NC 4.0 | 10단계 오케스트레이터. 사람 확인 지점을 둔 반자동 | "Material Passport"(산출물 이력), 단계별 무결성 관문, 실험은 외부에서 하고 기록만 받는 경계 | README가 "완전 자동화가 아닌 이유"를 설명. 비상업 |
| [SakanaAI/AI-Scientist](https://github.com/SakanaAI/AI-Scientist) | 15,109 | 2026-12-09 | **자체 라이선스**(Responsible AI 계열, AI 생성 공개 의무) | 템플릿 기반 완전 자동 논문 생성 | 리뷰 채점 프롬프트(NeurIPS 양식) | 라이선스 제약. 템플릿 실험에 한정 |
| [SakanaAI/AI-Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2) | 7,616 | 2026-12-09 | 자체 라이선스 | 에이전트 트리 탐색으로 워크숍 수준 논문 | — | 같은 라이선스 제약 |
| [SakanaAI/AI-Scientist-v3](https://github.com/SakanaAI/AI-Scientist-v3) (일부 읽음) | 856 | 2026-12-10 | Apache-2.0 | 코딩 에이전트를 SKILL.md로 조율 | `src/agents/skills/`의 `write-paper`·`validate-paper`·`verify-rubrics`·`scientific-evidence`. `claims_grounding.json`으로 주장 근거를 기계 판독 형식으로 묶음 | 새 레포라 별 수 적음 |
| [aiming-lab/AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) | 15,063 | 2026-08-19 | MIT | 아이디어 한 줄에서 논문까지 자동 | 미확인 | 4개월간 갱신 없음 |
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) | 101,901 | 2026-03-26 | **없음** | 단일 GPU nanochat 학습 실험을 에이전트가 자동 반복 | 실험 반복 루프 발상 | **논문 작성과 무관**. 라이선스 없음. 9개월간 갱신 없음 |
| [EvoScientist/EvoScientist](https://github.com/EvoScientist/EvoScientist) | 5,170 | 2026-12-10 | Apache-2.0 | 자기 진화형 AI 과학자 하네스 | 미확인 | — |
| [HKUDS/AI-Researcher](https://github.com/HKUDS/AI-Researcher) | 5,940 | 2026-11-23 | 없음 | 자율 과학 혁신(NeurIPS 2025) | 미확인 | 라이선스 없음 |
| [SamuelSchmidgall/AgentLaboratory](https://github.com/SamuelSchmidgall/AgentLaboratory) | 5,963 | **2025-08-20** | MIT | 문헌 조사 → 실험 → 보고서 | — | 16개월간 갱신 없음 |
| [EvoMap/AutoResearch](https://github.com/EvoMap/AutoResearch) | 3,126 | 2026-09-16 | Apache-2.0 | 아이디어에서 논문용 증거까지 | 미확인 | — |
| [Ar9av/PaperOrchestra](https://github.com/Ar9av/PaperOrchestra) | 830 | 2026-12-09 | MIT | Google PaperOrchestra 논문을 스킬로 구현한 자동 논문 작성기 | 미확인 | — |

재료 실험 논문에는 "아이디어→실험" 자동화가 맞지 않는다. 이 축에서는 파이프라인 전체가 아니라 **단계 사이의 관문 설계**(주장 근거 묶기, 숫자 감사, 리뷰 반복의 종료 조건)만 차용하는 것이 현실적이다.

---

## 색인·모음 (직접 쓰기보다 탐색용)

| 레포 | 별 수 | 마지막 커밋 | 라이선스 | 비고 |
|---|---|---|---|---|
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 81,398 | 2026-09-18 | 없음 | 범용 목록. 학술 항목은 적음 |
| [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills) | 125 | 2026-12-10 | CC0-1.0 | 학술 스킬 색인(문헌 검색~동료 심사). 이번 조사에서 후보 발굴에 사용 |
| [HughYau/AcademicForge](https://github.com/HughYau/AcademicForge) | 2,690 | 2026-11-01 | MIT(LICENSE 본문) | 학술 스킬 큐레이션 묶음 |
| [luwill/research-skills](https://github.com/luwill/research-skills) | 896 | 2026-11-06 | 없음 | 의료영상 리뷰·연구 제안서·슬라이드·문헌 검색 스킬. 라이선스 없음 |
| [pedrohcgs/claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) | 1,779 | 2026-11-07 | MIT | 학술 연구용 Claude Code 템플릿. ARIS가 그림 지침의 출처로 인용 |
| [zsyggg/paper-craft-skills](https://github.com/zsyggg/paper-craft-skills) | 1,622 | 2026-05-29 | 없음 | 논문 해설·만화·요약. 작성·리뷰용 아님 |

---

## 신뢰도·인기·최신성 기준 상위 추천 10개

1. **Yuan1z0825/nature-skills** (56,845, Apache-2.0, 전날 커밋). 작성·리뷰·응답·그림·인용 검증을 한 저자가 같은 구조로 만들어 6개 축 중 5개를 덮는다. `manifest.yaml` 라우터 + 조각 구조는 새 스킬의 뼈대로 삼기 좋고, 라이선스가 가장 자유롭다. 그림 감사 스크립트 4종은 이번 조사에서 본 것 중 가장 구체적이다.
2. **AIScientists-Dev/academic-humanizer** (7,447, MIT, 전날 커밋). 일반 humanizer가 학술 글을 망치는 지점(헤지·수동태·we)을 "보존 목록"으로 막고 주장-증거 규율을 붙였다. 축 3은 이것을 기준으로 삼고 blader 목록을 보조로 쓰는 편이 맞다.
3. **blader/humanizer** (79,226, MIT, 11월 커밋). 패턴 목록의 원전이다. 26개 패턴의 묶음 분류와 "언제 손대지 않는가" 절을 차용한다.
4. **wanshuiyin/Auto-claude-code-research-in-sleep (ARIS)** (20,705, MIT, 12월 초 커밋). `paper-write`의 Key Rules와 5회 감사, `paper-claim-audit`(숫자 대 원본 결과), `citation-audit`(문맥 적합성), `paper-figure`의 정확성/지침 분리가 각각 따로 떼어 쓸 만하다.
5. **Imbad0202/academic-research-skills** (60,381, CC BY-NC, 전날 커밋). 리뷰어 패널 설계와 Anti-Patterns, 재리뷰 검증, 보정용 평가 세트가 가장 성숙했다. 비상업 라이선스이므로 문구를 옮기지 않고 설계만 참고한다.
6. **K-Dense-AI/scientific-agent-skills** (60,185, MIT, 12월 커밋). `scientific-visualization`의 팔레트 감사·내보내기 계획 스크립트와 `scientific-writing`의 날조 금지·증거 결합 규칙이 쓸 만하다.
7. **Alto-R/nature-figure-craft** (374, MIT, 11월 커밋). 별 수는 적지만 "지면 실제 크기 기준" 글자 규칙과 실제 Text 객체 검증은 다른 스킬에 없는 실전 규칙이다. 기존 `report-figure` 스킬과 합치기 쉽다.
8. **claesbackman/AI-research-feedback** (685, MIT, 전날 커밋). 7개 에이전트 분담과 "지적 검증 후 제거" 단계가 리뷰 잡음을 줄인다. 문항만 재료·ML용으로 바꾸면 된다.
9. **Master-cai/Research-Paper-Writing-Skills** (8,954, MIT, 6월 커밋). 짧은 SKILL.md + 섹션별 references 구조의 모범이다. 문단 명료성 검사와 역개요는 분야와 무관하게 쓸 수 있다.
10. **markrussinovich/refchecker** (594, MIT, 12월 커밋). 스킬이 아니라 도구지만 참고문헌 실재 검증을 여러 데이터베이스로 자동화한다. 인용 검증 스킬이 부르는 백엔드로 적합하다.

보조 후보: **conorbronsdon/avoid-ai-writing**(P0~P2 심각도와 보존 검증 하위 스킬), **WantongC/journal-adapt-writing-skill**(저널별 동적 스킬 발상), **labarba/sciwrite**(6회 감사와 출력 형식), **TobiasLee/Rebuttal-Skill**(rebuttal 구조, 단 라이선스 없음).

## 경고 목록: 인기는 있지만 방치됐거나 목적에 맞지 않는 것

- **karpathy/autoresearch** (101,901): 논문 작성과 무관한 학습 실험 자동화다. 라이선스가 없고 2026-03-26 이후 푸시가 없다.
- **stanford-oval/storm** (32,041): 마지막 푸시가 2025-09-30이다. 스킬이 아니고 위키식 보고서 생성기다.
- **SamuelSchmidgall/AgentLaboratory** (5,963): 마지막 푸시가 2025-08-20이다.
- **Leey21/awesome-ai-research-writing** (36,680): 프롬프트 모음이고 라이선스가 없으며 2026-08-19 이후 갱신이 없다.
- **ComposioHQ/awesome-claude-skills** (81,398): 범용 목록이라 학술 항목이 얕다. 라이선스 없음, 2026-09-18 이후 갱신 없음.
- **hardikpandya/stop-slop** (19,561): 2026-03-17 이후 갱신이 없다. "수동태 금지·부사 전부 삭제" 규칙은 학술 글에 그대로 적용하면 안 된다.
- **lishix520/academic-paper-skills** (1,530): 철학 논문용이고 2026-01-04 이후 갱신이 없다.
- **aiming-lab/AutoResearchClaw** (15,063): 2026-08-19 이후 갱신이 없다. 완전 자동 논문 생성은 상위 저널 투고 목적과 맞지 않는다.
- **SakanaAI/AI-Scientist, -v2**: 자체 라이선스(AI 생성 사실 공개 의무 등)라 차용에 제약이 있다. v3만 Apache-2.0이다.
- **google-research/papervizagent** (620): 2026-02-27 이후 갱신이 없다. 후속은 dwzhu-pku/PaperBanana다.
- **라이선스 주의**: Imbad0202(CC BY-NC), bahayonghang(PolyForm Noncommercial), figures4papers(CC BY-NC)는 비상업 조건이다. Rebuttal-Skill, luwill/research-skills, HKUDS/AI-Researcher, paper-craft-skills는 라이선스가 없다.
- **AI 생성 개념도**: scientific-schematics, academic-plotting, PaperBanana는 이미지 생성 모델에 의존한다. 저널마다 AI 생성 이미지 정책이 다르므로 투고용 그림에는 코드 기반 벡터 방식(nature-figure의 vector-schematic, lgwrightlab/schematic-figure)이 안전하다.

## 확인하지 못한 것

- 표에서 "미확인"으로 적은 레포는 SKILL.md 본문을 열지 않았다.
- Anthropic의 "Claude Science" 제품에 내장된 `figure-style` 스킬은 ARIS가 출처(Apache-2.0)로 인용하지만 공식 공개 레포를 찾지 못했다. 제3자가 추출해 올린 레포만 보였다(별 1~2개).
- 스크립트(감사 도구 등)는 읽기만 했고 실행해 보지 않았으므로 실제 동작 품질은 확인하지 못했다.
- 별 수의 진위(구매·봇 여부)는 검증하지 않았다. 일부 레포는 생성 시점 대비 별 수가 매우 빠르게 늘었다.

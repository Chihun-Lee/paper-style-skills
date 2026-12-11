"""profile.json + stats → 스킬 폴더의 data/·references/lab_style_profile.md 생성"""
import json, os, re, shutil
H = os.path.dirname(os.path.abspath(__file__)); D = f'{H}/_work'
SK = os.path.dirname(H)  # build/의 상위 = 스킬 폴더
P = json.load(open(f'{H}/profile.json')); K = json.load(open(f'{D}/stats_kor.json'))
json.dump(P, open(f'{SK}/data/profile.json', 'w'), ensure_ascii=False, indent=1)
shutil.copy(f'{D}/vocab_kor.json', f'{SK}/data/lab_vocab.json')
open(f'{SK}/data/verbs_all.txt', 'w').write('\n'.join(w for w, c, r, d, z in K['lemma']['VERB']))
T = P['transitions']; L = []; A = L.append
def line(ws, rate): return ', '.join(f'{w} ({rate[w]})' for w in ws)
A('# 랩 문체 프로필 (국내 나노광학 연구실 150편, 2010~2023)\n')
A(f"기준: 랩 주도 + 한국인 제1저자 논문 {P['corpus']['papers']}편, 문장 {P['corpus']['sentences']:,}개, {P['corpus']['words']:,}단어. 산출 방법은 `build/README.md`.")
A('괄호 안 숫자는 1만 단어당 빈도다. 숫자가 클수록 먼저 고른다.\n')
A('## 1. 우선 사용 동사\n')
v = P['preferred']['VERB']; r = P['preferred_rate']['VERB']
A('**1군 (5 이상, 기본으로 쓴다)**: ' + line([w for w in v if r[w] >= 5], r) + '\n')
A('**2군 (2~5)**: ' + line([w for w in v if 2 <= r[w] < 5], r) + '\n')
A('**3군 (2 미만, 필요할 때)**: ' + line([w for w in v if r[w] < 2], r) + '\n')
A('"we"가 주어일 때: ' + ', '.join(f'{w} ({c}회)' for w, c in P['we_verbs'][:24]) + '\n')
A('## 2. 우선 사용 형용사\n'); a = P['preferred']['ADJ']; r = P['preferred_rate']['ADJ']
A(line(a, r) + '\n')
A('## 3. 우선 사용 부사\n'); a = P['preferred']['ADV']; r = P['preferred_rate']['ADV']
A(line(a, r) + '\n')
A('## 4. 우선 사용 일반 명사\n'); a = P['preferred']['NOUN']; r = P['preferred_rate']['NOUN']
A(line(a[:80], r) + '\n')
A('## 5. 연결어 (1만 단어당 / 문두 횟수)\n')
A('논문 본문 5,000단어 기준으로 환산하면 1만 단어당 수치의 절반이 적정 횟수다.\n')
A('| 연결어 | 1만 단어당 | 문두 횟수 | 5,000단어 논문의 적정 횟수 |\n|---|---|---|---|')
for t in ('however', 'therefore', 'in addition', 'furthermore', 'thus', 'moreover', 'for example', 'in contrast', 'as a result', 'on the other hand', 'consequently', 'hence', 'finally', 'in particular', 'additionally', 'for instance', 'similarly', 'meanwhile', 'in other words', 'subsequently', 'nevertheless', 'specifically', 'interestingly', 'notably'):
    A(f"| {t.capitalize()}, | {T[t]['per10k']} | {T[t]['initial']} | {max(0, round(T[t]['per10k'] / 2))}회 안팎 |")
A('')
A('문장 중간에서 쓰는 틀: ' + ', '.join(f"{t} ({T[t]['per10k']})" for t in ('can be', 'also', 'such as', 'due to', 'various', 'based on', 'which is', 'respectively', 'by using', 'compared to', 'as shown in', 'i.e.', 'because of', 'owing to', 'according to', 'in terms of', 'as well as', 'not only', 'with respect to', 'in order to', 'a variety of')) + '\n')
A('## 6. 문장을 여는 말\n')
A('첫 단어 비율(%): ' + ', '.join(f'{w} {p}' for w, c, p in P['first1'][:30] if w not in ('Figure', 'Metasurfaces')) + '\n')
A('첫 두 단어 비율(%): ' + ', '.join(f'{w} {p}' for w, c, p in P['first2'][:45] if not re.search('phase|optical|refractive|measured', w)) + '\n')
A('## 7. 표현 틀 (사용 논문 수)\n')
DOM = re.compile(r'refractive|optical|incident|light|visible|electric|unit cell|wavelength|metasurface|polariz|thickness|phase|beam|lithograph|vapor|ministry|science|korea|foundation|hyundai|plasmon|hall|glass|substrate|intensity|magnetic|etch|sem |cr |fig|deposit|field|index|structure|size of|near|temperature|resolution|amplitude|geometr|dispersion|continuum|medium|surface|layer|center|top |diameter|transmitted|array')
for k, n in (('3', 70), ('4', 45), ('5', 18)):
    A(f'{k}단어: ' + ', '.join(f'{g} ({d})' for g, c, d in K['ngram'][k] if not DOM.search(g))[:4000].rsplit(', ', 1)[0] if False else f'{k}단어: ' + ', '.join([f'{g} ({d})' for g, c, d in K['ngram'][k] if not DOM.search(g)][:n]) + '\n')
A('## 8. 금지어와 제한어 (100만 단어당 실측)\n')
A('**금지 (랩 15회 미만)**: ' + ', '.join(P['ai_ban']) + '\n')
A('**논문 한 편에 한 번 이하 (랩 15~60회)**: ' + ', '.join(P['ai_rare']) + '\n')
ok = ['novel', 'robust', 'promising', 'furthermore', 'moreover', 'significant', 'significantly', 'facilitate', 'unprecedented', 'versatile', 'diverse', 'numerous', 'essential', 'key', 'overall', 'additionally', 'thereby', 'effectively', 'successfully', 'efficiently', 'excellent', 'remarkable', 'great', 'various', 'utilize', 'enable', 'enhance', 'offer', 'ensure', 'validate', 'explore', 'reveal', 'crucial']
A('**AI 티로 의심받지만 랩이 실제로 쓴 단어 (허용, 괄호는 100만 단어당)**: ' + ', '.join(f"{w} ({P['ai_rate'][w]})" for w in ok) + '\n')
A('허용 단어도 랩 빈도를 넘기지 않는다. 5,000단어 논문이면 100만 단어당 200회가 1회에 해당한다. 예: novel, robust, promising은 각 1회 이하. significant는 통계적 유의성을 말할 때가 아니면 숫자로 바꾼다.\n')
A('관용구 실측(100만 단어당): ' + ', '.join(f"{k.replace('(?:', '(').replace('?', '')} {v}" for k, v in sorted(P['extra_per_million'].items(), key=lambda x: -x[1])) + '\n')
A('## 9. 수치 요약\n')
sl = P['sent_len']; pp = P['punct_per_1000w']
A(f"- 문장 길이: 평균 {sl['mean']}, 중앙값 {sl['median']}, 75% {sl['p75']}, 90% {sl['p90']}단어. 36단어 이상 {sl['share_gt35']:.0%}.")
A(f"- 문단: 문장 {P['para']['sent_median']}개(중앙값), {P['para']['words_median']}단어(중앙값).")
A(f"- 수동태 포함 문장 {P['passive_share']:.0%}, we/our 포함 문장 {P['we_share']:.0%}, 문장당 쉼표 {P['commas_per_sent']}개.")
A(f"- 1,000단어당 콜론 {pp.get(':')}, 세미콜론 {pp.get(';')}, 엠 대시 {pp.get('—')}, 괄호 {pp.get('(')}.")
A('- 조동사(1,000단어당): ' + ', '.join(f'{k} {v}' for k, v in P['modal'].items() if len(k) < 7) + '.')
open(f'{SK}/references/lab_style_profile.md', 'w').write('\n'.join(L) + '\n')
print('written', len(L))

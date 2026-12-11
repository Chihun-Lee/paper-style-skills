"""stats_*.json → 전문용어 제외 단어표, 보고서(md), 전체 빈도(csv), 스킬용 profile.json"""
import json, csv, re, os, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_work'); H = os.path.dirname(D)
S = {k: json.load(open(f'{D}/stats_{k}.json')) for k in ('all', 'kor', 'kor_research')}
meta = json.load(open(f'{D}/meta.json'))
K = S['kor']; NP = K['papers']
# ── 전문용어(분야 용어)·기능어 제외 목록: 상위 목록을 직접 읽고 분류 (2026-12-11)
JARGON = {
'VERB': set('''polarize scatter coat cool couple etch deposit transmit propagate modulate reflect pattern tune scan sense emit confine
encode localize train stack attach excite absorb rotate reconstruct amplify cure dope imprint diffract print anneal illuminate project
synthesize bind mode figure be accord owe base shape switch guide shift focus break expose retrieve display treat have desire
pass act range surround resolve learn'''.split()),
'ADJ': set('''optical chiral topological refractive plasmonic light visible photonic electric meta dielectric radiative negative tunable thin
magnetic holographic structural thermal focal metamaterial mechanical geometric spatial hyperbolic electrical acoustic elastic
electromagnetic periodic solar metallic non dimensional resonant active flexible piezoelectric thick top near circular bulk sub spectral
soft selective infrared linear angular flat red chiroptical double cross random blue spherical far vertical amorphous asymmetric nonlinear
achromatic polarized molecular hybrid structured longitudinal white solid computational gradient atmospheric transparent ambient multilayer
quantum auxetic reflective flexural harmonic vectorial geometrical half mass lateral supplementary green square wavelength multi fabricated
symmetric cylindrical multipolar parallel dual mixed diffractive electronic broadband atomic liquid bottom finite forward organic black
hierarchical chromatic frequency shaped directional achiral spontaneous curved phononic dipolar nanophotonic multifunctional conductive sized
rectangular simulated anisotropic horizontal local measured deep dynamic continuous external ultra like due such other same many several
more most less few first second third next only able positive free real total maximum average constant normal natural whole
commercial functional artificial intrinsic scalable compact uniform sharp weak strong long short full dependent independent opposite
initial final relative standard individual identical wavefront composite imaginary perpendicular pure'''.split()),
'ADV': set('''circularly electrically spatially linearly thermally locally vertically topologically periodically horizontally optically
spectrally randomly tightly dynamically forward right back away close above near long about all just second less more most first
far well only even much very too enough now again together artificially naturally physically inversely'''.split()),
}
NOUN_GENERAL = set('''method result process property application efficiency effect range condition size study parameter change order component
type performance region approach addition example scale solution value difference research sample ratio shape number factor information
technique step interaction section function case characteristic measurement target enhancement control work term regime development
mechanism limitation feature cost use problem phenomenon technology increase platform advantage part concept analysis level rate degree
position optimization potential way generation form functionality experiment principle limit operation ability calculation capability
quality behavior challenge combination amount aspect configuration error theory dimension detection sensitivity production design
structure material system device time simulation model fabrication response direction area distribution contrast'''.split())
MINDF = round(NP * 0.15)
def general(pos, n):
    out = []
    for w, c, r, d, z in K['lemma'][pos]:
        if pos == 'NOUN':
            if w not in NOUN_GENERAL: continue
        elif w in JARGON[pos] or d < MINDF: continue
        out.append((w, c, r, d))
    return out[:n]
G = {p: general(p, n) for p, n in (('VERB', 150), ('ADJ', 90), ('ADV', 80), ('NOUN', 110))}
# 전체 빈도 csv
with open(f'{H}/단어빈도_전체.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w_ = csv.writer(f); w_.writerow(['품사', '단어(기본형)', '횟수', '1만 단어당', '사용 논문 수(150편 중)', '일반영어 Zipf', '분류'])
    for p in ('VERB', 'ADJ', 'ADV', 'NOUN'):
        for w, c, r, d, z in K['lemma'][p]:
            if p == 'NOUN': cls = '일반' if w in NOUN_GENERAL else '전문용어/기타'
            else: cls = '전문용어/기능어' if w in JARGON[p] else ('일반' if d >= MINDF else '저빈도')
            w_.writerow([p, w, c, r, d, z, cls])
# AI 티 단어: 원문 정규식으로 다시 세기(하이픈·접속사 포함)
kor_keys = [k for k in meta if meta[k]['kor_first'] and meta[k]['lab_led']]
raw = ' '.join(open(f'{D}/txt/{k}.txt').read().lower() for k in kor_keys)
raw = re.sub(r'-\n', '', raw); nraw = len(re.findall(r'[a-z]+', raw))
def pm(pat): return round(len(re.findall(pat, raw)) / nraw * 1e6, 1)
EXTRA = {w: pm(r'\b' + w + r'\b') for w in ('whereas', 'albeit', 'state-of-the-art', 'cutting-edge', 'delve', 'underscore', 'pivotal', 'tapestry', 'realm', 'landscape', 'leverage', 'showcase', 'intricate', 'seamless', 'testament', 'crucial', 'notably', 'comprehensive', 'in the realm of', 'plays a (?:crucial|key|pivotal|vital|important) role', 'it is worth noting', 'not only', 'paves? the way', 'sheds? light', 'a wide range of', 'a variety of', 'in recent years', 'attracted (?:much|great|considerable|significant|tremendous|increasing|a lot of) attention')}
ai = {w: (r, d) for w, c, r, d in K['ai_words']}
NOTBAN = {'whereas', 'emphasize', 'state-of-the-art'}  # 원문 집계로는 실제 사용됨(whereas 205, state-of-the-art 22)
BAN = sorted(set(w for w, (r, d) in ai.items() if r < 15) - NOTBAN)
RARE = sorted([w for w, (r, d) in ai.items() if 15 <= r < 60] + ['emphasize', 'state-of-the-art'])
prof = dict(
    corpus=dict(papers=NP, sentences=K['sentences'], words=K['words'], all_papers=S['all']['papers'], all_words=S['all']['words']),
    sent_len=K['sent_len'], para=K['para'], passive_share=K['passive_share'], we_share=K['we_share'],
    commas_per_sent=K['commas_per_sent'], punct_per_1000w=K['punct_per_1000w'], modal=K['modal'],
    preferred={p: [w for w, c, r, d in G[p]] for p in G},
    preferred_rate={p: {w: r for w, c, r, d in G[p]} for p in G},
    transitions={t: dict(per10k=r, initial=i, papers=d) for t, c, r, i, d in K['trans']},
    we_verbs=K['we_verbs'][:40], first1=K['first1'][:40], first2=K['first2'][:60],
    ai_ban=BAN, ai_rare=RARE, ai_rate={w: r for w, (r, d) in ai.items()}, extra_per_million=EXTRA,
    targets=dict(sent_median_max=20, sent_mean_max=21, sent_p90_max=30, sent_hard_max=35, share_gt30_max=0.10,
                 colon_per_1000w_max=0.3, semicolon_per_1000w_max=0.3, emdash_max=0, preferred_verb_share_min=0.70))
json.dump(prof, open(f'{H}/profile.json', 'w'), ensure_ascii=False, indent=1)
# ── 보고서
L = []; A = L.append
def tbl(rows, head): 
    A('| ' + ' | '.join(head) + ' |'); A('|' + '---|' * len(head))
    for r in rows: A('| ' + ' | '.join(str(x) for x in r) + ' |')
    A('')
def cols(items, n=4, fmt=lambda x: f'{x[0]} ({x[2]})'):
    rows = []; k = (len(items) + n - 1) // n
    for i in range(k): rows.append([fmt(items[i + j * k]) if i + j * k < len(items) else '' for j in range(n)])
    return rows
A('# 국내 나노광학 연구실 논문 문체 통계 (2010~2023)\n')
A(f'작성 2026-12-11. 원자료는 연구실 논문 PDF 모음이다. 2023년까지 발표 목록 300편 중 PDF가 있는 {S["all"]["papers"]}편을 썼다.\n')
A('## 1. 코퍼스\n')
tbl([[n, S[k]['papers'], f"{S[k]['sentences']:,}", f"{S[k]['words']:,}", S[k]['sent_len']['mean'], S[k]['sent_len']['median']] for n, k in (('전체', 'all'), ('랩 주도 + 한국인 제1저자 (기준)', 'kor'), ('위에서 리뷰 논문 제외', 'kor_research'))],
    ['묶음', '논문 수', '문장 수', '단어 수', '문장 길이 평균', '중앙값'])
A('아래 수치는 모두 "랩 주도 + 한국인 제1저자" 150편 기준이다. 참고문헌, 사사, 그림 설명, 머리말, 수식 줄은 뺐다. 품사와 기본형은 spaCy(en_core_web_sm)로 붙였다. PDF에서 뽑은 글이라 일부 문장 경계와 품사에 오류가 있다.\n')
A('전문용어 제외는 자동 기준이 아니다. 품사별 상위 목록을 읽고 분야 용어(metasurface, plasmonic, etch 등)와 기능어를 직접 골라 뺐다. 빼기 전 전체 목록은 `단어빈도_전체.csv`에 분류 표시와 함께 있다.\n')
A('## 2. 문장과 문단\n')
sl = K['sent_len']
tbl([['문장 길이 평균 / 중앙값', f"{sl['mean']} / {sl['median']} 단어"], ['하위 10% / 25% / 75% / 90% / 95%', f"{sl['p10']} / {sl['p25']} / {sl['p75']} / {sl['p90']} / {sl['p95']}"],
     ['15단어 이하', f"{sl['share_le15']:.1%}"], ['16~25단어', f"{sl['share_16_25']:.1%}"], ['26~35단어', f"{sl['share_26_35']:.1%}"], ['36단어 이상', f"{sl['share_gt35']:.1%}"],
     ['문단당 문장 수 평균 / 중앙값', f"{K['para']['sent_mean']} / {K['para']['sent_median']}"], ['문단 길이 중앙값', f"{K['para']['words_median']} 단어"],
     ['문장당 쉼표', K['commas_per_sent']], ['문장당 종속절·등위절', K['subclauses_per_sent']],
     ['수동태가 들어간 문장', f"{K['passive_share']:.1%}"], ['we/our가 들어간 문장', f"{K['we_share']:.1%}"]], ['항목', '값'])
pp = K['punct_per_1000w']
A('문장부호 (1,000단어당)\n')
tbl([['괄호 (', pp.get('(', 0)], ['세미콜론 ;', pp.get(';', 0)], ['콜론 :', pp.get(':', 0)], ['엔 대시 –', pp.get('–', 0)], ['엠 대시 —', pp.get('—', 0)], ['물음표', pp.get('?', 0)]], ['부호', '빈도'])
A('엠 대시는 사실상 쓰지 않았다. 콜론과 세미콜론은 1,000단어에 한두 번이다.\n')
A('조동사 (1,000단어당): ' + ', '.join(f'{k} {v}' for k, v in K['modal'].items() if k.isalpha() and len(k) < 8) + '\n')
A('can이 압도적이다. may, might, could 같은 약한 추측 표현은 드물다.\n')
A('## 3. 문장을 여는 말\n')
A('첫 단어 (전체 문장 중 %)\n'); tbl(cols(K['first1'][:48], 4, lambda x: f'{x[0]} {x[2]}%'), ['', '', '', ''])
A('첫 두 단어 (전체 문장 중 %)\n'); tbl(cols([x for x in K['first2'] if x[0] not in ('Results and',)][:60], 4, lambda x: f'{x[0]} {x[2]}%'), ['', '', '', ''])
A('첫 세 단어 (횟수)\n'); tbl(cols([(w, c, c) for w, c in K['first3'] if not re.search(r'et al|Results and|refractive|unit cell|spin Hall|electric field|meta atoms|Metasurfaces|metasurface|optical', w)][:48], 4, lambda x: f'{x[0]} {x[1]}'), ['', '', '', ''])
A('"we"가 주어일 때 동사 (횟수): ' + ', '.join(f'{w} {c}' for w, c in K['we_verbs'][:40]) + '\n')
A('## 4. 연결어와 관용 표현\n')
A('1만 단어당 빈도 / 문장 맨 앞에 온 횟수 / 사용 논문 수(150편 중)\n')
tbl([[t, r, i, d] for t, c, r, i, d in K['trans'] if d >= 9][:75], ['표현', '1만 단어당', '문두 횟수', '논문 수'])
A('## 5. 자주 쓰는 일반 단어 (전문용어 제외)\n')
names = {'VERB': '동사', 'ADJ': '형용사', 'ADV': '부사', 'NOUN': '일반 명사'}
for p in ('VERB', 'ADJ', 'ADV', 'NOUN'):
    A(f'### {names[p]} 상위 {len(G[p])}개 — 단어 (1만 단어당 빈도)\n'); tbl(cols(G[p], 5), [''] * 5)
A('## 6. 자주 쓰는 표현 틀 (3~5단어, 사용 논문 수 기준)\n')
DOM = re.compile(r'refractive|optical|incident|light|visible|electric|unit cell|wavelength|metasurface|polariz|thickness|phase|beam|lithograph|vapor|ministry|science|korea|foundation|hyundai|plasmon|hall|glass|substrate|intensity|magnetic|etch|sem |cr |fig|deposit|field|index|structure|size of|near|temperature|resolution|amplitude|geometr|dispersion|continuum|medium|surface|layer|center|top |diameter|transmitted|array')
for k in ('3', '4', '5'):
    items = [(g, c, d) for g, c, d in K['ngram'][k] if not DOM.search(g)][: {'3': 90, '4': 60, '5': 24}[k]]
    A(f'{k}단어\n'); tbl(cols(items, 3, lambda x: f'{x[0]} ({x[2]}편)'), ['', '', ''])
A('## 7. AI 글에서 과용된다고 알려진 단어의 실제 사용 빈도\n')
A('100만 단어당 빈도와 사용 논문 수다. 2023년까지의 글이라 생성형 AI의 영향이 거의 없는 기준선이다.\n')
A('### 랩이 거의 쓰지 않은 단어 (100만 단어당 15회 미만) → 작성 시 금지\n'); A(', '.join(f'{w} {ai[w][0] if w in ai else EXTRA.get(w, 0)}' for w in BAN) + '\n')
A('### 드물게 쓴 단어 (15~60회) → 논문 한 편에 한 번 이하\n'); A(', '.join(f'{w} {ai[w][0] if ai[w][0] else EXTRA.get(w, 0)}' for w in RARE) + '\n')
A('### AI 티로 의심받지만 랩이 실제로 자주 쓴 단어 (60회 이상) → 써도 됨\n')
A(', '.join(f'{w} {r}' for w, (r, d) in sorted(ai.items(), key=lambda x: -x[1][0]) if 60 <= r < 600 and w in ('novel', 'robust', 'promising', 'furthermore', 'moreover', 'significant', 'significantly', 'facilitate', 'crucial', 'unprecedented', 'versatile', 'diverse', 'numerous', 'essential', 'key', 'overall', 'additionally', 'thereby', 'effectively', 'successfully', 'efficiently', 'excellent', 'remarkable', 'great', 'various', 'utilize', 'enable', 'enhance', 'offer', 'ensure', 'validate', 'explore', 'reveal')) + '\n')
A('### 관용구 (100만 단어당, 원문 정규식 집계)\n'); tbl([[k.replace('|', '/'), v] for k, v in sorted(EXTRA.items(), key=lambda x: -x[1])], ['표현', '100만 단어당'])
A('## 8. 한국인 저자 글에서 두드러지는 특징 (수치 근거)\n')
T = {t: (r, i, d) for t, c, r, i, d in K['trans']}
A(f'''- 문장을 관사나 지시어로 연다. The {dict((w, p) for w, c, p in K['first1'])['The']}%, In 6.7%, This 4.2%. 분사구문이나 부사절로 여는 문장은 적다.
- 연결어를 문장 맨 앞에 두고 쉼표를 찍는다. However {T['however'][1]}회, Therefore {T['therefore'][1]}회, In addition {T['in addition'][1]}회, Furthermore {T['furthermore'][1]}회, Moreover {T['moreover'][1]}회, On the other hand {T['on the other hand'][1]}회.
- can be + 과거분사가 가장 흔한 틀이다(1만 단어당 {T['can be'][0]}회). can be used to, can be applied to, can be controlled by, can be achieved by.
- 수동태가 문장의 절반에 가깝다({K['passive_share']:.0%}). we 문장은 {K['we_share']:.0%}이고, 주로 demonstrate, use, propose, introduce, present와 함께 쓴다.
- respectively({T['respectively'][2]}편), such as({T['such as'][2]}편), various({T['various'][2]}편), due to({T['due to'][2]}편), by using({T['by using'][2]}편), compared to({T['compared to'][2]}편)를 즐겨 쓴다.
- 명사를 of로 잇는 구가 많다. the size of the, the thickness of the, the effect of the, the number of.
- 문단 첫 문장은 In this work/study, Here, we, To overcome, As a proof of concept처럼 목적을 바로 밝힌다.
- 추측 표현이 적다. may 0.44, might 0.04(1,000단어당). 대신 is expected to, we believe that을 쓴다.
''')
open(f'{H}/랩코퍼스_문체통계.md', 'w').write('\n'.join(L))
print('ok', {p: len(G[p]) for p in G}, 'ban', len(BAN), BAN, '\nrare', RARE, '\nextra', EXTRA)

#!/usr/bin/env python3
"""논문 초안 문체 검사 (표준 라이브러리만 사용).

랩 코퍼스(국내 나노광학 연구실 150편, 2010~2023) 통계와 작성 목표에 초안을 대조한다.
  python3 style_check.py draft.tex [more.tex ...] [--json] [--all-long]
입력: .tex .md .txt (그대로), .pdf (pdftotext 필요), .docx (본문 XML에서 추출)
검사: 문장 길이 / 콜론·세미콜론·대시 / 금지어·제한어 / AI 글 상투 패턴 /
      랩 어휘에 없는 단어 / 우선 동사 비율 / 연결어 빈도 / 문두 반복 / 문단 길이
종료 코드: 실패 항목이 있으면 1.
"""
import json, os, re, subprocess, sys, zipfile, statistics as st, collections

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), 'data')
P = json.load(open(os.path.join(DATA, 'profile.json')))
VOCAB = json.load(open(os.path.join(DATA, 'lab_vocab.json')))
T = P['targets']

STOP = set('''a an the and or but if then than that this these those there here it its is are was were be been being am do does did
done have has had having not no nor so as at by for from in into of on onto to with without within over under between among through
during before after above below up down out off about against along across behind beyond per via we our us they their them he she
his her i you your which who whom whose what when where why how can could may might must shall should will would also only both
each either neither one two three four five six seven eight nine ten first second third more most less least much many few several
such same other another all any some every very too just even still yet however therefore thus hence'''.split())
PP_IRREG = 'known shown given made found seen done taken chosen grown written driven built set held kept put led left paid sent spent cut read brought thought'.split()


def read(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.pdf':
        return subprocess.run(['pdftotext', '-enc', 'UTF-8', path, '-'], capture_output=True, text=True).stdout
    if ext == '.docx':
        xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8', 'ignore')
        xml = re.sub(r'</w:p>', '\n\n', xml)
        return re.sub(r'<[^>]+>', '', xml)
    return open(path, encoding='utf-8', errors='ignore').read()


def strip_tex(t):
    t = re.sub(r'(?<!\\)%.*', '', t)
    m = re.search(r'\\begin\{document\}', t)
    if m: t = t[m.end():]
    t = re.split(r'\\begin\{thebibliography\}|\\bibliography\{|\\printbibliography', t)[0]
    caps = re.findall(r'\\caption(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}', t)
    t = re.sub(r'\\begin\{(equation|align|eqnarray|gather|multline|table|tabular|figure|algorithm|lstlisting|verbatim|tikzpicture)\*?\}.*?\\end\{\1\*?\}', ' ', t, flags=re.S)
    t = re.sub(r'\$\$.*?\$\$|\\\[.*?\\\]', ' EQN ', t, flags=re.S)
    t = re.sub(r'\$[^$]*\$', 'X', t)
    t = re.sub(r'~?\\(cite[a-z]*|ref|eqref|autoref|cref|Cref|label|footnote|url|href|includegraphics|input|vspace|hspace|todo)\*?(\[[^\]]*\])*\{[^{}]*\}', '', t)
    t = re.sub(r'\\(section|subsection|subsubsection|paragraph|title|author|affiliation|address|keywords?|date)\*?(\[[^\]]*\])?\{[^{}]*\}', '\n\n', t)
    t = re.sub(r'\\begin\{[^}]*\}(\[[^\]]*\])?|\\end\{[^}]*\}|\\item\b', '\n\n', t)
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?\{([^{}]*)\}', r'\2', t)
    t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)
    t = t.replace('~', ' ').replace('{', '').replace('}', '').replace('---', '—').replace('--', '–').replace('``', '"').replace("''", '"')
    return t, caps


def strip_md(t):
    t = re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S)
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'^\s*(#+ .*|\|.*\||[-*] \[.\].*|!\[.*\]\(.*\))\s*$', '\n', t, flags=re.M)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'[*_`>]', '', t)
    return t


def paragraphs(text):
    out = []
    for p in re.split(r'\n\s*\n', text):
        p = re.sub(r'-\n(?=[a-z])', '', p)
        p = re.sub(r'\s+', ' ', p).strip()
        if len(p.split()) < 12: continue
        if re.search(r'[가-힣]', p): continue                 # 한글 메모·개요는 검사하지 않음
        if sum(c.isalpha() or c == ' ' for c in p) / len(p) < 0.75: continue
        out.append(p)
    return out


ABBR = r'(?:Fig|Figs|Eq|Eqs|Ref|Refs|Tab|Sec|et al|i\.e|e\.g|vs|ca|approx|resp|No|Dr|Prof|cf|wt|at|vol)\.'
def sentences(par):
    s = re.sub(ABBR, lambda m: m.group(0).replace('.', '∯'), par)
    s = re.sub(r'(\d)\.(\d)', r'\1∯\2', s)
    parts = re.split(r'(?<=[.?!])\s+(?=[A-Z("])', s)
    return [x.replace('∯', '.').strip() for x in parts if len(x.split()) >= 3]


def words(s): return re.findall(r"[A-Za-z]+(?:[-'][A-Za-z]+)*", s)


def lemma(w):
    w = w.lower()
    for suf, rep in (('ies', 'y'), ('ied', 'y'), ('ing', ''), ('ing', 'e'), ('ed', ''), ('ed', 'e'), ('es', ''), ('es', 'e'), ('s', ''), ('d', '')):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            c = w[:-len(suf)] + rep
            yield c
            if len(c) > 3 and c[-1] == c[-2]: yield c[:-1]
    yield w


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    as_json = '--json' in sys.argv; all_long = '--all-long' in sys.argv
    if not args: print(__doc__); sys.exit(2)
    paras = []; caps = []
    for path in args:
        t = read(path)
        if path.endswith('.tex'): t, c = strip_tex(t); caps += c
        elif path.endswith('.md'): t = strip_md(t)
        else: t = re.split(r'\n\s*(References|REFERENCES)\s*\n', t)[0]
        paras += paragraphs(t)
    sents = [(s, pi) for pi, p in enumerate(paras) for s in sentences(p)]
    if not sents: print('본문 문장을 찾지 못했다.'); sys.exit(2)
    lens = [len(words(s)) for s, _ in sents]; n = len(sents); nw = sum(lens)
    q = lambda a, p: sorted(a)[min(len(a) - 1, int(p * len(a)))]
    body = ' '.join(paras); low = ' ' + body.lower() + ' '
    R = []; fails = []
    def item(name, value, target, ok, detail=None):
        R.append(dict(name=name, value=value, target=target, ok=ok, detail=detail or []))
        if not ok: fails.append(name)

    # 1. 문장 길이
    med = st.median(lens); mean = round(st.mean(lens), 1); p90 = q(lens, .9); gt30 = sum(x > 30 for x in lens) / n
    long_ = sorted([(l, s) for (s, _), l in zip(sents, lens) if l > 30], reverse=True)
    hard = [(l, s) for l, s in long_ if l > T['sent_hard_max']]
    item('문장 길이 중앙값', med, f"≤ {T['sent_median_max']} (랩 {P['sent_len']['median']})", med <= T['sent_median_max'])
    item('문장 길이 평균', mean, f"≤ {T['sent_mean_max']} (랩 {P['sent_len']['mean']})", mean <= T['sent_mean_max'])
    item('문장 길이 상위 10%', p90, f"≤ {T['sent_p90_max']} (랩 {P['sent_len']['p90']})", p90 <= T['sent_p90_max'])
    item('30단어 초과 문장 비율', f'{gt30:.1%}', f"≤ {T['share_gt30_max']:.0%}", gt30 <= T['share_gt30_max'],
         [f'[{l}단어] {s}' for l, s in (long_ if all_long else long_[:8])])
    item(f"{T['sent_hard_max']}단어 초과 문장", len(hard), '0', not hard, [f'[{l}단어] {s}' for l, s in hard[:15]])
    short = sum(x <= 12 for x in lens) / n
    item('12단어 이하 문장 비율', f'{short:.1%}', '10~30% (길이에 변화를 준다)', 0.08 <= short <= 0.35)

    # 2. 문장부호
    def ctx(pat):
        return ['…' + body[max(0, m.start() - 45):m.end() + 45] + '…' for m in re.finditer(pat, body)][:10]
    colon = len(re.findall(r':(?!\d)', body)); semi = body.count(';'); body_nc = re.sub(r'Writing\s[–-]\s', 'Writing ', body)  # CRediT 표기는 제외
    em = body_nc.count('—') + len(re.findall(r'\s–\s|\s-\s', body_nc))
    item('콜론', f'{colon}회 (1,000단어당 {colon / nw * 1000:.2f})', f"≤ {T['colon_per_1000w_max']} (랩 {P['punct_per_1000w'][':']})", colon / nw * 1000 <= T['colon_per_1000w_max'], ctx(r':(?!\d)'))
    item('세미콜론', f'{semi}회 (1,000단어당 {semi / nw * 1000:.2f})', f"≤ {T['semicolon_per_1000w_max']} (랩 {P['punct_per_1000w'][';']})", semi / nw * 1000 <= T['semicolon_per_1000w_max'], ctx(';'))
    item('대시(— 또는 문장 중간 –/-)', em, '0', em == 0, ctx(r'—|\s–\s|\s-\s'))
    q_ = body.count('?') + body.count('!')
    item('물음표·느낌표', q_, '0', q_ == 0, ctx(r'[?!]'))

    # 3. 금지어·제한어
    toks = [w.lower() for w in words(body)]
    cnt = collections.Counter(toks)
    def hits(lst):
        h = {}
        for b in lst:
            c = sum(v for w, v in cnt.items() if w == b or b in lemma(w)) if '-' not in b else low.count(b)
            if c: h[b] = c
        return h
    ban = hits(P['ai_ban'])
    item('금지어', sum(ban.values()), '0', not ban, [f'{k} ×{v}' for k, v in ban.items()])
    rare = {k: v for k, v in hits(P['ai_rare']).items() if v > 1}
    item('제한어(한 편에 1회 이하)', len(rare), '0', not rare, [f'{k} ×{v}' for k, v in rare.items()])
    per5k = nw / 5000
    cap = {'novel': 1, 'robust': 1, 'promising': 1, 'unprecedented': 1, 'crucial': 1, 'remarkable': 1, 'excellent': 1, 'versatile': 1,
           'significant': 2, 'significantly': 2, 'furthermore': 3, 'moreover': 2, 'additionally': 1, 'notably': 1, 'overall': 1,
           'successfully': 1, 'effectively': 1, 'efficiently': 1, 'facilitate': 1, 'utilize': 2, 'various': 6, 'great': 1}
    over = {k: cnt[k] for k, c in cap.items() if cnt[k] > max(1, round(c * max(1, per5k)))}
    item('허용 단어의 과용', len(over), '0 (5,000단어당 상한: ' + ', '.join(f'{k} {v}' for k, v in cap.items()) + ')', not over, [f'{k} ×{v}' for k, v in over.items()])

    # 4. AI 글 상투 패턴
    PAT = {
        '쉼표 뒤 -ing 꼬리 (…, highlighting/demonstrating/enabling …)': r', (?:thereby |thus )?(?:highlighting|demonstrating|showcasing|underscoring|enabling|revealing|indicating|suggesting|offering|providing|paving|making|leading|ensuring|reflecting|emphasizing|illustrating|opening)\b',
        'not only … but also': r'\bnot only\b', '"X가 아니라 Y" 식 대조 (rather than merely / not just)': r'\bnot just\b|\bnot merely\b|\brather than (?:merely|simply|just)\b|\bmore than just\b',
        'plays a … role': r'\bplays? an? (?:\w+ )?role\b', 'pave the way / shed light / open (up) new avenues': r'\bpav(?:e|es|ed|ing) the way\b|\bshed(?:s|ding)? light\b|\bnew avenues?\b|\bopen(?:s|ed|ing)? (?:up )?(?:new )?(?:possibilities|opportunities|doors?)\b',
        'It is worth noting / It is important to note / Notably,': r'\bit is worth (?:noting|mentioning)\b|\bit is important to note\b|\bit should be emphasized\b',
        'In recent years / attracted … attention / has emerged as': r'\bin recent years\b|\battract(?:ed|s|ing) (?:\w+ ){0,2}attention\b|\b(?:has|have) emerged as\b|\bgained (?:\w+ )?(?:attention|traction|popularity)\b',
        '의의 부풀리기 (significant advance / important step / great potential / holds promise)': r'\b(?:significant|major|important|substantial) (?:advance(?:ment)?|step|milestone|breakthrough)\b|\b(?:great|significant|immense|enormous) (?:potential|promise)\b|\bholds? (?:great )?promise\b|\bgame[- ]chang',
        '문서 자체 서술 (This paper is organized / In this section, we will)': r'\b(?:the rest|remainder) of (?:this|the) paper\b|\bis organized as follows\b|\bwe will (?:discuss|describe|present|show)\b',
        '겹친 헤지 (may potentially / could possibly / might perhaps)': r'\b(?:may|might|could) (?:potentially|possibly|perhaps)\b|\bpotentially (?:may|might|could)\b',
        '빈 강조어 (very / extremely / highly / truly / clearly / obviously)': r'\b(?:very|extremely|truly|really|quite|obviously|undoubtedly|needless to say)\b',
        '구어 표현 (a lot of / lots of / kind of / get / big / basically)': r'\ba lot of\b|\blots of\b|\bkind of\b|\bbasically\b|\bpretty much\b|\bmore and more\b',
        '따옴표 강조·둥근 따옴표': r'[“”‘’]',
    }
    for name, pat in PAT.items():
        m = re.findall(pat, low); lim = 2 if '빈 강조어' in name else (1 if 'not only' in name else 0)
        item(name, len(m), f'≤ {lim}', len(m) <= lim, ctx(re.compile(pat, re.I)) if len(m) > lim else [])
    tri = len(re.findall(r'\b\w+, \w+(?: \w+)?,? and \w+', low))
    item('3항 나열 (A, B, and C)', f'{tri}회 (1,000단어당 {tri / nw * 1000:.1f})', '≤ 4 / 1,000단어', tri / nw * 1000 <= 4)

    # 5. 랩 어휘
    content = [w for w in toks if w not in STOP and len(w) > 2 and '-' not in w]
    unk = collections.Counter(w for w in content if w not in VOCAB and not any(l in VOCAB for l in lemma(w)))
    share = 1 - sum(unk.values()) / max(1, len(content))
    item('랩 어휘 안의 단어 비율', f'{share:.1%}', '참고 (아래 목록에서 전공 용어가 아닌 일반 단어만 우선 단어로 바꾼다)', True,
         ['랩 150편에 없는 단어 (3편 미만 사용): ' + ', '.join(f'{w}×{c}' if c > 1 else w for w, c in unk.most_common(60))])
    pref = set(P['preferred']['VERB']); allv = set()
    for row in open(os.path.join(DATA, 'verbs_all.txt')).read().split(): allv.add(row)
    vhit = collections.Counter(); vmiss = collections.Counter()
    for w in toks:
        ls = list(lemma(w))
        if any(l in pref for l in ls): vhit[next(l for l in ls if l in pref)] += 1
        elif any(l in allv for l in ls): pass                      # 전공 동사
        elif w.endswith(('ed', 'ing', 'izes', 'ises', 'ifies', 'ates')) and w not in VOCAB and len(w) > 5: vmiss[w] += 1
    item('우선 동사 사용', f'{len(vhit)}종 {sum(vhit.values())}회', '참고', True,
         ['가장 많이 쓴 동사: ' + ', '.join(f'{w}×{c}' for w, c in vhit.most_common(20)),
          '랩에 없는 동사형 단어: ' + (', '.join(f'{w}×{c}' if c > 1 else w for w, c in vmiss.most_common(25)) or '없음')])

    # 6. 연결어·문두
    first = collections.Counter(words(s)[0] for s, _ in sents if words(s))
    CONN = ['However', 'Therefore', 'Furthermore', 'Moreover', 'Thus', 'Hence', 'Consequently', 'Additionally', 'Meanwhile', 'Finally',
            'Then', 'Recently', 'Here', 'Similarly', 'Subsequently', 'Nevertheless', 'Specifically', 'Notably', 'Interestingly', 'Importantly', 'Also', 'First', 'Second', 'Next']
    two = collections.Counter(' '.join(words(s)[:2]) for s, _ in sents)
    conn = sum(first[c] for c in CONN) + sum(two[c] for c in ('In addition', 'For example', 'In contrast', 'As a', 'On the', 'In particular', 'For instance', 'In other'))
    cs = conn / n
    item('연결어로 시작하는 문장 비율', f'{cs:.1%}', '8~22% (랩 약 17%)', 0.08 <= cs <= 0.22, ['문두 상위: ' + ', '.join(f'{w} {c / n:.1%}' for w, c in first.most_common(12))])
    cons = []
    for i in range(1, n):
        a, b = words(sents[i - 1][0])[:1], words(sents[i][0])[:1]
        if a and a == b and sents[i - 1][1] == sents[i][1] and a[0] not in ('The', 'A', 'In'): cons.append(f'{a[0]} … / {a[0]} … : {sents[i][0][:70]}')
    item('같은 말로 연달아 시작한 문장', len(cons), '0', not cons, cons[:8])
    can = len(re.findall(r'\bcan\b', low)) / nw * 1000; weak = len(re.findall(r'\b(?:may|might|could)\b', low)) / nw * 1000
    item('조동사 (1,000단어당)', f'can {can:.1f}, may·might·could {weak:.1f}', f"랩 can {P['modal']['can']}, may·might·could 약 1.0. 약한 추측 ≤ 3", weak <= 3)
    pas = sum(bool(re.search(r'\b(?:is|are|was|were|been|be|being)\s+(?:\w+ly\s+)?(?:\w+ed|' + '|'.join(PP_IRREG) + r')\b', s)) for s, _ in sents) / n
    we = sum(bool(re.search(r'\b(?:we|our)\b', s, re.I)) for s, _ in sents) / n
    item('수동태 문장 비율(근사)', f'{pas:.1%}', f"25~55% (랩 {P['passive_share']:.0%})", 0.25 <= pas <= 0.55)
    item('we/our 문장 비율', f'{we:.1%}', f"5~25% (랩 {P['we_share']:.0%})", 0.05 <= we <= 0.25)

    # 7. 문단
    ps = collections.Counter(pi for _, pi in sents); pl = list(ps.values())
    big = [f'[{c}문장] {paras[pi][:80]}…' for pi, c in ps.items() if c > 9]
    item('문단당 문장 수 중앙값', st.median(pl), f"4~7 (랩 {P['para']['sent_median']})", 3 <= st.median(pl) <= 8)
    item('10문장 이상 문단', len(big), '0', not big, big[:6])
    one = sum(c == 1 for c in pl)
    item('한 문장짜리 문단', one, '≤ 1', one <= 1)

    if caps:
        cl = [len(words(c)) for c in caps]
        item('그림·표 설명 수 / 평균 길이', f'{len(caps)}개 / {st.mean(cl):.0f}단어', '참고', True)

    if as_json:
        print(json.dumps(dict(words=nw, sentences=n, paragraphs=len(paras), fails=fails, items=R), ensure_ascii=False, indent=1)); sys.exit(1 if fails else 0)
    print(f'# 문체 검사: {", ".join(os.path.basename(a) for a in args)}')
    print(f'본문 {nw:,}단어, 문장 {n}개, 문단 {len(paras)}개. 실패 {len(fails)}개 / 검사 {len(R)}개\n')
    for r in R:
        print(f"{'통과' if r['ok'] else '실패'} | {r['name']}: {r['value']}  (목표 {r['target']})")
        if not r['ok'] or r['name'] in ('랩 어휘 안의 단어 비율', '우선 동사 사용', '연결어로 시작하는 문장 비율'):
            for d in r['detail']: print('      - ' + d)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()

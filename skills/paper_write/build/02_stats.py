"""본문 텍스트 → 단어·표현·문장구조 통계 (spaCy).
실행: <venv>/bin/python 02_stats.py   → _work/stats_<subset>.json
subset: all(235편) / kor(랩 주도 + 한국인 제1저자) / kor_research(kor 중 리뷰 논문 제외)
"""
import json, re, os, sys, collections, statistics as st
import spacy
from wordfreq import zipf_frequency
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_work')
meta = json.load(open(f'{D}/meta.json'))
nlp = spacy.load('en_core_web_sm', disable=['ner'])

BAD = re.compile(r'@|https?:|www\.|doi|©|\bet al\b.*\(\d{4}\)|Received|Published|Accepted|Correspond|E-mail|Department of|University|Institute|Creative Commons|license|Supporting Information|Wiley|Elsevier|Springer|Copyright|ORCID|Conflict of Interest|Data Availability', re.I)
def clean(txt):
    """본문 문단만 남긴다: 참고문헌·사사 이후 삭제, 캡션·머리말·수식 줄 제거."""
    txt = txt.replace('\x0c', '\n\n').replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff').replace('ﬃ', 'ffi')
    n = len(txt)
    cut = n
    for pat in (r'\n\s*(References|REFERENCES|Acknowledg(e)?ments?|ACKNOWLEDG(E)?MENTS?|Author contributions|Conflict of Interest|Notes and references)\s*\n',):
        for m in re.finditer(pat, txt):
            if m.start() > 0.35 * n: cut = min(cut, m.start())
    txt = txt[:cut]
    paras = []
    for p in re.split(r'\n\s*\n', txt):
        p = re.sub(r'-\n(?=[a-z])', '', p)          # 줄 끝 하이픈 잇기
        p = re.sub(r'\s*\n\s*', ' ', p).strip()
        if len(p.split()) < 35: continue             # 제목·캡션 조각·표
        if re.match(r'(Fig(ure)?\.?|Table|Scheme|FIG\.?|Keywords?)\s*\S{0,4}', p) and re.match(r'(Fig(ure)?\.?|Table|Scheme|FIG\.?)\s*\d', p): continue
        alpha = sum(c.isalpha() or c == ' ' for c in p) / len(p)
        if alpha < 0.80: continue
        if len(BAD.findall(p)) >= 2: continue
        p = re.sub(r'\[[\d,\s–\-]+\]', '', p)         # [1,2] 인용
        p = re.sub(r'(?<=[a-z\)])\d{1,3}(?:[,–\-]\d{1,3})*(?=[\s.,;:]|$)', '', p)  # 윗첨자 인용 번호
        p = re.sub(r'(?<=[.,])\d{1,3}(?:[,–\-]\d{1,3})*(?=\s+[A-Z])', '', p)       # 마침표 뒤 윗첨자
        p = re.sub(r'\s+', ' ', p)
        paras.append(p)
    return paras

TRANS = ['however', 'therefore', 'thus', 'moreover', 'furthermore', 'in addition', 'additionally', 'hence', 'consequently',
 'in contrast', 'on the other hand', 'meanwhile', 'notably', 'specifically', 'for example', 'for instance', 'indeed',
 'nevertheless', 'nonetheless', 'as a result', 'in particular', 'besides', 'also', 'recently', 'here', 'in this work',
 'in this study', 'in this paper', 'in this article', 'in this regard', 'to this end', 'in summary', 'in conclusion',
 'finally', 'first', 'second', 'then', 'next', 'similarly', 'likewise', 'accordingly', 'interestingly', 'importantly',
 'conversely', 'in other words', 'that is', 'namely', 'in fact', 'on the contrary', 'as shown in', 'as a proof of concept',
 'to the best of our knowledge', 'in general', 'generally', 'typically', 'unfortunately', 'fortunately', 'overall',
 'alternatively', 'subsequently', 'afterwards', 'so far', 'until now', 'to date', 'nowadays', 'these days',
 'in the meantime', 'at the same time', 'in order to', 'due to', 'owing to', 'because of', 'thanks to', 'such as',
 'as well as', 'respectively', 'so-called', 'i.e.', 'e.g.', 'etc', 'and so on', 'a lot of', 'a variety of', 'various',
 'a number of', 'plenty of', 'not only', 'on the basis of', 'based on', 'according to', 'with respect to',
 'in terms of', 'by using', 'by utilizing', 'can be', 'could be', 'it is', 'there is', 'there are', 'it should be noted',
 'it is worth noting', 'note that', 'which is', 'which are', 'compared to', 'compared with', 'in comparison']
AI_WORDS = ['delve', 'crucial', 'pivotal', 'intricate', 'leverage', 'underscore', 'showcase', 'landscape', 'realm', 'tapestry',
 'comprehensive', 'robust', 'seamless', 'seamlessly', 'harness', 'foster', 'paramount', 'meticulous', 'meticulously',
 'groundbreaking', 'cutting-edge', 'novel', 'notably', 'holistic', 'multifaceted', 'nuanced', 'transformative',
 'unprecedented', 'elucidate', 'facilitate', 'utilize', 'elevate', 'boast', 'unveil', 'unlock', 'pave', 'shed', 'vital',
 'key', 'essential', 'significant', 'significantly', 'remarkable', 'remarkably', 'promising', 'versatile', 'innovative',
 'state-of-the-art', 'garner', 'burgeoning', 'underpin', 'bolster', 'testament', 'interplay', 'endeavor', 'embark',
 'commendable', 'invaluable', 'noteworthy', 'synergy', 'streamline', 'empower', 'enable', 'ensure', 'enhance', 'highlight',
 'emphasize', 'offer', 'provide', 'additionally', 'furthermore', 'moreover', 'overall', 'crucially', 'importantly',
 'effectively', 'efficiently', 'successfully', 'thereby', 'whereas', 'albeit', 'outstanding', 'excellent', 'superior',
 'superb', 'tremendous', 'huge', 'great', 'various', 'diverse', 'numerous', 'plethora', 'myriad', 'realize', 'achieve',
 'demonstrate', 'exhibit', 'show', 'present', 'propose', 'report', 'obtain', 'fabricate', 'confirm', 'verify', 'validate',
 'investigate', 'study', 'explore', 'examine', 'reveal', 'indicate', 'suggest', 'imply', 'attribute', 'expect', 'believe',
 'note', 'observe', 'find', 'conduct', 'perform', 'carry', 'employ', 'adopt', 'use', 'apply', 'introduce', 'develop',
 'design', 'overcome', 'address', 'tackle', 'solve', 'suffer', 'hinder', 'limit', 'remain', 'require', 'allow']

def analyze(keys, name):
    lem = {p: collections.Counter() for p in ('VERB', 'ADJ', 'ADV', 'NOUN')}
    df = {p: collections.Counter() for p in lem}
    words = collections.Counter(); wdf = collections.Counter()
    ng = {k: collections.Counter() for k in (2, 3, 4, 5)}; ngdf = {k: collections.Counter() for k in ng}
    first1 = collections.Counter(); first2 = collections.Counter(); first3 = collections.Counter()
    firstpos = collections.Counter()
    trans = collections.Counter(); trans_init = collections.Counter(); transdf = collections.Counter()
    we_verbs = collections.Counter(); modal = collections.Counter(); subj = collections.Counter()
    slen = []; plen = []; psent = []
    punct = collections.Counter(); ntok = 0; nsent = 0; npassive = 0; nwe = 0; nthere = 0; nit = 0
    tense = collections.Counter(); nclause = []; ncomma = []
    para_first = collections.Counter()
    for key in keys:
        paras = clean(open(f'{D}/txt/{key}.txt').read())
        seen = {p: set() for p in lem}; seenw = set(); seenng = {k: set() for k in ng}; seent = set()
        for doc in nlp.pipe(paras, batch_size=32):
            sents = [s for s in doc.sents]
            good = 0
            for si, s in enumerate(sents):
                toks = [t for t in s if not t.is_space]
                wt = [t for t in toks if not t.is_punct]
                if len(wt) < 5 or len(wt) > 120: continue
                txt = s.text.strip()
                if not txt[0].isupper() or txt[-1] not in '.?)': continue
                if sum(t.is_alpha for t in wt) / len(wt) < 0.75: continue
                good += 1; nsent += 1; slen.append(len(wt)); ntok += len(wt)
                low = [t.lower_ for t in wt]
                first1[wt[0].text] += 1; first2[' '.join(t.text for t in wt[:2])] += 1; first3[' '.join(t.text for t in wt[:3])] += 1
                firstpos[wt[0].pos_] += 1
                if si == 0: para_first[' '.join(t.text for t in wt[:2])] += 1
                ncomma.append(sum(t.text == ',' for t in toks))
                nclause.append(sum(t.dep_ in ('advcl', 'relcl', 'ccomp', 'acl', 'conj') and t.pos_ in ('VERB', 'AUX') for t in toks))
                if any(t.dep_ in ('nsubjpass', 'auxpass') for t in toks): npassive += 1
                if any(t.lower_ in ('we', 'our') for t in toks): nwe += 1
                for t in toks:
                    if t.text in (':', ';', '(', '—', '–', '!', '?', '"', '“'): punct[t.text] += 1
                    if t.dep_ == 'nsubj' and t.head.dep_ == 'ROOT':
                        subj[t.lower_ if t.pos_ == 'PRON' or t.lower_ in ('this', 'these', 'it', 'there') else t.pos_] += 1
                        if t.lower_ == 'we' and t.head.pos_ == 'VERB': we_verbs[t.head.lemma_.lower()] += 1
                    if t.dep_ == 'ROOT' and t.pos_ in ('VERB', 'AUX'):
                        tense[t.tag_] += 1
                    if t.tag_ == 'MD': modal[t.lower_] += 1
                    if t.pos_ in lem and t.is_alpha and len(t) > 2:
                        l = t.lemma_.lower(); lem[t.pos_][l] += 1
                        if l not in seen[t.pos_]: seen[t.pos_].add(l); df[t.pos_][l] += 1
                for w in low:
                    if w.isalpha():
                        words[w] += 1
                        if w not in seenw: seenw.add(w); wdf[w] += 1
                seq = [t.lower_ for t in toks]
                for k in ng:
                    for i in range(len(seq) - k + 1):
                        g = seq[i:i + k]
                        if any(not re.match(r"^[a-z][a-z'\-\.]*$", x) for x in g): continue
                        g = ' '.join(g); ng[k][g] += 1
                        if g not in seenng[k]: seenng[k].add(g); ngdf[k][g] += 1
                lt = ' ' + ' '.join(seq) + ' '
                for tr in TRANS:
                    c = lt.count(' ' + tr + ' ')
                    if c:
                        trans[tr] += c
                        if tr not in seent: seent.add(tr); transdf[tr] += 1
                        if lt.startswith(' ' + tr + ' '): trans_init[tr] += 1
            if good: psent.append(good); plen.append(sum(1 for t in doc if not t.is_punct and not t.is_space))
    N = len(keys)
    def q(a, p): a = sorted(a); return a[min(len(a) - 1, int(p * len(a)))]
    def top(c, d, n, mindf=0):
        return [(w, c[w], d[w]) for w, _ in c.most_common(n * 3) if d[w] >= mindf][:n]
    out = dict(name=name, papers=N, sentences=nsent, words=ntok,
        sent_len=dict(mean=round(st.mean(slen), 1), median=st.median(slen), p10=q(slen, .1), p25=q(slen, .25), p75=q(slen, .75), p90=q(slen, .9), p95=q(slen, .95),
                      share_le15=round(sum(x <= 15 for x in slen) / nsent, 3), share_16_25=round(sum(16 <= x <= 25 for x in slen) / nsent, 3),
                      share_26_35=round(sum(26 <= x <= 35 for x in slen) / nsent, 3), share_gt35=round(sum(x > 35 for x in slen) / nsent, 3), share_gt45=round(sum(x > 45 for x in slen) / nsent, 3)),
        para=dict(sent_mean=round(st.mean(psent), 1), sent_median=st.median(psent), words_mean=round(st.mean(plen)), words_median=st.median(plen)),
        commas_per_sent=round(st.mean(ncomma), 2), subclauses_per_sent=round(st.mean(nclause), 2),
        passive_share=round(npassive / nsent, 3), we_share=round(nwe / nsent, 3),
        punct_per_1000w={k: round(v / ntok * 1000, 2) for k, v in punct.items()},
        first_pos={k: round(v / nsent, 3) for k, v in firstpos.most_common(12)},
        first1=[(w, c, round(c / nsent * 100, 2)) for w, c in first1.most_common(80)],
        first2=[(w, c, round(c / nsent * 100, 2)) for w, c in first2.most_common(120)],
        first3=[(w, c) for w, c in first3.most_common(120)],
        para_first=[(w, c) for w, c in para_first.most_common(60)],
        subj={k: round(v / sum(subj.values()), 3) for k, v in subj.most_common(12)},
        root_tense={k: round(v / sum(tense.values()), 3) for k, v in tense.most_common(8)},
        modal={k: round(v / ntok * 1000, 2) for k, v in modal.most_common(10)},
        we_verbs=we_verbs.most_common(80),
        trans=[(t, trans[t], round(trans[t] / ntok * 10000, 2), trans_init[t], transdf[t]) for t, _ in trans.most_common()],
        ai_words=[(w, sum(lem[p][w] for p in lem), round(sum(lem[p][w] for p in lem) / ntok * 1e6, 1), max(df[p][w] for p in lem)) for w in AI_WORDS],
        lemma={p: [(w, c, round(c / ntok * 1e4, 2), df[p][w], round(zipf_frequency(w, 'en'), 2)) for w, c in lem[p].most_common(700)] for p in lem},
        ngram={str(k): [(g, c, ngdf[k][g]) for g, c in sorted(ng[k].items(), key=lambda x: -ngdf[k][x[0]])[:400]] for k in ng},
    )
    json.dump(out, open(f'{D}/stats_{name}.json', 'w'), ensure_ascii=False, indent=0)
    print(name, N, 'papers', nsent, 'sents', ntok, 'words', out['sent_len'])

if __name__ == '__main__':
    allk = sorted(meta)
    kor = [k for k in allk if meta[k]['kor_first'] and meta[k]['lab_led']]
    korr = [k for k in kor if not meta[k]['review']]
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    analyze({'all': allk, 'kor': kor, 'kor_research': korr}[which], which)

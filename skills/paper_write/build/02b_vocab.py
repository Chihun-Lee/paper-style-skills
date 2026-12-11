"""기준 150편에서 쓰인 단어(표면형)와 사용 논문 수 → _work/vocab_kor.json (style_check.py의 '랩 논문에 없는 단어' 판정용)"""
import json, re, os, collections, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); D = f'{H}/_work'
spec = importlib.util.spec_from_file_location('s', f'{H}/02_stats.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
meta = s.meta; cnt = collections.Counter(); df = collections.Counter()
for k in meta:
    if not (meta[k]['kor_first'] and meta[k]['lab_led']): continue
    ws = re.findall(r"[a-z]+(?:-[a-z]+)*", ' '.join(s.clean(open(f'{D}/txt/{k}.txt').read())).lower())
    cnt.update(ws); df.update(set(ws))
v = {w: [c, df[w]] for w, c in cnt.items() if df[w] >= 3 and len(w) > 2}
json.dump(v, open(f'{D}/vocab_kor.json', 'w'))
print(len(v), 'words with df>=3; total tokens', sum(cnt.values()))

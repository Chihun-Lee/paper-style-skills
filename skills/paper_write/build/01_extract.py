"""연구실 논문 PDF → 본문 텍스트 추출.
입력: $LAB_ARCHIVE/publications.csv (열: id, num, year, first_author, lab_role, journal, pdf_file)
      와 그 CSV의 pdf_file이 가리키는 PDF. $LAB_EXTRA_PDF 폴더의 "N. 제목.pdf"는 보조 입력이다.
출력: _work/txt/<id>.txt, _work/meta.json
"""
import csv, re, os, subprocess, json, sys
ARCH = os.environ.get('LAB_ARCHIVE', './archive')
EXTRA = os.environ.get('LAB_EXTRA_PDF', '')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_work')
YEAR_MAX = '2023'
KOR = set('''Kim Lee Park Choi Jung Jeong Kang Cho Yoon Yun Jang Lim Han Oh Seo Shin Kwon Hwang Ahn Song Yoo Hong Jeon
Ko Moon Yang So Nam Noh Rho Mun Son Baek Heo Byun Chung Go Kwak Ha Bae Min Sung Ji Chae Woo Roh Ryu Um Seong Jo Cha
Tak Pyo Im Koh Suh Huh Hur Jin Eom Bang Kong Do Ok Yeo Chun Cheon Gu Koo Na Ra Sim Shim Won Joo Ju Paik'''.split())
rows = list(csv.DictReader(open(f'{ARCH}/publications.csv', encoding='utf-8-sig')))
src = {}
for f in (os.listdir(EXTRA) if EXTRA else []):
    m = re.match(r'(\d+)\.', f)
    if m and f.endswith('.pdf') and 'Correction' not in f and 'Corrigendum' not in f:
        src[m.group(1)] = f'{EXTRA}/{f}'
meta = {}
for r in rows:
    if r['year'] > YEAR_MAX: continue
    n = r['num']
    p = f"{ARCH}/{r['pdf_file']}" if r['pdf_file'] else None  # pdf_file은 'pdf/...' 형태
    if not (p and os.path.exists(p)): p = src.get(n)
    if not p: continue
    key = r['id']
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', p, '-'], capture_output=True, text=True).stdout
    if len(txt) < 5000: continue
    sur = r['first_author'].strip().split()[-1] if r['first_author'].strip() else ''
    meta[key] = dict(num=n, year=r['year'], first=r['first_author'], role=r['lab_role'], journal=r['journal'],
                     kor_first=sur in KOR, lab_led=r['lab_role'] in ('corresponding-lead', 'co-corresponding'),
                     review='review' in r['tags_str'].lower(), title=r['title'], chars=len(txt))
    open(f'{OUT}/txt/{key}.txt', 'w').write(txt)
json.dump(meta, open(f'{OUT}/meta.json', 'w'), ensure_ascii=False, indent=1)
print(len(meta), 'papers;', sum(m['kor_first'] and m['lab_led'] for m in meta.values()), 'lab-led & Korean first author')
print(sorted({m['first'] for m in meta.values() if not m['kor_first']}))

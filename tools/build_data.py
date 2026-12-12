import json, glob, sys, os
src, out = sys.argv[1], sys.argv[2]
tabs = []
for f in sorted(glob.glob(os.path.join(src, '*.txt'))):
    tab = None; sec = None; q = None
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n').strip()
        if not line: continue
        if line.startswith('@@'):
            tid, title = [x.strip() for x in line[2:].split('|')]
            tab = {'id': tid, 'title': title, 'note': '', 'sections': []}; tabs.append(tab)
        elif line.startswith('N:'): tab['note'] = line[2:].strip()
        elif line.startswith('S:'): sec['note'] = line[2:].strip()
        elif line.startswith('# '):
            sec = {'title': line[2:].strip(), 'items': []}; tab['sections'].append(sec)
        elif line.startswith('Q:'):
            q = {'id': f"{tab['id']}-{len(tab['sections'])}-{len(sec['items'])+1}", 'q': line[2:].strip(), 'tip': '', 'a': '', 'f': [], 'fa': []}; sec['items'].append(q)
        elif line.startswith('T:'): q['tip'] = line[2:].strip()
        elif line.startswith('A:'): q['a'] = line[2:].strip()
        elif line.startswith('FA:'): q['fa'][-1] = line[3:].strip()
        elif line.startswith('F:'): q['f'].append(line[2:].strip()); q['fa'].append('')
        else: raise SystemExit(f'bad line in {f}: {line}')
json.dump({'version': 1, 'tabs': tabs}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for t in tabs:
    n = sum(len(s['items']) for s in t['sections']); fu = sum(len(i['f']) for s in t['sections'] for i in s['items'])
    print(f"{t['title']}: 질문 {n}, 꼬리 {fu}")

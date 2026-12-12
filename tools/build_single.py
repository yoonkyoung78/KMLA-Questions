# web/index.html + content/*.txt → 데이터가 들어 있는 HTML 파일 하나
import json, subprocess, sys, os, tempfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
tmp = tempfile.mktemp(suffix='.json')
subprocess.run([sys.executable, os.path.join(root, 'tools/build_data.py'), os.path.join(root, 'content'), tmp], check=True, stdout=subprocess.DEVNULL)
data = open(tmp, encoding='utf-8').read().replace('</', '<\\/')
html = open(os.path.join(root, 'web/index.html'), encoding='utf-8').read()
tag = '<script>\n(function(){'
assert html.count(tag) == 1
html = html.replace(tag, '<script>window.EMBEDDED_DATA=' + data + ';</script>\n' + tag)
open(out, 'w', encoding='utf-8').write(html)
print(out, len(html.encode()) // 1024, 'KB')

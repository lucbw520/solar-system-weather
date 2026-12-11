# APK专用：把 assets/tex 纹理内嵌回 index.html（WebView本地文件纹理进WebGL会被拦，内嵌最稳）
import base64, os, re
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
texdir = os.path.join(root, 'assets', 'tex')
data = {}
for f in sorted(os.listdir(texdir)):
    name = f.rsplit('.', 1)[0]
    mime = 'image/png' if f.endswith('.png') else 'image/jpeg'
    raw = open(os.path.join(texdir, f), 'rb').read()
    if f.endswith('.jpg'):
        from PIL import Image; import io
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        buf = io.BytesIO(); im.save(buf, 'JPEG', quality=70, optimize=True)
        raw = buf.getvalue()
    b64 = base64.b64encode(raw).decode()
    data[name] = f'data:{mime};base64,{b64}'
import json
inject = '<script>window.TEXDATA=' + json.dumps(data) + ';</script>'
html = html.replace('</head>', inject + '</head>', 1)
# texURL 优先返回内嵌数据
html = re.sub(r'texURL\(name\) \{[^}]*\}',
  'texURL(name) { var f=(TEXFILE[name]||(name+".jpg")).replace(/\\.(jpg|png)$/,""); return (window.TEXDATA&&window.TEXDATA[f])||("assets/tex/"+(TEXFILE[name]||(name+".jpg"))); }',
  html, count=1)
out = os.path.join(root, 'android', 'assets', 'index.html')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(html)
print('apk index MB:', round(len(html)/1048576, 1))

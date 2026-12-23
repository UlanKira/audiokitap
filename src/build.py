import re,gzip,base64
T='/tmp/tjs/node_modules/'
rd=lambda p:open(p,'rb').read()
js=lambda p:rd(p).decode().replace('</script','<\\/script')
z=lambda b:base64.b64encode(gzip.compress(b,9,mtime=0)).decode()
# ошибка в tesseract.js 7.0.0: вместо кода языка берётся содержимое модели
work,n=re.subn(rb'(\?(\w):\2)\.data(\}\)+\.join\("\+"\))',rb'\1.code\3',rd(T+'tesseract.js/dist/worker.min.js')); assert n==1,n
s=open('src.html',encoding='utf8').read()
for k,v in {'LAME':js('/tmp/lame/package/dist/lamejs.iife.js'),'TESS':js(T+'tesseract.js/dist/tesseract.min.js').split('//# sourceMap')[0],
 'CORE':z(rd(T+'tesseract.js-core/tesseract-core-simd-lstm.wasm.js')),'WORK':z(work),
 'UIG':z(rd('/usr/share/tesseract-ocr/5/tessdata/uig.traineddata')),'KAZ':z(rd('/usr/share/tesseract-ocr/5/tessdata/kaz.traineddata')),'DICT':z(rd('dict.txt'))}.items():
    assert s.count('/*'+k+'*/')==1,k; s=s.replace('/*'+k+'*/',v)
open('audiokitap.html','w',encoding='utf8').write(s)

# папка для размещения по ссылке: тот же сайт + значок и работа без интернета
import os,shutil,hashlib
W='web/';os.makedirs(W,exist_ok=True)
csp="default-src 'none';script-src 'unsafe-inline' 'wasm-unsafe-eval' blob:;worker-src 'self' blob:;style-src 'unsafe-inline';img-src 'self' blob: data:;media-src blob: data:;connect-src 'self' https://generativelanguage.googleapis.com blob: data:;manifest-src 'self';base-uri 'none';form-action 'none'"
head='<meta http-equiv="Content-Security-Policy" content="'+csp+'">\n<meta name="robots" content="noindex">\n<meta name="theme-color" content="#9c1539">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Аудиокітап">\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="icon" href="icon-192.png">'
page=s.replace('<!--PWA-->',head);assert page!=s
open(W+'index.html','w',encoding='utf8').write(page)
for f in ('manifest.webmanifest','sw.js','icon-180.png','icon-192.png','icon-512.png'): shutil.copy('pwa/'+f,W+f)
open(W+'.nojekyll','w').close()

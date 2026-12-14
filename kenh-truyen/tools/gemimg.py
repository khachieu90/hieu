"""Tao 1 anh bang Gemini API.
Cach dung: python3 gemimg.py <model> <file_ra.png> "<mo ta>" [anh_mau1.png anh_mau2.png ...]
Model mac dinh de xuat: gemini-3.1-flash-image (khung 9:16)."""
import json,sys,base64,urllib.request,time,os
# Key Gemini do proxy cua moi truong cloud tu gan (Network secrets, header x-goog-api-key).
# Khong bao gio ghi key that vao file nay.
key=os.environ.get('GEMINI_API_KEY','proxy-injected')
model,out,prompt=sys.argv[1],sys.argv[2],sys.argv[3]
refs=sys.argv[4:]
parts=[{'text':prompt}]+[{'inline_data':{'mime_type':'image/png' if r.endswith('png') else 'image/jpeg','data':base64.b64encode(open(r,'rb').read()).decode()}} for r in refs]
body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':'9:16'}}}
req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':key})
t=time.time()
try: d=json.load(urllib.request.urlopen(req,timeout=180))
except urllib.error.HTTPError as e: print('HTTP',e.code,e.read().decode()[:600]); sys.exit(1)
for c in d.get('candidates',[]):
    for p in c.get('content',{}).get('parts',[]):
        if 'inlineData' in p: open(out,'wb').write(base64.b64decode(p['inlineData']['data'])); print('saved',out,f'{time.time()-t:.0f}s',d.get('usageMetadata'))
        elif 'text' in p: print('text:',p['text'][:200])
if not os.path.exists(out): print(json.dumps(d)[:800])

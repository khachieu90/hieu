# Tai bo anh photomode cua 1 bai TikTok va ghep luoi 3x2 de doc
import re,json,sys,urllib.request,os,subprocess
h,vid=sys.argv[1],sys.argv[2]; d=f'du_lieu_hoc/anh_luot/{h}_{vid}'; os.makedirs(d,exist_ok=True)
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
s=urllib.request.urlopen(urllib.request.Request(f'https://www.tiktok.com/@{h}/video/{vid}',headers={'User-Agent':UA}),timeout=60).read().decode()
j=json.loads(re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>',s).group(1))
it=j['__DEFAULT_SCOPE__']['webapp.video-detail']['itemInfo']['itemStruct']; ip=it.get('imagePost')
if not ip: print('khong phai photomode'); sys.exit()
for k,im in enumerate(ip['images']):
    fp=f'{d}/{k:02d}.jpg'
    if not os.path.exists(fp):
        for u in im['imageURL']['urlList']:
            try: open(fp,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read()); break
            except Exception as e: pass
n=len(ip['images'])
for g in range(0,n,6):
    ins=[f'{d}/{k:02d}.jpg' for k in range(g,min(g+6,n))]
    args=sum([['-i',x] for x in ins],[])
    k=len(ins); flt=''.join(f'[{i}:v]scale=520:-2,pad=520:924:0:0:white[v{i}];' for i in range(k))+''.join(f'[v{i}]' for i in range(k))+f'xstack=inputs={k}:layout='+'|'.join(f'{(i%3)*520}_{(i//3)*924}' for i in range(k))+':fill=white' if k>1 else f'[0:v]scale=520:-2'
    subprocess.run(['ffmpeg','-v','error','-y']+args+['-filter_complex',flt,'-frames:v','1',f'{d}/grid{g//6}.jpg'])
json.dump({'desc':it.get('desc'),'title':ip.get('title'),'n':n,'music':it.get('music',{}).get('title'),'stats':it.get('stats')},open(f'{d}/meta.json','w'),ensure_ascii=False)
print(n,ip.get('title'),it.get('stats'))

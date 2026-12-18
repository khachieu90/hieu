# Tao trang "Phieu ve Muse" co nut Chep cho tung prompt.
# Dung: python3 phieu_ve_html.py ra.html [--anh thu/muc/anh] "Tieu de muc 1=duong/dan/phieu_1.md" ...
# --anh: thu muc chua anh dinh kem co san (vd tranh goc). Anh co trong thu muc se hien trong the, dang tai len cung trang
# tai duong dan anh/<ten> (Artifact files: {"anh/<ten>": "<thu muc>/<ten>"}). In ra danh sach anh can tai.
import sys, re, json, os

def doc_phieu(p):
    s = open(p, encoding='utf-8').read()
    khoi = re.split(r'^### ', s, flags=re.M)[1:]
    ra = []
    for k in khoi:
        dong = k.split('\n')
        dau = dong[0].strip()
        m = re.match(r'(\S+)\s*(?:\((.*)\))?', dau)
        ten, mo_ta = m.group(1), (m.group(2) or '').strip()
        than = '\n'.join(dong[1:])
        dk = re.search(r'^Đính kèm:\s*(.*)$', than, re.M)
        pr = re.search(r'^Prompt:\s*\n(.*?)(?=^Ghi chú tiếng Việt:|^---|\Z)', than, re.M | re.S)
        gc = re.search(r'^Ghi chú tiếng Việt:\s*(.*)$', than, re.M)
        if not pr:
            continue
        ra.append({'ten': ten, 'mo_ta': mo_ta, 'dinh_kem': dk.group(1).strip() if dk else '',
                   'prompt': ' '.join(pr.group(1).split()), 'ghi_chu': gc.group(1).strip() if gc else ''})
    return ra

out = sys.argv[1]
args = sys.argv[2:]
thu_muc_anh = None
if args and args[0] == '--anh':
    thu_muc_anh, args = args[1], args[2:]
muc = []
can_tai = set()
for a in args:
    td, p = a.split('=', 1)
    tr = doc_phieu(p)
    ten_trong_tab = {t['ten'] for t in tr}
    for t in tr:
        f = (t['dinh_kem'].split() or [''])[0]
        if thu_muc_anh and f and os.path.isfile(os.path.join(thu_muc_anh, f)):
            t['anh'] = 'anh/' + f
            can_tai.add(f)
        elif f in ten_trong_tab:
            t['xem'] = f
    muc.append({'td': td, 'id': re.sub(r'[^a-z0-9]+', '-', p.lower()).strip('-')[-40:], 'tranh': tr})
data = json.dumps(muc, ensure_ascii=False).replace('</', '<\\/')

html = '''<title>Phiếu vẽ Muse</title>
<meta name="claude:search" content="Trang phiếu vẽ cho web Muse: mỗi tranh một thẻ có tên file, ảnh cần đính kèm, đoạn prompt tiếng Anh và nút Chép để dán thẳng vào Muse. Đánh dấu tranh đã vẽ, thanh tiến độ theo từng phiếu. Giống một danh sách việc kiểu thẻ trên điện thoại.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:#f6f3ee;--card:#ffffff;--ink:#1d1b19;--mute:#6b655e;--line:#e3ddd4;--acc:#c83e3a;--ok:#2f6b4f;--pr:#f3efe8}
:root[data-theme=dark]{--bg:#17191c;--card:#22252a;--ink:#ece8e2;--mute:#a39d95;--line:#34383e;--ok:#7cc49d;--pr:#1b1d21}
@supports (color:light-dark(#000,#fff)){:root{--bg:light-dark(#f6f3ee,#17191c);--card:light-dark(#ffffff,#22252a);--ink:light-dark(#1d1b19,#ece8e2);--mute:light-dark(#6b655e,#a39d95);--line:light-dark(#e3ddd4,#34383e);--ok:light-dark(#2f6b4f,#7cc49d);--pr:light-dark(#f3efe8,#1b1d21)}}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;margin:0;overflow-x:clip}
.band{padding-block:20px 40px;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px));max-width:860px;margin:0 auto}
header{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:12px max(5vw,16px) 10px}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:6}
h1{font:700 26px/1.1 "Inter Tight",Inter,sans-serif;margin:0 0 8px}
.tabs{display:flex;gap:8px;overflow-x:auto;padding-bottom:2px}
.tabs button{flex:none;font:600 15px Inter,sans-serif;padding:9px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);min-height:40px}
.tabs button[aria-selected=true]{background:var(--acc);border-color:var(--acc);color:#fff}
.prog{display:flex;align-items:center;gap:10px;margin-top:10px;font-size:14px;color:var(--mute)}
.bar{flex:1;height:8px;border-radius:9px;background:var(--line);overflow:hidden}.bar i{display:block;height:100%;background:var(--ok);width:0}
.how{font-size:15px;color:var(--mute);margin:16px 0 4px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin-top:14px}
.card.done{opacity:.55}
.top{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.ten{font:700 19px/1.2 "Inter Tight",Inter,sans-serif;overflow-wrap:anywhere}
.mt{font-size:13px;color:var(--mute);margin-top:2px}
.gc{margin:10px 0 6px}
.dk{font-size:14px;margin:6px 0}.dk b{color:var(--acc)}
.dkanh{display:flex;gap:12px;align-items:center;margin:8px 0 10px}.dkanh img{width:96px;height:120px;object-fit:cover;object-position:center 75%;border-radius:8px;border:1px solid var(--line)}
.dkanh a{font:600 15px Inter,sans-serif;color:var(--acc);text-decoration:none;border:1px solid var(--acc);border-radius:10px;padding:10px 14px;min-height:44px;display:inline-flex;align-items:center}
.pr{background:var(--pr);border-radius:10px;padding:12px;font-size:14px;line-height:1.5;max-height:7.6em;overflow:hidden;position:relative;cursor:pointer}
.pr.open{max-height:none}
.pr:not(.open)::after{content:"";position:absolute;inset:auto 0 0;height:2.4em;background:linear-gradient(transparent,var(--pr))}
.act{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.act button{font:600 16px Inter,sans-serif;min-height:46px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:0 14px}
.act .copy{flex:1;background:var(--acc);border-color:var(--acc);color:#fff;min-width:150px}
.act .copy.ok{background:var(--ok);border-color:var(--ok)}
.act .ve[aria-pressed=true]{background:var(--ok);border-color:var(--ok);color:#fff}
button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
</style>
<header><h1>Phiếu vẽ Muse</h1><div class="tabs" id="tabs" role="tablist"></div><div class="prog"><span id="dem"></span><div class="bar"><i id="bar"></i></div></div></header>
<main class="band"><p class="how">Bấm <b>Chép prompt</b> → dán vào Muse, đính kèm <b>đúng 1 ảnh</b> hiện trong thẻ (bấm <b>Lưu ảnh</b> nếu máy chưa có), chọn khung dọc 4:5. Tải ảnh về, bấm <b>Chép tên</b> để đặt tên file. Vẽ xong bấm <b>Đã vẽ</b>.</p><div id="ds"></div></main>
<script>{
const M=__DATA__;
let cur=0,da={};
try{da=JSON.parse(localStorage.getItem('pv_da')||'{}');cur=+localStorage.getItem('pv_tab')||0}catch(e){}
if(!M[cur])cur=0;
const luu=()=>{try{localStorage.setItem('pv_da',JSON.stringify(da));localStorage.setItem('pv_tab',cur)}catch(e){}};
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
async function chep(txt,b,nhan){let ok=false;try{await navigator.clipboard.writeText(txt);ok=true}catch(e){const t=document.createElement('textarea');t.value=txt;document.body.append(t);t.select();try{ok=document.execCommand('copy')}catch(_){}t.remove()}
b.textContent=ok?'Đã chép ✓':'Không chép được, giữ tay vào chữ để chép';b.classList.toggle('ok',ok);setTimeout(()=>{b.textContent=nhan;b.classList.remove('ok')},1600)}
function tienDo(){const m=M[cur],n=m.tranh.length,k=m.tranh.filter(t=>da[m.id+'/'+t.ten]).length;document.getElementById('dem').textContent=k+'/'+n+' tranh đã vẽ';document.getElementById('bar').style.width=(n?k/n*100:0)+'%'}
function ve(){const tb=document.getElementById('tabs');tb.innerHTML='';M.forEach((m,i)=>{const b=el('button',null,m.td);b.setAttribute('role','tab');b.setAttribute('aria-selected',i===cur);b.onclick=()=>{cur=i;luu();ve();scrollTo(0,0)};tb.append(b)});
const ds=document.getElementById('ds');ds.innerHTML='';const m=M[cur];
m.tranh.forEach(t=>{const k=m.id+'/'+t.ten,c=el('section','card'+(da[k]?' done':''));c.id='c-'+t.ten.replace(/\\W/g,'_');
const top=el('div','top'),l=el('div');l.append(el('div','ten',t.ten),el('div','mt',t.mo_ta));top.append(l);c.append(top);
if(t.ghi_chu)c.append(el('p','gc',t.ghi_chu));
const dk=el('p','dk');dk.append(el('b',null,'Đính kèm: '),document.createTextNode(t.dinh_kem||'không'));c.append(dk);
if(t.anh){const w=el('div','dkanh'),im=el('img');im.src=t.anh;im.alt=t.dinh_kem;im.loading='lazy';const ln=el('a',null,'Lưu ảnh');ln.href=t.anh;ln.download=t.anh.split('/').pop();ln.target='_blank';w.append(im,ln);c.append(w)}
else if(t.xem){const w=el('div','dkanh'),ln=el('a',null,'Xem thẻ '+t.xem);ln.href='#';ln.onclick=e=>{e.preventDefault();const x=document.getElementById('c-'+t.xem.replace(/\\W/g,'_'));if(x)x.scrollIntoView({behavior:'smooth'})};w.append(el('span','mt','Ảnh anh vẽ ở thẻ '+t.xem+'. Vẽ xong mới vẽ thẻ này.'),ln);c.append(w)}
const pr=el('div','pr',t.prompt);pr.title='Bấm để xem hết';pr.onclick=()=>pr.classList.toggle('open');c.append(pr);
const a=el('div','act'),b1=el('button','copy','Chép prompt'),b2=el('button',null,'Chép tên'),b3=el('button','ve',da[k]?'Đã vẽ ✓':'Đã vẽ');
b1.onclick=()=>chep(t.prompt,b1,'Chép prompt');b2.onclick=()=>chep(t.ten,b2,'Chép tên');
b3.setAttribute('aria-pressed',!!da[k]);b3.onclick=()=>{da[k]=!da[k];luu();ve()};
a.append(b1,b2,b3);c.append(a);ds.append(c)});tienDo()}
ve();
}</script>
'''
open(out, 'w', encoding='utf-8').write(html.replace('__DATA__', data))
print(out, sum(len(m['tranh']) for m in muc), 'tranh')
for f in sorted(can_tai): print('tai len:', 'anh/' + f)

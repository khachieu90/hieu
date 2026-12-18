import json,glob,re,statistics,collections,sys
CD = [
 ('gia_dinh_chong','義母|義父|姑|トメ|義実家|義姉|義妹|小姑|嫁いびり|嫁姑|同居'),
 ('vo_chong','夫|旦那|モラハラ|離婚|浮気|不倫|妻|嫁|結婚生活|元夫|元妻|托卵|サレ'),
 ('mama_tomo','ママ友|ボスママ|保育園|幼稚園|ママ会|公園デビュー'),
 ('cong_so','職場|上司|部下|同僚|会社|お局|新人|パワハラ|社長|取引先|退職|リストラ'),
 ('hang_xom','近所|隣人|隣の|マンション|ご近所|町内会|騒音'),
 ('truong_hoc','学校|先生|担任|PTA|いじめ|イジメ|クラス|学童|生徒|同級生|部活'),
 ('tien_bac','遺産|相続|借金|お金|金銭|給料|貯金|浪費|ギャンブル|財産|お年玉|ご祝儀'),
 ('cham_cha_me','介護|老人|認知症|毒親|実家|母親|父親|親子'),
 ('khach_hang','客|店員|カスハラ|クレーマー|レストラン|コンビニ|店長|飲食店|モンスター'),
 ('cong_cong','電車|新幹線|グリーン車|優先席|バス|飛行機|空港|妊婦|駐車場|迷惑'),
 ('tinh_yeu','恋愛|彼氏|彼女|片想い|片思い|告白|キュン|カップル|デート|初恋|両想い'),
 ('cam_dong','感動|泣ける|涙|ありがとう|奇跡|恩返し|最期|天国'),
 ('trinh_tham','推理|ミステリー|謎|犯人|探偵|真相|証拠|刑事'),
 ('toi_pham','事件|犯罪|詐欺|ストーカー|逮捕|警察|窃盗|泥棒|不審者|誘拐|殺'),
 ('sieu_nhien','心霊|幽霊|霊|ホラー|怖い話|呪|お化け|不思議|怪談|都市伝説'),
 ('hito_kowa','ヒトコワ|人怖|狂気|サイコ|執着|監視'),
 ('con_cai','育児|出産|妊娠|赤ちゃん|息子|娘|子供|子ども|ワンオペ'),
]
rows=[]
for f in glob.glob('m10/list/*.json')+glob.glob('cand/*.json'):
    if '_full' in f: continue
    try: d=json.load(open(f))
    except: continue
    if not isinstance(d,dict): continue
    for e in d.get('entries',[]):
        if not e or e.get('view_count') is None: continue
        t=(e.get('description') or e.get('title') or '')
        rows.append(dict(ch=f.split('/')[-1][:-5],id=e['id'],v=e['view_count'],t=t.replace('\n',' ')))
for x in json.load(open('m10/idx.json')):
    if x.get('src')=='youtube' and x.get('views'): rows.append(dict(ch=x['ch'],id=x['id'],v=x['views'],t=x.get('title') or ''))
seen=set(); R=[]
for r in rows:
    if (r['ch'],r['id']) in seen: continue
    seen.add((r['ch'],r['id'])); 
    r['cd']=[k for k,p in CD if re.search(p,r['t'])]
    R.append(r)
json.dump(R,open('m11/bai_chude.json','w'),ensure_ascii=False)
print('tong',len(R),'co chu de',sum(1 for r in R if r['cd']))
print(f"{'chu_de':14s} bai  kenh  trung_vi   top")
for k,_ in CD:
    S=[r for r in R if k in r['cd']]
    if not S: print(k,0); continue
    print(f"{k:14s} {len(S):4d} {len(set(r['ch'] for r in S)):4d} {int(statistics.median(r['v'] for r in S)):9d} {max(r['v'] for r in S):10d}")

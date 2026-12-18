# Kiem tra ho so TikTok: python3 hoso.py handle1 handle2 ...
import urllib.request,re,json,sys
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
for h in sys.argv[1:]:
    try:
        s=urllib.request.urlopen(urllib.request.Request(f'https://www.tiktok.com/@{h}',headers={'User-Agent':UA,'Accept-Language':'ja-JP'}),timeout=40).read().decode()
        j=json.loads(re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>',s).group(1))
        u=j['__DEFAULT_SCOPE__'].get('webapp.user-detail',{}).get('userInfo')
        if not u: print(h,'KHONG CO'); continue
        st=u.get('statsV2') or u['stats']; us=u['user']
        print(f"{h}\t{us.get('nickname')}\tfollow={st.get('followerCount')}\tvideo={st.get('videoCount')}\ttim={st.get('heartCount')}\t{(us.get('signature') or '').replace(chr(10),' ')[:80]}")
    except Exception as e: print(h,'LOI',e)

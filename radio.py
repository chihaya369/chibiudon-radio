"""Compact Japanese ChibiUdon feeds. Inputs are fixed, never player supplied."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone, date
from pathlib import Path
import json, re, html, sys
from urllib.request import Request, urlopen

JST=timezone(timedelta(hours=9))
JP="""北海道 札幌 43.06 141.35
青森県 青森 40.82 140.74
岩手県 盛岡 39.7 141.15
宮城県 仙台 38.27 140.87
秋田県 秋田 39.72 140.1
山形県 山形 38.25 140.34
福島県 福島 37.76 140.47
茨城県 水戸 36.37 140.47
栃木県 宇都宮 36.56 139.88
群馬県 前橋 36.39 139.06
埼玉県 さいたま 35.86 139.65
千葉県 千葉 35.61 140.12
東京都 新宿 35.69 139.69
神奈川県 横浜 35.44 139.64
新潟県 新潟 37.92 139.04
富山県 富山 36.7 137.21
石川県 金沢 36.56 136.66
福井県 福井 36.06 136.22
山梨県 甲府 35.66 138.57
長野県 長野 36.65 138.19
岐阜県 岐阜 35.42 136.76
静岡県 静岡 34.98 138.38
愛知県 名古屋 35.18 136.91
三重県 津 34.72 136.51
滋賀県 大津 35.02 135.86
京都府 京都 35.01 135.77
大阪府 大阪 34.69 135.5
兵庫県 神戸 34.69 135.2
奈良県 奈良 34.69 135.83
和歌山県 和歌山 34.23 135.17
鳥取県 鳥取 35.5 134.24
島根県 松江 35.47 133.05
岡山県 岡山 34.66 133.92
広島県 広島 34.39 132.46
山口県 山口 34.18 131.47
徳島県 徳島 34.07 134.56
香川県 高松 34.34 134.04
愛媛県 松山 33.84 132.77
高知県 高知 33.56 133.53
福岡県 福岡 33.59 130.4
佐賀県 佐賀 33.26 130.3
長崎県 長崎 32.75 129.87
熊本県 熊本 32.8 130.71
大分県 大分 33.24 131.61
宮崎県 宮崎 31.91 131.42
鹿児島県 鹿児島 31.6 130.56
沖縄県 那覇 26.21 127.68""".splitlines()
WORLD="""ソウル 37.57 126.98
釜山 35.18 129.08
台北 25.04 121.56
高雄 22.63 120.3
香港 22.32 114.17
北京 39.9 116.41
上海 31.23 121.47
広州 23.13 113.26
成都 30.57 104.07
マカオ 22.2 113.55
ウランバートル 47.92 106.92
マニラ 14.6 120.98
ハノイ 21.03 105.85
ホーチミン 10.82 106.63
バンコク 13.76 100.5
シンガポール 1.35 103.82
クアラルンプール 3.14 101.69
ジャカルタ -6.21 106.85
プノンペン 11.56 104.93
ビエンチャン 17.98 102.63
ヤンゴン 16.84 96.17
ニューデリー 28.61 77.21
ムンバイ 19.08 72.88
ダッカ 23.81 90.41
カトマンズ 27.72 85.32
コロンボ 6.93 79.86
イスラマバード 33.69 73.04
ドバイ 25.2 55.27
ドーハ 25.29 51.53
リヤド 24.71 46.68
テヘラン 35.69 51.39
イスタンブール 41.01 28.98
シドニー -33.87 151.21
メルボルン -37.81 144.96
ブリスベン -27.47 153.03
パース -31.95 115.86
オークランド -36.85 174.76
ウェリントン -41.29 174.78
スバ -18.14 178.44
ホノルル 21.31 -157.86
ロンドン 51.51 -0.13
パリ 48.86 2.35
ベルリン 52.52 13.41
ローマ 41.9 12.5
マドリード 40.42 -3.7
リスボン 38.72 -9.14
バルセロナ 41.39 2.17
アムステルダム 52.37 4.9
ブリュッセル 50.85 4.35
ウィーン 48.21 16.37
チューリヒ 47.38 8.54
プラハ 50.08 14.44
ワルシャワ 52.23 21.01
ブダペスト 47.5 19.04
アテネ 37.98 23.73
ダブリン 53.35 -6.26
オスロ 59.91 10.75
ストックホルム 59.33 18.07
ヘルシンキ 60.17 24.94
コペンハーゲン 55.68 12.57
レイキャビク 64.15 -21.94
キーウ 50.45 30.52
モスクワ 55.76 37.62
ブカレスト 44.43 26.1
ミラノ 45.46 9.19
ニューヨーク 40.71 -74.01
ロサンゼルス 34.05 -118.24
サンフランシスコ 37.77 -122.42
シアトル 47.61 -122.33
シカゴ 41.88 -87.63
ボストン 42.36 -71.06
マイアミ 25.76 -80.19
ワシントン 38.91 -77.04
ダラス 32.78 -96.8
ラスベガス 36.17 -115.14
デンバー 39.74 -104.99
アンカレジ 61.22 -149.9
バンクーバー 49.28 -123.12
トロント 43.65 -79.38
モントリオール 45.5 -73.57
メキシコシティ 19.43 -99.13
ハバナ 23.11 -82.37
パナマシティ 8.98 -79.52
ボゴタ 4.71 -74.07
リマ -12.05 -77.04
サンティアゴ -33.45 -70.67
ブエノスアイレス -34.6 -58.38
サンパウロ -23.55 -46.63
リオデジャネイロ -22.91 -43.17
ブラジリア -15.79 -47.88
カイロ 30.04 31.24
カサブランカ 33.57 -7.59
チュニス 36.81 10.18
ナイロビ -1.29 36.82
ラゴス 6.52 3.38
アクラ 5.6 -0.19
ダカール 14.72 -17.47
アディスアベバ 9.03 38.74
ケープタウン -33.92 18.42
ヨハネスブルグ -26.2 28.05""".splitlines()
SITE="https://chihaya369.github.io/chibiudon-radio/radio/"
KINDS=("radio","weather","world","space","calendar","news")
def get(url,limit=300000):
    with urlopen(Request(url,headers={"User-Agent":"ChibiUdon/1.0 (https://github.com/chihaya369/chibiudon-radio)"}),timeout=9) as r:
        b=r.read(limit+1)
    if len(b)>limit:raise ValueError("oversize")
    return json.loads(b)

def weather(now):
    import eccodes as ec
    def field(url,start,stop,points):
        if not 0<stop-start<12000000:raise ValueError("range")
        with urlopen(Request(url,headers={"Range":f"bytes={start}-{stop-1}"}),timeout=25) as f:
            blob=f.read(stop-start+1)
            if f.status!=206 or len(blob)!=stop-start:raise ValueError("length")
        h=ec.codes_new_from_message(blob)
        try:
            if [ec.codes_get(h,k) for k in ("Ni","Nj","scanningMode")]!=[1440,721,0]:raise ValueError("grid")
            return ec.codes_get_double_elements(h,"values",points)
        finally:ec.codes_release(h)
    hour=now.astimezone(timezone.utc).replace(minute=0,second=0,microsecond=0)
    base=hour-timedelta(hours=6)
    run=base.replace(hour=base.hour//6*6)
    url="https://noaa-gfs-bdp-pds.s3.amazonaws.com/"+run.strftime("gfs.%Y%m%d/%H/atmos/gfs.t%Hz.pgrb2.0p25.f")+f"{int((hour-run).total_seconds()/3600):03d}"
    with urlopen(url+".idx",timeout=10) as f: idx=[line.split(":") for line in f.read(250000).decode().splitlines()]
    points=[]
    for city in JP+WORLD:
        lat,lon=map(float,city.split()[-2:])
        points.append(round((90-lat)*4)*1440+round((lon%360)*4)%1440)
    def read(name,level):
        for a,b in zip(idx,idx[1:]):
            if a[3]==name and a[4].startswith(level):
                return field(url,int(a[1]),int(b[1]),points)
        raise ValueError(name)
    temp,cloud,rain=read("TMP","2 m above ground"),read("TCDC","entire atmosphere"),read("PRATE","surface")
    rows=[]
    for loc,t,c,r in zip(JP+WORLD,temp,cloud,rain):
        if not (193<t<340 and 0<=c<=101 and 0<=r<1):raise ValueError("invalid grid")
        name=" ".join(loc.split()[:-2])
        sky="降水あり" if r*3600>=0.1 else "くもり" if c>=75 else "晴れ"
        rows.append(f"{name}付近の予報は、{sky}、気温は{round(t-273.15)}度です。")
    if len(rows)!=147:raise ValueError("grid length")
    return hour,rows

def clean(s,n=92):
    return re.sub(r"[<>\x00-\x1f\u202a-\u202e]","",html.unescape(str(s))).strip()[:n]

def pack(kind,stamp,ttl,source,rows):
    t=stamp.astimezone(JST)
    return dict(schema="chibi/1",kind=kind,at=int(t.timestamp()),expires=int(t.timestamp())+ttl,
                time=t.strftime("%m/%d %H:%M JST"),source=source,rows=rows)
def valid(d,kind,now):
    return (isinstance(d,dict) and d.get("kind")==kind and d.get("schema")=="chibi/1" and
            d["at"]<=now.timestamp()+180 and now.timestamp()<d["expires"]<=d["at"]+86400 and
            isinstance(d["rows"],list) and 0<len(d["rows"])<=100 and
            all(isinstance(s,str) and 0<len(s)<=200 and clean(s,200)==s for s in d["rows"]))

def space(now):
    rows=[]
    try:
        v=get("https://api.wheretheiss.at/v1/satellites/25544")
        t=datetime.fromtimestamp(v["timestamp"],JST)
        x,y,h=v["latitude"],v["longitude"],v["altitude"]
        if v["id"]==25544 and -120<(now-t).total_seconds()<3600 and abs(x)<=90 and abs(y)<=180 and 200<h<600:
            rows.append(f'{t.hour}時{t.minute}分の国際宇宙ステーションは、{"北緯" if x>=0 else "南緯"}{abs(x):.1f}度、{"東経" if y>=0 else "西経"}{abs(y):.1f}度、高度およそ{round(h)}キロです。')
    except Exception as e:print("ISS",type(e).__name__)
    try:
        k=get("https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json")[-1]
        start=datetime.fromisoformat(k["time_tag"].replace("Z","")).replace(tzinfo=timezone.utc).astimezone(JST)
        if 0<=(now-start).total_seconds()<43200 and 0<=float(k["Kp"])<=9:
            rows.append(f'{start.month}月{start.day}日、{start.hour}時からの地磁気の活動を示すケーピー指数は、{float(k["Kp"]):.1f}です。')
    except Exception as e:print("Kp",type(e).__name__)
    return pack("space",now,3600,"Where the ISS at? / NOAA SWPC",rows)

def calendar(now):
    days=get("https://holidays-jp.github.io/api/v1/date.json")
    rows=[]
    for day in sorted(days):
        dt=date.fromisoformat(day);n=(dt-now.date()).days
        if n<0:continue
        rows.append(f"{dt.month}月{dt.day}日は、{clean(days[day],25)}です。"+("今日です。" if not n else f"あと{n}日です。"))
        if len(rows)>=8:break
    return pack("calendar",now,int(((now+timedelta(days=1)).replace(hour=0,minute=0,second=0,microsecond=0)-now).total_seconds()),"Holidays JP",rows)

def news(folder,now):
    import xml.etree.ElementTree as ET
    with urlopen("https://www.pref.mie.lg.jp/app/rss/hodo_rss/",timeout=15) as f:
        root=ET.fromstring(f.read(500000))
    data={"items":[dict(title=x.findtext("{*}title",""),source="三重県 報道発表",published=x.findtext("{*}date","")) for x in root.findall(".//{*}item")]}
    rows=[]
    for d in data["items"]:
        title=clean(d.get("title",""));src=clean(d.get("source",""),25)
        if title and src and title not in [x["title"] for x in rows]:
            rows.append(dict(title=title,source=src,date=clean(d.get("published",""),10)))
        if len(rows)>=12:break
    result=pack("news",now,21600,"三重県 報道発表",[x["source"]+"から。"+x["title"] for x in rows])
    result["articles"]=rows
    return result
def save(out,d):
    b=json.dumps(d,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()
    if len(b)>24000:raise ValueError("size limit")
    path=out/(d["kind"]+".json");tmp=path.with_suffix(".tmp");tmp.write_bytes(b);tmp.replace(path)
    print(path,len(d["rows"]),len(b),flush=True)
def save_bundle(out):
    feeds = {k: (out / (k + ".json")).read_text(encoding="utf-8") for k in KINDS}
    payload = json.dumps(feeds, ensure_ascii=False, separators=(",", ":")).encode()
    if len(payload) > 180000:
        print("Skipping oversized bundle", flush=True)
        return
    tmp = out / "all.tmp"
    tmp.write_bytes(payload)
    tmp.replace(out / "all.json")
    print("radio/all.json", len(payload), flush=True)

def publish(folder=Path("public")):
    now=datetime.now(JST)
    out=folder/"radio";out.mkdir(exist_ok=True,parents=True)
    results={}
    def accept(k,d):
        if valid(d,k,now):results[k]=d
    def prior(k):
        try:accept(k,get(SITE+k+".json",24000))
        except Exception:pass
    with ThreadPoolExecutor(5) as pool:
        tasks={k:pool.submit(fn,now) for k,fn in [("space",space),("calendar",calendar)]}
        tasks["news"]=pool.submit(news,folder,now)
        list(pool.map(prior,["weather","world"]))
        pair=("weather","world")
        if not all(k in results and now.timestamp()-results[k]["at"]<3600 for k in pair):
            try:
                hour,rows=weather(now)
                for k,items in zip(pair,[rows[:47],rows[47:]]):
                    accept(k,pack(k,hour,10800,"NOAA / NCEP GFS 0.25°",items))
            except Exception as e:print("GFS",type(e).__name__,str(e)[:90])
        for k,f in tasks.items():
            try:accept(k,f.result())
            except Exception as e:print(k,type(e).__name__)
            if k not in results:prior(k)
    lines=[];limits=[];credits=[]
    for k,index in [("weather",12),("world",0),("calendar",0),("space",0)]:
        d=results.get(k)
        if d and len(d["rows"])>index:
            phrase=d["rows"][index]
            if k in ("weather","world"):phrase=str(datetime.fromtimestamp(d["at"],JST).hour)+"時の"+phrase
            if sum(map(len,lines))+len(phrase)<167:
                lines.append(phrase);limits.append(d["expires"]);credits.append(d["source"])
    if lines:
        intro=f"ちびうどん放送局、{now.month}月{now.day}日、{now.hour}時{now.minute}分の便です。"
        accept("radio",pack("radio",now,min(3600,min(limits)-int(now.timestamp()))," / ".join(dict.fromkeys(credits)),[intro+"".join(lines)]))
    if not results:raise RuntimeError("No valid feeds")
    for k in KINDS:
        d=results.get(k)
        if not d:d=pack(k,now,0,"unavailable",[])
        save(out,d)
    save_bundle(out)
if __name__=="__main__":publish()



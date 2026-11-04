import json, sys
def mapper(edl):
    cum=[];c=0
    for a,b in edl: cum.append(c); c+=b-a
    def f(t):
        for (a,b),cc in zip(edl,cum):
            if t<a: return round(cc,3)
            if t<=b: return round(cc+t-a,3)
        return round(c,3)
    return f,c

AYAH_87_7="إِلَّا مَا <hl>شَآءَ</hl> ٱللَّهُ ۚ إِنَّهُۥ يَعْلَمُ ٱلْجَهْرَ وَمَا يَخْفَىٰ"
AYAH_1_7="صِرَٰطَ ٱلَّذِينَ أَنْعَمْتَ <hl>عَلَيْهِمْ غَيْرِ</hl> ٱلْمَغْضُوبِ عَلَيْهِمْ وَلَا ٱلضَّآلِّينَ"

SPEC={
"v1":{"topic":"Mad Wajib Muttasil","scenes":[
 {"type":"title","t0":2.85,"t1":8.3,"label":"HUKUM TAJWID","title":"Mad Wajib Muttasil","ar":"مَدّ وَاجِب مُتَّصِل"},
 {"type":"zoom","t0":8.45,"t1":10.4,"text":"APA ITU?","small":"Mad Wajib Muttasil"},
 {"type":"def","t0":11.0,"t1":19.3,"label":"DEFINISI","items":[["Huruf Mad","ا و ي",15.3],["Huruf Hamzah","ء",16.8]],"foot":"dalam <b>satu kalimah</b>","tfoot":18.1},
 {"type":"check","t0":20.0,"t1":30.8,"label":"SYARAT","title":"Huruf Mad","items":[["ا","Alif",23.4],["و","Waw",23.95],["ي","Ya",24.9],["ء","bertemu Hamzah · satu kalimah",28.4]]},
 {"type":"chart","t0":31.0,"t1":46.2,"label":"KADAR BACAAN","title":"Berapa harakat?","bars":[["Wasal","4 / 5",5,33.5,False],["Waqaf","6",6,44.8,True]]},
 {"type":"ayah","t0":46.5,"t1":55.45,"label":"CONTOH AYAT","ref":"Surah Al-A'la · Ayat 7","ar":AYAH_87_7,"tr":"“Kecuali apa yang dikehendaki Allah…”","digizoom":True},
 {"type":"break","t0":55.5,"t1":65.4,"label":"PERHATIKAN KALIMAH","word":"شَآءَ","parts":[["شَ","Syin",56.3,False],["آ","Alif · huruf mad",60.6,True],["ءَ","Hamzah",63.3,True]],"foot":"Huruf mad + hamzah dalam <b>satu kalimah</b>","tfoot":64.4},
 {"type":"zoom","t0":65.4,"t1":68.7,"text":"6 HARAKAT","small":"Jika WAQAF","tt":67.85},
 {"type":"dots","t0":68.7,"t1":74.0,"label":"WAQAF","ar":"مَا شَآءْ","n":6,"fill":6,"caption":"6 harakat"},
 {"type":"dots","t0":74.05,"t1":81.5,"label":"WASAL","ar":"مَا شَآءَ ٱللَّهُ","n":6,"fill":5,"soft":4,"caption":"4 / 5 harakat sahaja","delay":3.6},
 {"type":"outro","t0":81.5,"t1":99}
]},
"v2":{"topic":"Izhar Syafawi","scenes":[
 {"type":"title","t0":1.8,"t1":4.4,"label":"HUKUM TAJWID","title":"Izhar Syafawi","ar":"إِظْهَار شَفَوِي"},
 {"type":"zoom","t0":4.45,"t1":6.3,"text":"APA ITU?","small":"Izhar Syafawi"},
 {"type":"def","t0":6.85,"t1":17.8,"label":"DEFINISI","items":[["Mim Sakinah","مْ",9.8],["Huruf Hijaiyah","ا ب ت…",12.4]],"foot":"selain huruf <b>م</b> &amp; <b>ب</b>","tfoot":15.3},
 {"type":"check","t0":24.7,"t1":32.75,"label":"CARA BACAAN","title":"Dibaca dengan…","items":[["✦","Jelas",26.6],["✦","Terang",27.25],["✦","Nyata",28.25],["✕","Tanpa dengung",29.6],["✕","Tanpa memanjangkan bacaan",31.0]]},
 {"type":"ayah","t0":33.1,"t1":44.2,"label":"CONTOH AYAT","ref":"Surah Al-Fatihah · Ayat 7","ar":AYAH_1_7,"tr":"“…bukan (jalan) orang-orang yang Engkau telah murkai…”","digizoom":True},
 {"type":"break","t0":44.2,"t1":57.0,"label":"PERHATIKAN","word":"عَلَيْهِمْ غَيْرِ","parts":[["مْ","Mim sakinah",45.9,True],["غ","Huruf ghain",47.2,True],["2","Dua kalimah",49.9,False]],"foot":"Dibaca jelas · tiada dengung · tiada hukum lain","tfoot":54.5},
 {"type":"line","t0":57.0,"t1":64.6,"ar":"عَلَيْهِمْ غَيْرِ ٱلْمَغْضُوبِ عَلَيْهِمْ","sub":"Dibaca secara jelas","digizoom":True},
 {"type":"zoom","t0":64.6,"t1":67.95,"text":"IZHAR SYAFAWI","small":"Itulah hukum","tt":66.5},
 {"type":"outro","t0":67.95,"t1":99}
]}}

S=sys.argv[1]
for v,sp in SPEC.items():
    edl=json.load(open(f"{v}_edl.json")); f,dur=mapper(edl)
    out={"topic":sp["topic"],"dur":dur,"scenes":[]}
    for sc in sp["scenes"]:
        s=dict(sc)
        for k in list(s):
            if k in("t0","t1","tt","tfoot"): s[k]=f(s[k])
        for key in("items","parts","bars"):
            if key in s:
                s[key]=[[*x[:2], f(x[2]) if key!="bars" else x[2], *x[3:]] if key!="bars" else [x[0],x[1],x[2],f(x[3]),x[4]] for x in s[key]]
        if s["type"]=="outro": s["t1"]=dur+1
        out["scenes"].append(s)
    json.dump(out,open(f"{v}_spec.json","w"),ensure_ascii=False,indent=1)
    print(v,dur,[ (s["type"],s["t0"],s["t1"]) for s in out["scenes"]])

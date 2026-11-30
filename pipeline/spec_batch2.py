import json, sys
from importlib import util
def mapper(edl):
    cum=[];c=0
    for a,b in edl: cum.append(c); c+=b-a
    def f(t):
        for (a,b),cc in zip(edl,cum):
            if t<a: return round(cc,3)
            if t<=b: return round(cc+t-a,3)
        return round(c,3)
    return f,c
A_1_34="ٱلرَّحْمَٰنِ <hl>ٱلرَّحِيمِ</hl> ۝٣ مَٰلِكِ يَوْمِ <hl>ٱلدِّينِ</hl> ۝٤"
A_18_12="ٱلْحَمْدُ لِلَّهِ ٱلَّذِىٓ أَنزَلَ عَلَىٰ عَبْدِهِ ٱلْكِتَٰبَ وَلَمْ يَجْعَل لَّهُۥ <hl>عِوَجَاۜ</hl> ۝١ قَيِّمًا لِّيُنذِرَ بَأْسًا شَدِيدًا…"
A_106="لِإِيلَٰفِ <hl>قُرَيْشٍ</hl> ۝١ إِۦلَٰفِهِمْ رِحْلَةَ ٱلشِّتَآءِ وَ<hl>ٱلصَّيْفِ</hl> ۝٢ فَلْيَعْبُدُوا۟ رَبَّ هَٰذَا <hl>ٱلْبَيْتِ</hl> ۝٣ ٱلَّذِىٓ أَطْعَمَهُم مِّن جُوعٍ وَءَامَنَهُم مِّنْ <hl>خَوْفٍۭ</hl> ۝٤"
SPEC={
"v3":{"topic":"Mad 'Arid Lissukun","scenes":[
 {"type":"title","t0":2.62,"t1":6.85,"label":"HUKUM TAJWID","title":"Mad 'Arid Lissukun","ar":"مَدّ عَارِض لِلسُّكُون"},
 {"type":"zoom","t0":6.9,"t1":8.6,"text":"APA ITU?","small":"Mad 'Arid Lissukun"},
 {"type":"def","t0":8.64,"t1":18.6,"label":"DEFINISI","items":[["Huruf Mad","ا و ي",10.0],["Waqaf di akhir kalimah","ـْ",12.2]],"foot":"huruf mad: <b>Alif</b> · <b>Waw</b> · <b>Ya</b>","tfoot":16.1},
 {"type":"chart","t0":18.7,"t1":36.9,"label":"KADAR BACAAN","title":"Berapa harakat?","bars":[["Waqaf","2 · 4 · 6",6,25.6,True],["Wasal","2 · Mad Asli",2.6,33.3,False]]},
 {"type":"ayah","t0":37.36,"t1":52.6,"label":"CONTOH AYAT","ref":"Surah Al-Fatihah · Ayat 3–4","ar":A_1_34,"tr":"“Yang Maha Pemurah, lagi Maha Mengasihani. Yang Menguasai pemerintahan hari Pembalasan.”","digizoom":True},
 {"type":"check","t0":53.5,"t1":70.2,"label":"TIPS","title":"Samakan kadar mad","items":[["١","Satu surah · satu bacaan",57.5],["٤","Pilih 4 harakat → semua 4",61.0],["٦","Pilih 6 harakat → semua 6",67.4]]},
 {"type":"zoom","t0":70.2,"t1":72.05,"text":"KONSISTEN","small":"INGAT","tt":70.3},
 {"type":"outro","t0":72.05,"t1":99}]},
"v4":{"topic":"Saktah","scenes":[
 {"type":"title","t0":3.9,"t1":7.2,"label":"HUKUM TAJWID","title":"Bacaan Saktah","ar":"سَكْتَة"},
 {"type":"zoom","t0":7.24,"t1":8.5,"text":"APA ITU?","small":"Saktah"},
 {"type":"def","t0":8.54,"t1":19.6,"label":"DEFINISI","items":[["Henti seketika · 2 harakat","٢",12.76],["Tanpa ambil nafas","✕",14.04]],"foot":"lalu <b>sambung semula</b> bacaan","tfoot":15.76},
 {"type":"break","t0":20.1,"t1":26.95,"label":"TANDA DALAM MUSHAF","word":"عِوَجَاۜ","quranword":True,"parts":[["س","Sin kecil di atas kalimah",22.9,True]],"foot":"Nampak tanda ini? Itulah <b>saktah</b>","tfoot":24.0},
 {"type":"check","t0":27.0,"t1":39.4,"label":"4 TEMPAT SAKTAH","title":"Riwayat Hafs","items":[["١","Al-Kahf : 1 — <span class=arw>عِوَجَا</span>",30.7],["٢","Yasin : 52 — <span class=arw>مَّرْقَدِنَا</span>",31.3],["٣","Al-Qiyamah : 27 — <span class=arw>مَنْ</span>",31.9],["٤","Al-Mutaffifin : 14 — <span class=arw>بَلْ</span>",32.5]]},
 {"type":"ayah","t0":39.97,"t1":55.2,"label":"CONTOH AYAT","ref":"Surah Al-Kahf · Ayat 1–2","ar":A_18_12,"tr":"“…dan tidak menjadikan padanya sesuatu yang bengkok (terpesong).”","digizoom":True},
 {"type":"break","t0":55.2,"t1":64.0,"label":"PERHATIKAN","word":"عِوَجَاۜ قَيِّمًا","quranword":True,"parts":[["عِوَجَا","Kalimah",56.5,False],["س","Tanda sin kecil",59.5,True]],"foot":"Ini adalah <b>bacaan saktah</b>","tfoot":61.0},
 {"type":"dots","t0":64.4,"t1":71.05,"label":"SAKTAH","ar":"عِوَجَاۜ قَيِّمًا","n":2,"fill":2,"caption":"Henti 2 harakat · tanpa nafas"},
 {"type":"outro","t0":71.05,"t1":99}]},
"v5":{"topic":"Mad Lin","scenes":[
 {"type":"title","t0":6.75,"t1":12.6,"label":"HUKUM TAJWID","title":"Mad Lin","ar":"مَدّ لِين"},
 {"type":"zoom","t0":13.26,"t1":20.1,"text":"KELIRU?","small":"BACAAN HUJUNG AYAT","tt":18.3},
 {"type":"ayah","t0":20.16,"t1":32.6,"label":"CONTOH AYAT","ref":"Surah Quraisy · Ayat 1–4","ar":A_106,"tr":"“Kerana kebiasaan aman tenteram kaum Quraisy…”","digizoom":True},
 {"type":"break","t0":32.64,"t1":50.3,"label":"BEZAKAN","word":"ٱلرَّحِيمْ &nbsp;·&nbsp; قُرَيْشْ","quranword":True,"parts":[["ـِيْ","Kasrah + ya → Mad 'Arid",37.8,False],["ـَيْ","Fathah + ya mati → ?",44.3,True]],"foot":"Apa hukumnya? <b>Mad Lin!</b>","tfoot":50.4},
 {"type":"def","t0":50.4,"t1":60.7,"label":"DEFINISI","items":[["Huruf Lin (mati)","وْ  يْ",55.6],["Sebelumnya berbaris fathah","ـَ",59.2]],"foot":"contoh: <b>خَوْفْ</b> · <b>بَيْتْ</b>","tfoot":60.0},
 {"type":"dots","t0":60.7,"t1":69.5,"label":"WAQAF SAHAJA","ar":"قُرَيْشْ","n":6,"fill":6,"caption":"2 · 4 · 6 harakat"},
 {"type":"line","t0":69.56,"t1":83.8,"ar":"قُرَيْشْ · ٱلصَّيْفْ · ٱلْبَيْتْ · خَوْفْ","sub":"Hujung kalimah dimatikan"},
 {"type":"check","t0":83.86,"t1":97.5,"label":"JIKA SAMBUNG (WASAL)","title":"Baca biasa sahaja","items":[["✕","Tidak dipanjangkan",91.4],["✦","Terus sambung ayat seterusnya",93.2],["✕","Tiada hukum Mad Lin",96.3]]},
 {"type":"outro","t0":97.6,"t1":999}]}}
for v,sp in SPEC.items():
    edl=json.load(open(f"{v}_edl.json")); f,dur=mapper(edl)
    out={"topic":sp["topic"],"dur":dur,"scenes":[]}
    for sc in sp["scenes"]:
        s=dict(sc)
        for k in ("t0","t1","tt","tfoot"):
            if k in s: s[k]=f(s[k])
        if "items" in s: s["items"]=[[x[0],x[1],f(x[2])] for x in s["items"]]
        if "parts" in s: s["parts"]=[[x[0],x[1],f(x[2]),x[3]] for x in s["parts"]]
        if "bars" in s: s["bars"]=[[x[0],x[1],x[2],f(x[3]),x[4]] for x in s["bars"]]
        if s["type"]=="outro": s["t1"]=dur+1
        out["scenes"].append(s)
    json.dump(out,open(f"{v}_spec.json","w"),ensure_ascii=False,indent=1)
    print(v,round(dur,1),[(s["type"],s["t0"],s["t1"]) for s in out["scenes"]])

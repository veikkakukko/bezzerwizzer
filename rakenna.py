"""Kokoaa kysymykset/*.txt -> kysymykset.js. Rivi: kysymys|vastaus tai kysymys|vastaus|a;b;c;d"""
import glob,json
K=[('arkkitehtuuri','Arkkitehtuuri'),('design','Design'),('elokuva','Elokuva'),('historia','Historia'),('ihminen','Ihminen'),('kieli','Kieli'),('kirjallisuus','Kirjallisuus'),('liike','Liike-elämä'),('luonto','Luonto'),('maantieto','Maantieto'),('musiikki','Musiikki'),('perinteet','Perinteet & uskomukset'),('politiikka','Politiikka'),('ruoka','Ruoka & juoma'),('taide','Taide'),('tekniikka','Tekniikka & pelit'),('televisio','Televisio'),('tiede','Tiede'),('urheilu','Urheilu'),('yhteiskunta','Yhteiskunta')]
F=sorted(glob.glob('kysymykset/*.txt')); assert len(F)==20
o={}
for (i,n),f in zip(K,F):
    r=[]
    for l in open(f,encoding='utf-8'):
        if l.strip():
            p=l.strip().split('|'); r.append(p[:2]+([p[2].split(';')] if len(p)>2 else []))
    assert len(r)==100,(f,len(r)); o[i]={'n':n,'k':r}
open('kysymykset.js','w',encoding='utf-8').write('const KATEGORIAT='+json.dumps(o,ensure_ascii=False,indent=0)+';\n')
print('ok')

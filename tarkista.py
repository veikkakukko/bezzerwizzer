import glob,re,collections,os
seen={};n=0;ans=collections.defaultdict(list)
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/kysymykset/*.txt')):
    b=os.path.basename(f);c=0;L=collections.Counter()
    for i,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l.strip(): continue
        p=l.split('|');c+=1
        if len(p) not in(2,3) or not p[0].endswith('?') or not all(p): print('MUOTO',b,i,l)
        if len(p)==3:
            o=p[2].split(';')
            if len(o)!=4 or p[1].split(' (')[0] not in o: print('VAIHT',b,i,l)
        k=norm(p[0])
        if k in seen: print('SAMA',b,i,l,seen[k])
        seen[k]=b
        a=norm(re.sub(r'\(.*','',p[1]))
        if len(a)>3 and len(p)==2 and (a[:max(4,len(a)-3)] in k): print('PALJ',b,i,l)
        L[a]+=1; ans[a].append(b[:2]+' '+p[0])
    if c!=100: print('MÄÄRÄ',b,c)
    n+=c
print(n)
for a,q in ans.items():
    if len(q)>2 or (len(q)==2 and q[0][:2]==q[1][:2]): print('VAST',a,'<<',' ## '.join(q))

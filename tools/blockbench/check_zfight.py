# 回転が同じキューブ同士で、同じ向きの面が同一平面で重なる箇所 (ちらつきの原因) を探す
import json,sys,itertools
d=json.load(open(sys.argv[1])); bone={}
def w(n):
    for c in n['children']:
        if isinstance(c,dict): w(c)
        else: bone[c]=(n['name'], tuple(n['rotation']))
w(d['outliner'][0])
def key(e): return (bone[e['uuid']][0] if any(bone[e['uuid']][1]) or bone[e['uuid']][0] in('string_upper',) else 'fix', tuple(e['rotation']), tuple(e['origin']) if any(e['rotation']) else 0)
E=[(e,[v-e['inflate'] for v in e['from']],[v+e['inflate'] for v in e['to']],key(e)) for e in d['elements']]
for (a,a0,a1,k),(b,b0,b1,l) in itertools.combinations(E,2):
    if k!=l: continue
    for ax in range(3):
        for nm,p,q in (('min',a0,b0),('max',a1,b1)):
            if abs(p[ax]-q[ax])>.004: continue
            o=1
            for t in range(3):
                if t!=ax: o*=max(0,min(a1[t],b1[t])-max(a0[t],b0[t]))
            if o>.05: print('xyz'[ax]+nm,round(p[ax],2),a['name'],b['name'],round(o,2))

# 指定したボーン群のキューブが他のキューブに入り込んでいる量を、点サンプリングで調べる (ZYX)
import json,sys,numpy as np
from math import *
d=json.load(open(sys.argv[1])); names=sys.argv[2].split(','); E={e['uuid']:e for e in d['elements']}
def R(r):
    x,y,z=map(radians,r); c,s=cos,sin
    return np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])@np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])@np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])
out=[]
def aff(o,r): M=np.eye(4); M[:3,:3]=R(r); o=np.array(o,float); M[:3,3]=o-M[:3,:3]@o; return M
def w(n,M):
    M=M@aff(n['origin'],n['rotation'])
    for c in n['children']:
        if isinstance(c,dict): w(c,M)
        else: e=E[c]; out.append((n['name'],e,M@aff(e['origin'],e['rotation'])))
w(d['outliner'][0],np.eye(4))
for bn,e,M in out:
    if bn not in names: continue
    f,t=np.array(e['from']),np.array(e['to']); n=[max(2,int(ceil(v/.25))) for v in t-f]
    g=np.stack(np.meshgrid(*[np.linspace(f[i],t[i],n[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3)
    P=(M[:3,:3]@g.T).T+M[:3,3]
    for b2,e2,M2 in out:
        if b2 in names: continue
        q=(np.linalg.inv(M2[:3,:3])@(P-M2[:3,3]).T).T; a,b=np.array(e2['from'])+.02,np.array(e2['to'])-.02
        k=np.minimum(q-a,b-q).min(1); 
        if (k>0).any(): print(f"{e['name']} -> {e2['name']}: 点 {int((k>0).sum())}/{len(P)} 最大深さ {k.max():.2f}")

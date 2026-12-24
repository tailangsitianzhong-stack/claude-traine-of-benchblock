# 静止姿勢の世界座標で、向きが同じキューブ同士の同じ向きの面が同一平面で重なる箇所 (ちらつきの原因) を探す。本体で保存し直す前後どちらの形式も読める
# 使い方: python3 check_zfight.py model.bbmodel
import json,sys,os
import numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models'))
from bbgen import rot
d=json.load(open(sys.argv[1])); G={g['uuid']:g for g in d.get('groups',[])}; EL={e['uuid']:e for e in d['elements']}; B={}
def w(n,R,t,po):
    n={**G.get(n['uuid'],{}),**n}; o=np.array(n.get('origin',[0,0,0]),float); t=t+R@(o-po); R=R@rot(n.get('rotation',[0,0,0]))
    for c in n['children']:
        if isinstance(c,dict): w(c,R,t,o); continue
        e=EL[c]; eo=np.array(e['origin'],float); q=R@rot(e.get('rotation',[0,0,0])); i=e.get('inflate',0); c0=t+R@(eo-o)
        B[c]=(e['name'],n['name'],q,q.T@c0+np.array(e['from'],float)-i-eo,q.T@c0+np.array(e['to'],float)+i-eo)
for r in d['outliner']: w(r,np.eye(3),np.zeros(3),np.zeros(3))
D={}
for b in B.values(): D.setdefault(tuple((b[2].round(4)+0.).ravel()),[]).append(b)
n=0
for L in D.values():
    for i,(a,ga,_,a0,a1) in enumerate(L):
        for b,gb,_,b0,b1 in L[i+1:]:
            m=np.maximum(0,np.minimum(a1,b1)-np.maximum(a0,b0))
            for ax in range(3):
                o=np.prod(np.delete(m,ax))
                for nm,p,q in (('min',a0,b0),('max',a1,b1)):
                    if abs(p[ax]-q[ax])<=.004 and o>.05: n+=1; print('xyz'[ax]+nm,ga+'/'+a,gb+'/'+b,round(float(o),2))
print(d['name'],'部品',len(B),'向きの種類',len(D),'重なる面',n)

"""静止時の外形 (冠・演出・傷・膜・鎖を除く) と、骨の世界座標を表示"""
import sys; sys.argv=['x','--rest']
from build_giant import *
def ext(no=('crown','fx_','scar_','veil','chain')):
    P=[]; 
    for c,(A,t) in zip(M.cubes,M.frames()):
        b=c['bone']; ch=[]
        while b: ch.append(b); b=M.bones[b]['parent']
        if any(x.startswith(n) for x in ch for n in no): continue
        P.append((np.array([[(c['a'],c['z'])[m>>i&1][i] for i in range(3)] for m in range(8)])@A.T+t,c['name'],c['bone']))
    return P
P=ext(); A=np.concatenate([p for p,_,_ in P]); print('外形',A.min(0).round(1),A.max(0).round(1),'最高',max(P,key=lambda q:q[0][:,1].max())[1:],'最低',min(P,key=lambda q:q[0][:,1].min())[1:])
for n in ('head','right_arm','right_hand','right_foot'): Q=np.concatenate([p for p,_,b in P if (b==n or b.startswith('shell_'+n) or (n=='right_hand' and b.startswith('right_f') and b[7:8].isdigit()))]); print(n,Q.min(0).round(1),Q.max(0).round(1))
for b in ('chest','neck','head','right_arm','right_forearm','right_hand','right_leg','right_shin','right_foot','great_eye'): print(b, M.world(b)[1].round(1))

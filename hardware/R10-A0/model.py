"""MedPhoto A0. Millimetres. Run with Python 3, no packages."""
from math import sin,cos,pi,hypot
from collections import Counter
from struct import pack
from pathlib import Path

W,D,H = 90,56,18
R = 5
axis = 11
lower,upper = 28,49
wall = 2
split = 21
assert 12<lower<upper-16 and upper<W-12
assert W-2*wall>=69 and D-split-wall>=32 and H-2*wall>=10
assert 8<axis<split-8

def arc(x,y,r,a,b,n=12):
    return [(round(x+r*cos(t),6),round(y+r*sin(t),6))
            for t in [a+(b-a)*i/n for i in range(n+1)]]

def plate(r1,r2):
    # Split at the midpoint between bores. Sweep each half around its own bore.
    mid=(upper+lower)/2
    left=arc(R,D-R,R,pi/2,pi)+arc(R,R,R,pi,1.5*pi)
    right=arc(W-R,R,R,-pi/2,0)+arc(W-R,D-R,R,0,pi/2)
    for x,r,path in [(lower,r1,[(mid,D)]+left+[(mid,0)]),
                     (upper,r2,[(mid,0)]+right+[(mid,D)])]:
        # Subdivide straight edges to approximate circular holes.
        ring=[]
        for a,b in zip(path,path[1:]+path[:1]):
            n=1+int(hypot(b[0]-a[0],b[1]-a[1])/1.4)
            ring.extend(tuple(round(u+(v-u)*i/n,6) for u,v in zip(a,b)) for i in range(n))
        def bore(p):
            dx,dy=p[0]-x,p[1]-axis
            k=r/hypot(dx,dy)
            return (round(x+dx*k,6),round(axis+dy*k,6))
        for a,b in zip(ring,ring[1:]+ring[:1]):
            yield a,b,bore(b),bore(a)

def cradle():
    # U-wall and front divider. Rear open for both plugs.
    X=[0,wall,W-wall,W]
    Y=[R,split,split+wall,D-R]
    for i in range(3):
        for j in range(3):
            if i==1 and j!=1: continue
            yield (X[i],Y[j]),(X[i+1],Y[j]),(X[i+1],Y[j+1]),(X[i],Y[j+1])

def write(name,cells,h):
    triangles=[]
    sides=set()
    def quad(a,b,c,d):
        triangles.extend([(a,b,c),(a,c,d)])
    for points in cells:
        quad(*(p+(h,) for p in points))
        quad(*(p+(0,) for p in reversed(points)))
        for a,b in zip(points,points[1:]+points[:1]):
            if (b,a) in sides: sides.remove((b,a))
            else: sides.add((a,b))
    for a,b in sorted(sides): quad(a+(0,),b+(0,),b+(h,),a+(h,))
    edges=Counter()
    volume=0
    data=bytearray(pack('<80sI',b'MedPhoto fit only',len(triangles)))
    for t in triangles:
        edges.update(zip(t,t[1:]+t[:1]))
        a,b,c=t
        u,v=[[x-y for x,y in zip(p,a)] for p in (b,c)]
        normal=[u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
        mag=hypot(*normal)
        assert mag>1e-8
        volume+=sum(x*y for x,y in zip(a,normal))/6
        data.extend(pack('<12fH',*[x/mag for x in normal],*a,*b,*c,0))
    assert all(n==edges[b,a]==1 for (a,b),n in edges.items()) and volume>0
    print(name,len(triangles),'triangles',round(volume/1000,2),'cc')
    Path(name+'.stl').write_bytes(data)

write('top',plate(2,3.5),wall)
write('bottom',plate(3.5,7),wall)
write('spacer',cradle(),H-2*wall)

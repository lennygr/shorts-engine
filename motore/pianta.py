import random
# 1 unita' = 20 m reali (plastico 1:200, 1 unita' = 10 cm). Tavola x -4..4, y -5..5, porto y>3.1
TANK=(-0.1,1.75,0.68,0.76)
def buildings():
    r=random.Random(7); B=[]
    cols=[(-3.85,-2.25),(-1.8,-0.5),(0.3,1.75),(2.2,3.85)]
    rows=[(-1.35,-0.15),(-3.05,-1.8),(-4.85,-3.5)]
    for ci,(x0,x1) in enumerate(cols):
        for ri,(y0,y1) in enumerate(rows):
            for half in (0,1):               # due file schiena contro schiena
                ya=y0+(y1-y0)*(.5*half)+(.03 if half else 0); yb=y0+(y1-y0)*(.5*half+.5)-(0 if half else .03)
                x=x0
                while x<x1-.2:
                    w=min(r.uniform(.34,.56),x1-x)
                    if x1-(x+w)<.25: w=x1-x
                    h=r.choice([.48,.6,.6,.72,.84])*r.uniform(.94,1.06)
                    B.append((x+.004,x+w-.004,ya,yb,h,half)); x+=w
    # edifici bassi del molo
    for x0,x1,y0,y1,h in [(-3.7,-2.5,1.2,2.6,.34),(-2.2,-1.45,1.9,2.8,.28),(1.35,2.3,1.5,2.7,.32),(2.7,3.7,1.3,2.8,.38)]:
        B.append((x0,x1,y0,y1,h,2))
    return B

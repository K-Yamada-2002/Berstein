"""Optional numerical discovery. Only levels.py is needed for verification."""
from levels import HERE,FIBER,BOUNDS,graph,words
import sys

sys.path.insert(0,str(FIBER))
from fit import iterate
sys.path.pop(0)


def fit(edges):
    x,y=.65,.68
    a,v=iterate(edges,x,31,rounds=500)
    for _ in range(9):
        b,v=iterate(edges,y,31,v,rounds=800)
        if abs(b-1)<1e-14:
            break
        x,y,a=y,y-(b-1)*(y-x)/(b-a),b
    b,v=iterate(edges,y,31,v,rounds=800)
    return y,[[round(float(x)*10**23) for x in row] for row in v]


if __name__=="__main__":
    for name in BOUNDS:
        y,vec=fit(graph(words(name))[0])
        text="".join(" ".join(map(str,row))+"\n" for row in vec)
        print(name,y,"matches saved coefficients",text==(HERE/(name+".poly")).read_text())

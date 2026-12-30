"""Damaged proposals must fail, even if all unrelated inputs are valid."""
import prove as p


def reject(fn,*args):
    try:
        fn(*args)
    except AssertionError:
        return
    raise AssertionError("unexpected acceptance")


def controls():
    data,table = p.read()
    line = (p.HERE/"left.txt").read_text().splitlines()[0]
    p.band(data,table,line)
    x,y,m,row,start,stop = line.split()
    reject(p.band,data,table," ".join((x,y,m,str((int(row)+12)%2400),start,stop)))
    reject(p.band,data,table," ".join((x,y,m,row,"-1",stop)))
    reject(p.band,data,table," ".join(("411",y,m,row,start,stop)))
    reject(p.band,data,table," ".join((x,"214",m,row,start,stop)))
    u,v,r,l,h,a,b = p.LEFT[0]
    reject(p.rings,data,table,((u,v,r,l,h,-30000,b),))
    reject(p.rings,data,table,((u,"12",r,l,h,a,b),))
    reject(p.rings,data,table,p.LEFT[:2]+p.LEFT[3:])
    print("7 rejected")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    controls()

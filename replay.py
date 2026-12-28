"""Check the package files and rerun the exact checks of the examples."""
from fractions import Fraction as F
from pathlib import Path
import contextlib, hashlib, io, json, re, runpy

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")
base = Path(__file__).resolve().parent

EXPECTED = [
    "Dimension 8, all 70 half patterns, 36 successive intersections",
    "Dimension 20 verified 221 consecutive strict intersections, all signs and omitted endpoints",
    "Dimension 21 verified 244 consecutive strict intersections, all signs and omitted endpoints",
    "Dimension 30 verified 496 consecutive strict intersections, all signs and omitted endpoints",
]

def integrity():
    files = json.loads((base/"SHA256.json").read_text(encoding="utf-8"))
    required = {"paper.tex","paper.pdf","Late_crossings.html","README.md",
                "VERIFY.md","verify/check_late.py","replay.py"}
    if set(files) != required:
        raise SystemExit("Incorrect inventory.")
    for f in sorted(files):
        if hashlib.sha256((base/f).read_bytes()).hexdigest()!=files[f]:
            raise SystemExit("Digest mismatch in "+f)
    print("Verified",len(files),"files")

def read(f):
    return (base/f).read_text(encoding="utf-8")

def close(shown,exact):
    # The guide stores rounded numbers; the checker's are exact fractions.
    return abs(F(shown)-exact)<=abs(exact)/10**12

def label(k):
    # The guide's name for a row of the dimension-eight example.
    if k=="axis": return "Axis"
    return "Half %d"%k if isinstance(k,int) else "Root %d\u2013%d"%k

def main():
    integrity()
    stream=io.StringIO()
    with contextlib.redirect_stdout(stream):
        checker=runpy.run_path(str(base/"verify"/"check_late.py"),run_name="__main__")
        rows=checker["eight"]()
    log=stream.getvalue().splitlines()
    if log!=EXPECTED+EXPECTED[:1]:
        raise ValueError("Unexpected result")
    for line in EXPECTED:
        print(line)

    # The four counts are those of Theorem 1.
    for line in EXPECTED:
        d,count=map(int,re.match(r"Dimension (\d+)\D.*?(\d+) (?:successive|consecutive) ",line).groups())
        h=d*(d+1)//2
        assert count==(h if d<20 else h+2*d-29)

    # The paper and the guide state the same bounds.
    tex,guide=read("paper.tex"),read("Late_crossings.html")
    assert tex.count(r"d\ge8 & h\le \meet_d\le h+2d-\min(d,14),")==1
    assert tex.count(r"d\ge20 & h+2d-29\le \meet_d\le h+2d-14 .")==1
    assert guide.count("low=d<=7?h-1:d<20?h:h+2*d-29, high=d<=7?h-1:h+2*d-Math.min(d,14);")==1

    # The guide plots the examples of the paper.
    charts=json.loads(re.search(r"^const charts=(.*);$",guide,re.M)[1])
    assert len(charts)==4
    eps=F(1,1000)
    intercepts=[k*eps for k in (2,3,4,5,6,8)]
    rates=[F(2)]
    for l in range(1,6):
        rates.append(rates[-1]-(intercepts[l]-intercepts[l-1])/l)   # formula (13), u_l = l
    three=charts[0]
    assert [n["u"] for n in three["nodes"]]==[1,2,3,4,5]
    assert len(three["data"])==6
    assert [s["name"] for s in three["data"]]==[label((i,j+1)) for i in (1,2,3) for j in (3,2,1) if j>=i]
    assert all(close(s["b"],b) and close(s["d"],r) for s,b,r in zip(three["data"],intercepts,rates))
    assert [s["sign"] for s in three["data"]]==[1,-1,1,-1,1,-1]
    shown=[]
    for view in charts[1:]:
        for s in view["data"]:
            if not shown or shown[-1]["name"]!=s["name"]:
                shown.append(s)
    nodes=[n for view in charts[1:] for n in view["nodes"]]
    assert len(shown)==len(rows)==37
    assert [n["number"] for n in nodes]==list(range(1,37))
    assert [s["name"] for s in shown]==[label(k) for k,_,_,_ in rows]
    # Every copy of a row is compared, also where two views share a row.
    exact={label(k):(b,r,sign) for k,b,r,sign in rows}
    for view in charts[1:]:
        for s in view["data"]:
            b,r,sign=exact[s["name"]]
            assert close(s["b"],b) and close(s["d"],r) and s["sign"]==sign
    stops=[(c-b)/(r-s) for (_,b,r,_),(_,c,s,_) in zip(rows,rows[1:])]
    assert all(close(n["u"],t) for n,t in zip(nodes,stops))
    print("Guide data agree with the examples in dimensions three and eight")
    print("PASS all four examples")

if __name__=="__main__":
    main()

import wave, array, math, sys
p=sys.argv[1]; w=wave.open(p); sr=w.getframerate(); a=array.array('h', w.readframes(w.getnframes()))
st=0.01
def db(t):
    seg=a[int(t*sr):int((t+st)*sr)]
    return 20*math.log10(math.sqrt(sum(x*x for x in seg)/max(1,len(seg)))/32768+1e-9) if seg else -99
for spec in sys.argv[2:]:
    t0,t1=map(float,spec.split(':')); out=[]; t=t0; run=None
    while t<t1:
        q=db(t)<-30
        if q and run is None: run=t
        if not q and run is not None:
            if t-run>=0.06: out.append(f"{run:.2f}-{t:.2f}")
            run=None
        t+=st
    if run is not None and t-run>=0.06: out.append(f"{run:.2f}-{t:.2f}")
    print(f"{spec}: {' '.join(out) or '(no dip)'}")

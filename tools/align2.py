import wave, array, math, sys, subprocess, os
p=sys.argv[1]; thr=-34; mind=0.08; target=2.2
w=wave.open(p); sr=w.getframerate(); a=array.array('h', w.readframes(w.getnframes())); T=len(a)/sr
st=0.01; n=int(T/st); db=[]
for i in range(n):
    seg=a[int(i*st*sr):int((i+1)*st*sr)]
    r=math.sqrt(sum(x*x for x in seg)/max(1,len(seg))); db.append(20*math.log10(r/32768+1e-9))
dips=[]; i=0
while i<n:
    if db[i]<thr:
        j=i
        while j<n and db[j]<thr: j+=1
        if (j-i)*st>=mind: dips.append(((i)*st,(j)*st))
        i=j
    else: i+=1
# choose boundaries: greedy, accumulate until >= target, prefer longer dips
cuts=[0.0]; last=0.0
for a0,b0 in dips:
    mid=(a0+b0)/2
    if mid-last>=target: cuts.append(mid); last=mid
if T-cuts[-1]<0.8: cuts[-1]=T
else: cuts.append(T)
probe=os.path.join(os.path.dirname(os.path.abspath(p)),"probe","a.wav")
for s,e in zip(cuts[:-1],cuts[1:]):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{s:.2f}','-to',f'{e:.2f}','-i',p,'-af','adelay=300,apad=pad_dur=0.6',probe])
    out=subprocess.run(['whisper-cli','-m',os.path.expanduser('~/.cache/whisper.cpp/ggml-small.bin'),'-l','vi','-f',probe,'-nt','-t','8','--prompt','affiliate, video, AI'],capture_output=True,text=True).stdout.replace('\n',' ').strip()
    print(f"{s:6.2f}-{e:6.2f}: {out}", flush=True)

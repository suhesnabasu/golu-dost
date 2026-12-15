import sys,numpy as np,soundfile as sf
def env(a,sr,hop=.01):
    h=int(hop*sr); e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); return np.convolve(e,np.ones(3)/3,'same')
if __name__=="__main__":
  for l in sys.argv[2:]:
    a,sr=sf.read(f"{sys.argv[1]}/{l}.wav"); e=env(a,sr); q=e<e.max()*.07
    s=[];i=0
    while i<len(q):
        if not q[i]:
            j=i
            while j<len(q) and not q[j]: j+=1
            s.append((round(i*.01,2),round(j*.01,2))); i=j
        else: i+=1
    print(l,len(a)/sr, s); print('   ',''.join('▁▂▃▄▅▆▇█'[min(7,int(v/e.max()*8))] for v in e[::3]))

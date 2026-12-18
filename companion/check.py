"""Portable checks for the survey replay, conditional scores and distance matching."""
from pathlib import Path
import math, sys, subprocess, csv, json, hashlib, itertools, collections
if not __debug__: raise RuntimeError('Run with assertions enabled')
d=Path(__file__).resolve().parent
def check(a,b,tol=1e-10):
 if abs(a-b)>tol or not (math.isfinite(a) and math.isfinite(b)):raise ValueError((a,b))
def read(n):
 with (d/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f))
def key(r):
 return tuple(r[i] for i in ('country','learner','removed','target','pct'))
if (d/'checksums.txt').exists():
 for s in (d/'checksums.txt').read_text().splitlines():
  h,p=s.split('  ');assert hashlib.sha256((d/p).read_bytes()).hexdigest()==h,p
expected=json.loads((d/'expected.json').read_text(encoding='utf-8-sig'))
result=json.loads(subprocess.check_output([sys.executable,'-I','-S',str(d/'window.py')]))
assert set(result)==set(expected)
for k in result:check(result[k],expected[k])
print('Five synthetic sites: 120 permutations passed',result)
# Identical nondegenerate margins, all label/prediction configurations, all transpositions
count=0
for n in range(2,9):
 seq=list(itertools.product([0,1],repeat=n))
 for y in seq:
  e=sum(y)/n
  if not 0<e<1:continue
  def r(p):return 1-sum(a!=b for a,b in zip(y,p))/(n*2*e*(1-e))
  for v in seq:
   if sum(v)!=sum(y):continue
   base=r(v)
   for i,j in itertools.combinations(range(n),2):
    p=list(v);p[i],p[j]=p[j],p[i]
    check(abs(r(p)-base),1/(n*e*(1-e)) if v[i]!=v[j] and y[i]!=y[j] else 0)
    count+=1
print('Binary exchanges checked',count)
h=collections.defaultdict(dict)
for a in read('paired_histogram'):h[key(a)][int(a['delta'])]=int(a['count'])
v={(key(r),r['rule']):r for r in read('visits')}
pairs=read('paired');assert len(h)==len(pairs)==612 and len(v)==1224
omit=collections.defaultdict(list)
for r in pairs:
 k=key(r);f=h[k];n=sum(f.values());check(n,int(r['draws']))
 mean=sum(x*z for x,z in f.items())/n
 se=math.sqrt(math.fsum((x-mean)**2*z for x,z in f.items())/(n*(n-1)))
 check(mean,float(r['gap']));check(se,float(r['se']))
 B=int(r['B']);check(100*mean/B,float(r['pp']));check(100*se/B,float(r['sepp']))
 for tag,rule in [('P','pooled'),('Q','quota')]:
  w=v[k,rule];check(B,int(w['B']));check(n,int(w['draws']))
  check(float(r[tag]),float(w['FR'])-float(w['perm']))
 check(mean,float(r['P'])-float(r['Q']))
 if k[2]!='all':omit[k[:2]+k[3:]].append(100*mean/B)
summary=read('paired_summary');assert len(summary)==72
for z in summary:
 k=key(z);a=omit[k[:2]+k[3:]]
 assert len(a)==(5 if k[0]=='AU' else 10)
 check(min(a),float(z['minPP']));check(max(a),float(z['maxPP']))
 if k[:2]==('AU','GB') and k[3:]==('S','10'):print('AU S GB 10% paired hits, MCSE, pp and omission bounds',*[z[i] for i in ('gap','se','pp','minPP','maxPP')])
for z in read('overlap'):
 B=int(z['B'])
 for pair in ['F_R','F_FR','F_D','R_FR','R_D','FR_D']:
  m=int(z[pair+'_n']);assert 0<=int(z[pair+'_target'])<=m<=B
  check(m/(2*B-m),float(z[pair+'_J']))
print('All paired contrasts, paired errors, omission ranges and list arithmetic passed')
ws=read('E2_windows');tot=read('E2')
for r in ws:
 check(float(r['T'])+float(r['W']),float(r['H']))
 check(float(r['G']),float(r['like'])+float(r['Q'])+float(r['H']))
 check(sum(float(r[t]) for t in ['opposite','same','near']),float(r['unMass']))
for r in tot:
 k=['country','learner','factor']
 a=[u for u in ws if all(r[t]==u[t] for t in k) and u['component']!=r['removed']]
 allw=[u for u in a if u['comb']=='all'];cnt=collections.Counter(u['state'] for u in allw)
 def mass(u):return 1/(len(cnt)*cnt[u['state']])
 if r['removed']=='all':
  for u in allw:check(mass(u),float(u['weight']))
 for t in 'G T U Q W H like unlike same near opposite unMass likeMass upW'.split():
  check(math.fsum(mass(u)*float(u[t]) for u in allw),float(r[t]))
 check(100*math.fsum(mass(u)*float(u['cellOpp']) for u in a if u['comb'] in ['IM','IS','MS'])/float(r['unMass']),float(r['stratumcellOpp']))
for z in read('optical'):
 a=[u for u in read('optical_window') if (u['country'],u['learner'])==(z['country'],z['learner'])]
 for t in ['Q','T','G','W']:check(math.fsum(float(u['weight'])*float(u[t]) for u in a),float(z[t]))
for z in read('fig7'):
 p={u['source']:[float(u[k]) for k in 'IMS'] for u in read('fig7_inputs') if u['row']==z['row']}
 a,b=['IMS'.index(k) for k in z['labels']]
 m=lambda u:p[u][a]+p[u][b]
 ell=lambda u:math.log(p[u][a]/p[u][b])
 T=(ell('ii')-ell('jj')-ell('ij')+ell('ji'))/2
 Q=math.log(m('ii')*m('jj')/(m('ij')*m('ji')))
 G=math.log(p['ii'][a]*p['jj'][b]/(p['ij'][a]*p['ji'][b]))
 for tag,x in zip('GTQW',[G,T,Q,G-T-Q]):check(float(z[tag]),x)
for z in read('balance'):
 a=[u for u in read('thermal_bins') if u['country']==z['country']]
 for t in ('R_before','C_before','R_after','C_after'):check(sum(float(u[t]) for u in a),1)
 for p,t in [('before','tv0'),('after','tv1')]:check(.5*sum(abs(float(u['R_'+p])-float(u['C_'+p])) for u in a),float(z[t]))
print('E2 weights and contributions, Figure 7, optical Q and E3 bin balance passed')
for a in read('acquisition'):
 u=[t for t in ws if t['comb']=='all' and float(t['factor'])==1 and all(a[k]==t[k] for k in ('country','learner','component'))]
 check(len(u),float(a['windows']))
 check(sum(float(t['weight']) for t in u),float(a['weight']))
 for k in ('unMass','opposite'):check(math.fsum(float(t['weight'])*float(t[k]) for t in u),float(a[k]))
replay=read('replay')
assert len(replay)==144
for r in replay:
 w=v[key(r),r['rule']]
 for k in ('B','F','R','FR','D','random','draws','perm','gain','pp','mcse','Jaccard','p025','p975'):
  check(float(r[k]),float(w[k]))
gb=[z for z in replay if z['learner']=='GB']
assert len(gb)==48
print('LightGBM wins over both single modalities, also random, also random and D')
print([sum(float(z['FR'])>max(float(z[k]) for k in keys) for z in gb) for keys in [('F','R'),('F','R','random'),('F','R','random','D')]])
print('PASS')

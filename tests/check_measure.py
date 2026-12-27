from pathlib import Path
import tempfile,subprocess,sys,csv,hashlib
import pcbnew as p
tool=Path(__file__).resolve().parents[1] / 'skills/pcb-layout/scripts/measure.py'
with tempfile.TemporaryDirectory() as t:
 d=Path(t)
 for name,length in [('old',10),('new',15)]:
  board=p.BOARD()
  n=p.NETINFO_ITEM(board,'/test/SIGNAL');board.Add(n)
  track=p.PCB_TRACK(board);track.SetStart(p.VECTOR2I_MM(1,1));track.SetEnd(p.VECTOR2I_MM(1+length,1));track.SetWidth(p.FromMM(.3));track.SetLayer(p.F_Cu);track.SetNet(n);board.Add(track)
  if name=='new':
   v=p.PCB_VIA(board);v.SetPosition(track.GetEnd());v.SetWidth(p.FromMM(.7));v.SetDrill(p.FromMM(.35));v.SetNet(n);board.Add(v)
  p.SaveBoard(str(d/(name+'.kicad_pcb')),board)
 def hashes():return [hashlib.sha256(f.read_bytes()).digest() for f in sorted(d.glob('*.kicad_pcb'))]
 before=hashes()
 for compare in [True,False]:
  out=d/('both.csv' if compare else 'one.csv')
  cmd=[sys.executable,str(tool),'new.kicad_pcb','--out',out.name]+(['--before','old.kicad_pcb'] if compare else [])
  subprocess.run(cmd,cwd=d,check=True,stderr=subprocess.DEVNULL)
  data=out.read_bytes()
  row=list(csv.DictReader(data.decode('utf-8-sig').splitlines(),delimiter=';'))[0]
  print(row)
  assert row['net']=='/test/SIGNAL' and float(row['mm'])==15 and row['vias']=='1'
  assert (row['delta_mm'],row['delta_vias']) == (('5.0','1') if compare else ('',''))
  assert subprocess.run(cmd,cwd=d,stderr=subprocess.DEVNULL).returncode and out.read_bytes()==data
 assert before==hashes()
 print('PASS')

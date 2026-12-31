import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1',1.6),('2',3.2),('3',6),('4',7.8),('5',9.4),('6',12),('7a',13.5),('7b',14.2),('8',15.9),('9',18.3),('10a',19.6),('10b',20.4),('10c',21.8),('11a',25.2),('11b',26.5),('12',29.6),('13a',31),('13b',31.9),('13c',32.7),('14a',33.9),('14b',35.5),('15',39.3),('16',42),('17',44.3),('18',47.4),('19',52.05),('20a',53.6),('20b',54.55),('21a',58),('21b',59.7),('22',61.8),('23a',63.6),('23b',67),('24a',69.6),('24b',70.9),('24c',71.9),('24d',72.9),('25',74.8),('26',77.8),('27',80.6),('28',84.9),('29',86.9),('30a',89.5),('30b',91),('31',92.6),('32a',94.2),('32b',95.7),('33a',98.6),('33b',101),('34',103),('35a',104.9),('35b',107),('36',110.3),('37',113.9),('38',116.3),('39a',118.2),('39b',120.3),('40',126.8),('41',130),('42a',131.6),('42b',134.9),('43',136.7),('44a',138.4),('44b',139.6),('45a',142.6),('45b',145.1),('46',147.2),('47',152.4)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/op2'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames',exist_ok=True)
for o in glob.glob('../frames/op-p2-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/op-p2-frames-{n}.jpg',quality=90)
print(n,len(F))

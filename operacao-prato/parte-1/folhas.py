import subprocess,os,glob,shutil
from PIL import Image,ImageDraw,ImageFont
F=[('1',1.6),('2',4.8),('3',7.3),('4a',9.2),('4b',10.3),('5',12.7),('6a',14.5),('6b',16.4),('6c',19.2),
('7a',22.4),('7b',24.7),('8',27.3),('9',30.9),('10',35.6),('11a',39.6),('11b',42.2),('12',48.7),('13a',51.2),
('13b',53.4),('13c',56.8),('14',60.6),('15a',64.05),('15b',64.75),('15c',65.5),('15d',68.1),('16a',69.5),('16b',71.2),
('17a',73.3),('17b',75.2),('18',81.2),('19a',86.1),('19b',87.3),('20',88.8),('21',93.3),('22',97),('23a',101.2),
('23b',102.7),('23c',105.4),('24',112.0),('25',118.2),('26',121.55),('27',124.4),('28',127.6),('29',130.4),('30',135.5),
('31',142.3),('32a',146.0),('32b',148.0),('33',149.7),('34',152.9),('35a',156.6),('35b',158.9),('36a',160.9),('36b',164.4),
('36c',167.2),('36d',169.1),('37',171.4),('38',177.0)]
d='fr';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
r=subprocess.run(['node','shot4.js','/tmp/claude-0/s/691884781064/scratchpad/hf/op1',os.path.abspath(d)]+[str(t) for _,t in F],cwd='../hf',capture_output=True,text=True);print(r.stdout[-500:],r.stderr[-300:])
import re
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853
for old in glob.glob('../frames/op-p1-*'):os.remove(old)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/op-p1-frames-{n}.jpg',quality=90)
print(n)

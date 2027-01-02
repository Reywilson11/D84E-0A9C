import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1', 1.32), ('2', 5.46), ('3', 7.12), ('4a', 8.05), ('4b', 9.13), ('5', 12.43), ('6', 14.38), ('7a', 16.01), ('7b', 18.11), ('8', 22.95), ('9a', 24.3), ('9b', 25.79), ('10', 29.55), ('11', 33.71), ('12', 37.51), ('13', 43.17), ('14a', 44.68), ('14b', 46.06), ('15', 49.43), ('16', 54.2), ('17', 57.23), ('18', 59.31), ('19', 61.52), ('20a', 65.34), ('20b', 68.32), ('21', 73.61), ('22', 77.12), ('23', 82.77), ('24', 86.67), ('25', 92.12), ('26a', 93.74), ('26b', 96.71), ('27a', 99.26), ('27b', 100.91), ('27c', 103.36), ('28a', 104.72), ('28b', 109.36), ('28c', 112.83)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/sp2'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames2',exist_ok=True)
for o in glob.glob('../frames2/esp2-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames2/esp2-frames-{n}.jpg',quality=90)
print(n,len(F))

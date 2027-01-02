import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1', 1.1), ('2', 2.9), ('3', 7.6), ('4', 9.9), ('5', 12), ('6', 16.6), ('7', 19.0), ('8', 22.6), ('9', 25), ('10a', 27.2), ('10b', 30), ('11', 32.6), ('12', 35), ('13a', 36.9), ('13b', 38.5), ('14a', 41), ('14b', 44.9), ('15a', 46.7), ('15b', 49.6), ('16a', 51.6), ('16b', 53.6), ('17', 57.5), ('18a', 58.9), ('18b', 61.3), ('19', 64.2), ('20a', 66.7), ('20b', 68.2), ('21', 71), ('22a', 73), ('22b', 76.3), ('23a', 77.6), ('23b', 78.1), ('23c', 79.0), ('23d', 79.85), ('23e', 80.9), ('23f', 82.8), ('24a', 86.6), ('24b', 89.75), ('25', 91), ('26a', 95.0), ('26b', 98), ('27a', 102.0), ('27b', 104.25), ('28a', 106.6), ('28b', 109.8), ('28c', 113.2), ('28d', 115.9)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/sp3'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames2',exist_ok=True)
for o in glob.glob('../frames2/esp3-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames2/esp3-frames-{n}.jpg',quality=90)
print(n,len(F))

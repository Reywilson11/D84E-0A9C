import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1', 2.9), ('2a', 5.0), ('2b', 6.05), ('3', 7.1), ('4', 10.2), ('5a', 11.35), ('5b', 12.5), ('6', 14.7), ('7', 16.3), ('8', 18.4), ('9a', 20.5), ('9b', 23.0), ('10', 26.5), ('11a', 28.9), ('11b', 31.2), ('12', 32.8), ('13a', 34.0), ('13b', 34.7), ('14', 39.0), ('15', 44.6), ('16a', 47.5), ('16b', 50.8), ('17a', 52.9), ('17b', 55.8), ('18a', 58.2), ('18b', 59.9), ('19a', 61.6), ('19b', 63.4), ('19c', 68.0), ('20a', 71.6), ('20b', 74.0), ('21a', 75.9), ('21b', 79.3), ('22a', 81.3), ('22b', 83.0), ('23a', 86.0), ('23b', 88.9), ('24a', 92.4), ('24b', 94.5), ('24c', 96.85), ('25', 99.2), ('26a', 101.0), ('26b', 104.0), ('27a', 107.4), ('27b', 110.7), ('27c', 112.3), ('28a', 114.7), ('28b', 118.8)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/op5'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames',exist_ok=True)
for o in glob.glob('../frames/op-p5-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/op-p5-frames-{n}.jpg',quality=90)
print(n,len(F))

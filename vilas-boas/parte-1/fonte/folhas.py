import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1a', 1), ('1b', 2.5), ('2', 4.6), ('3a', 6), ('3b', 8.6), ('4a', 9.7), ('4b', 11.9), ('5', 13.6), ('6', 18), ('7', 20.4), ('8', 23.6), ('9', 28.6), ('10a', 31.2), ('10b', 33.8), ('11a', 36.9), ('11b', 39.1), ('12', 40.8), ('13', 44), ('14', 46.8), ('15a', 49.6), ('15b', 52.7), ('16a', 54.3), ('16b', 56.3), ('17', 58.8), ('18', 64.9), ('19a', 66.9), ('19b', 68.9), ('20a', 71), ('20b', 73.8), ('21a', 76.5), ('21b', 77.9), ('22', 80), ('23a', 83.3), ('23b', 84.8), ('24a', 86.7), ('24b', 88.5), ('25a', 89.7), ('25b', 90.7), ('25c', 91.2), ('25d', 92.6), ('26a', 95.5), ('26b', 97.1), ('26c', 99.4), ('27a', 102.7), ('27b', 105.4)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/vb1'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames2',exist_ok=True)
for o in glob.glob('../frames2/parte-1-frames-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames2/parte-1-frames-{n}.jpg',quality=90)
print(n,len(F))

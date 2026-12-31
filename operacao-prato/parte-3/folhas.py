import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1', 1.6), ('2', 4.2), ('3', 8.6), ('4', 10.6), ('5', 12.2), ('6a', 14.4), ('6b', 16.1), ('7', 18.0), ('8a', 20.2), ('8b', 23.6), ('9a', 26.3), ('9b', 28.0), ('10a', 29.1), ('10b', 30.4), ('10c', 32.8), ('11', 36.5), ('12a', 39.2), ('12b', 41.6), ('13a', 43.0), ('13b', 44.2), ('14a', 46.0), ('14b', 48.3), ('15', 51.4), ('16a', 53.9), ('16b', 56.5), ('17a', 58.0), ('17b', 59.3), ('17c', 61.4), ('18a', 63.0), ('18b', 64.6), ('19a', 66.0), ('19b', 69.0), ('20', 71.2), ('21a', 72.4), ('21b', 75.4), ('22a', 78.0), ('22b', 81.0), ('23a', 83.0), ('23b', 85.0), ('24a', 86.35), ('24b', 87.3), ('25a', 92.2), ('25b', 93.2), ('25c', 94.7), ('26a', 96.2), ('26b', 100.0), ('27a', 102.2), ('27b', 105.4), ('28a', 107.0), ('28b', 108.8), ('29a', 111.4), ('29b', 114.6), ('30a', 116.4), ('30b', 118.8), ('30c', 122.6), ('31a', 124.0), ('31b', 125.0), ('32a', 126.0), ('32b', 127.4), ('33a', 130.0), ('33b', 131.2), ('33c', 133.4)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/op3'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames',exist_ok=True)
for o in glob.glob('../frames/op-p3-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/op-p3-frames-{n}.jpg',quality=90)
print(n,len(F))

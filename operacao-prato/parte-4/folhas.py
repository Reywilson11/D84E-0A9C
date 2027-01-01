import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1', 1.0), ('2', 3.4), ('3', 6.8), ('4', 8.7), ('5', 10.5), ('6a', 11.9), ('6b', 13.1), ('7', 15.5), ('8', 17.4), ('9a', 19.3), ('9b', 21.4), ('10a', 23.3), ('10b', 25.5), ('11a', 27.3), ('11b', 29.7), ('11c', 33.1), ('12a', 34.8), ('12b', 36.2), ('13a', 37.6), ('13b', 39.6), ('14a', 43.3), ('14b', 45.2), ('15a', 46.4), ('15b', 49.5), ('16a', 54.8), ('16b', 57.5), ('17a', 60.5), ('17b', 64.2), ('18a', 66.3), ('18b', 68.9), ('19a', 70.45), ('19b', 73.3), ('19c', 74.8), ('19d', 77.0), ('20a', 79.0), ('20b', 82.9), ('20c', 85.3), ('21a', 88.9), ('21b', 92.0), ('22', 95.6), ('23', 98.9), ('24a', 100.3), ('24b', 103.1), ('25a', 105.0), ('25b', 106.9), ('25c', 107.6), ('26a', 108.8), ('26b', 109.9), ('26c', 111.1), ('27a', 115.1), ('27b', 117.3), ('28a', 118.5), ('28b', 120.9), ('29', 122.6), ('30a', 125.1), ('30b', 127.0), ('30c', 129.1)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/op4'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames',exist_ok=True)
for o in glob.glob('../frames/op-p4-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/op-p4-frames-{n}.jpg',quality=90)
print(n,len(F))

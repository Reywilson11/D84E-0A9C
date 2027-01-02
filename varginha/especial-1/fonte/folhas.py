import subprocess,os,glob,shutil,re
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
F=[('1a', 1.2), ('1b', 3.9), ('2', 5.3), ('3a', 6.9), ('3b', 7.75), ('4a', 8.5), ('4b', 10.4), ('5', 12.2), ('6', 14.8), ('7a', 18.4), ('7b', 19.5), ('8', 22.9), ('9', 26.0), ('10', 29.9), ('11a', 31.6), ('11b', 32.95), ('12a', 34.8), ('12b', 36.9), ('13a', 38.2), ('13b', 40.1), ('14', 41.45), ('15a', 43.8), ('15b', 47.5), ('16', 50.2), ('17a', 52.0), ('17b', 54.2), ('18a', 56.2), ('18b', 58.15), ('19', 62.4), ('20a', 64.5), ('20b', 65.8), ('21', 68.4), ('22', 70.9), ('23a', 74.5), ('23b', 76.75), ('24a', 78.9), ('24b', 80.3), ('24c', 81.8), ('25', 84.9), ('26a', 86.7), ('26b', 88.9), ('27a', 92.4), ('27b', 95.0), ('28a', 96.6), ('28b', 98.3), ('28c', 100.0), ('28d', 101.9), ('28e', 104.5), ('28f', 105.55)]
d=os.path.abspath('fr');shutil.rmtree(d,ignore_errors=True);H_='../hf'
def go(k):
    q=f'{d}/{k}';os.makedirs(q);s=F[k::3];r=subprocess.run(['node','shot4.js',os.path.abspath('../hf/sp1'),q]+[str(t) for _,t in s],cwd=H_,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-200:])
    for i in range(len(s)):os.rename(f'{q}/{i:03d}.jpg',f'{d}/{k+i*3:03d}.jpg')
with X(3) as e:list(e.map(go,range(3)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',46);W,H=480,853;os.makedirs('../frames',exist_ok=True)
for o in glob.glob('../frames/esp1-*'):os.remove(o)
n=0
for s in range(0,len(F),9):
    c=F[s:s+9];rows=(len(c)+2)//3;im=Image.new('RGB',(W*3+24,rows*(H+8)-8),'#0b1015')
    for i,(l,t) in enumerate(c):
        a=Image.open(f'{d}/{s+i:03d}.jpg').resize((W,H),Image.LANCZOS);dr=ImageDraw.Draw(a);w=dr.textlength(l,font=ft)
        dr.rounded_rectangle((10,10,34+w,82),14,fill='#e8a13a');dr.text((22,8),l,font=ft,fill='#0b1518');im.paste(a,((i%3)*(W+12),(i//3)*(H+8)))
    n+=1;im.save(f'../frames/esp1-frames-{n}.jpg',quality=90)
print(n,len(F))

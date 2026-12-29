const W=1080,H=1920,G=document.getElementById('c').getContext('2d');let g=G,T=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const p=(t,a,b)=>cl((t-a)/(b-a)),eo=k=>1-Math.pow(1-k,3),eio=k=>k*k*(3-2*k);
const back=k=>{const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const R=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const C={ink:'#0b1518',sky0:'#16292d',sky1:'#3f6362',sky2:'#a9a578',far:'#24403f',mid:'#1a302f',near:'#0f1f20',cream:'#f3e7c9',ocre:'#e8a13a',red:'#ff2e1f',wall:'#7d7a63',skin:'#6d3f24'};
function rect(x,y,w,h,c,r=0){g.fillStyle=c;g.beginPath();r?g.roundRect(x,y,w,h,r):g.rect(x,y,w,h);g.fill()}
function circ(x,y,r,c){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
function ell(x,y,a,b,c,rot=0){g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,rot,0,7);g.fill()}
function limb(pts,w,c){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(...pts[0]);if(pts.length==3)g.quadraticCurveTo(...pts[1],...pts[2]);else g.lineTo(...pts[1]);g.stroke()}
function at(x,y,s,f,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()}
function txt(s,x,y,z,c,o={}){g.font=`${z}px "${o.f||'Anton'}"`;g.textAlign=o.a||'center';g.textBaseline='middle';if(o.k){g.strokeStyle=o.kc||C.ink;g.lineWidth=o.k;g.lineJoin='round';g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y)}
function sky(a,b,c,h=1300){const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,a);q.addColorStop(.6,b);q.addColorStop(1,c);g.fillStyle=q;g.fillRect(-300,-300,W+600,H+600)}
function cloud(x,y,s,c){for(let i=0;i<7;i++)ell(x+(i-3)*85*s,y+Math.sin(i*2.1)*26*s,(95+R(i+x|0)*0+20*Math.sin(i))*s,(52+18*Math.cos(i*1.7))*s,c)}
function clouds(t,d){for(let i=0;i<7;i++)cloud(((i*263+t*(9+i*2))%1700)-300,110+i*72,1.25+.2*(i%3),i%2?`rgba(12,26,30,${d})`:`rgba(28,50,54,${d})`)}
function grass(y,h,n,c,t,o=0,sw=1){g.fillStyle=c;g.fillRect(-300,y,W+600,H-y+300);for(let i=0;i<n;i++){let x=-250+((i/n*1600+R(i+n)*30-o)%1600+1600)%1600,k=h*(.5+R(i*3+n)*.7),s=(Math.sin(t*1.8+x*.012)*.22+R(i)*.3-.15)*k*sw;g.beginPath();g.moveTo(x-9,y+6);g.quadraticCurveTo(x,y-k*.5,x+s,y-k);g.quadraticCurveTo(x+7,y-k*.4,x+11,y+6);g.fill()}}
function rain(t,n,a){g.strokeStyle=`rgba(200,225,215,${a})`;g.lineWidth=3;g.beginPath();for(let i=0;i<n;i++){let v=1700+R(i)*900,y=(R(i+9)*2100+t*v)%2100-100,x=(R(i+77)*1300-y*.12)+60;g.moveTo(x,y);g.lineTo(x-9,y+75)}g.stroke()}
function vig(a){const q=g.createRadialGradient(540,860,420,540,900,1250);q.addColorStop(0,'rgba(4,9,11,0)');q.addColorStop(1,`rgba(4,9,11,${a})`);g.fillStyle=q;g.fillRect(0,0,W,H)}
function glow(x,y,r,c,a){g.save();g.globalAlpha=a;g.globalCompositeOperation='lighter';const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
// ---- personagens (feet at 0,0, height ~430)
const L={hair:'#1d1413',skin:'#8a5636',top:'#d9573a',bot:'#2f4a63',st:0},V={hair:'#2b1812',skin:'#9c6440',top:'#efb84a',bot:'#4a3550',st:1},K={hair:'#120d0d',skin:'#74452b',top:'#4fa79a',bot:'#c9b58a',st:2},M={hair:'#4a4340',skin:'#8a5636',top:'#8c4a5e',bot:'#5b2f42',st:3};
function head(q,o){const lx=(o.look||0)*13,b=o.blink?.12:1;
 if(q.st==0){ell(-22,12,60,82,q.hair)}if(q.st==1){circ(-46,-46,34,q.hair);}if(q.st==2){for(let i=0;i<9;i++)circ(Math.cos(i*.5+2.6)*56,Math.sin(i*.5+2.6)*56-6,28,q.hair)}if(q.st==3){circ(-6,-66,28,q.hair)}
 rect(-15,30,30,42,q.skin);ell(0,0,50,56,q.skin);
 g.fillStyle=q.hair;g.beginPath();g.ellipse(0,-14,54,48,0,Math.PI*.98,Math.PI*2.02);g.quadraticCurveTo(24,-30,-4,-28);g.quadraticCurveTo(-40,-26,-53,-4);g.fill();
 if(o.scared){for(const s of[-1,1]){ell(s*19+lx,2,14,17,'#fff');circ(s*19+lx*1.5,3,5.5,'#111');limb([[s*30+lx,-25],[s*10+lx,-31]],5,q.hair)}ell(lx,34,9,12,'#3a1515')}
 else{for(const s of[-1,1])ell(s*18+lx,2,5.5,7.5*b,'#17100e');limb([[-10+lx,26],[lx,o.sad?22:32],[10+lx,26]],4,'#4a2418')}}
function person(x,y,s,q,o={}){at(x,y,s,()=>{const w=o.w||0,a=o.ph||0,sw=Math.sin(a)*w,bob=-Math.abs(Math.cos(a))*9*w;g.scale(o.dir||1,1);
 ell(0,4,75,13,'rgba(0,0,0,.3)');
 for(const k of[-1,1]){const f=sw*k*58,l=Math.max(0,Math.cos(a)*k)*26*w;limb([[k*12,-165+bob],[k*12+f*.4+12*w,-85],[k*15+f,-10-l]],34,k<0?shade(q.bot,.72):q.bot);ell(k*15+f+10,-6-l,25,12,'#191513')}
 const arm=(k)=>{let h=o.hands?[k*34,-352+bob]:[k*50-sw*k*52,-172+bob],e=o.hands?[k*86,-250]:[k*62-sw*k*14,-225+bob];limb([[k*38,-292+bob],e,h],23,k<0?shade(q.top,.75):q.top);circ(h[0],h[1],13,q.skin)};
 arm(-1);g.fillStyle=q.top;g.beginPath();g.moveTo(-46,-300+bob);g.quadraticCurveTo(0,-322+bob,46,-300+bob);g.lineTo(q.st==3?64:42,(q.st==3?-95:-152)+bob);g.lineTo(q.st==3?-64:-42,(q.st==3?-95:-152)+bob);g.fill();
 if(!o.hands)arm(1);at(0,-368+bob,1,()=>head(q,o),(o.tilt||0));if(o.hands)arm(1)})}
function shade(h,k){const n=parseInt(h.slice(1),16);return`rgb(${(n>>16)*k|0},${(n>>8&255)*k|0},${(n&255)*k|0})`}
function creature(x,y,s,t,o={}){at(x,y,s,()=>{const br=Math.sin(t*2.2)*3,D=o.dark||0,m=k=>`rgb(${lerp(k[0],8,D)|0},${lerp(k[1],16,D)|0},${lerp(k[2],17,D)|0})`,a=m([82,45,27]),b=m([122,71,40]),d=m([52,28,19]);
 ell(0,6,210,24,'rgba(0,0,0,.45)');
 for(const k of[-1,1]){limb([[k*45,-60],[k*170,-215],[k*105,0]],38,d);ell(k*118,-2,52,17,d)}
 ell(0,-120+br,82,115,a);ell(-18,-140+br,42,78,b);
 for(const k of[-1,1]){limb([[k*62,-190+br],[k*150,-95],[k*46,-16]],25,a);for(let i=-1;i<2;i++)limb([[k*46,-16],[k*46+i*13,16]],9,a)}
 at(0,-285+br,1,()=>{for(const k of[-1,0,1]){ell(k*62,-108+Math.abs(k)*24,27,46,d,k*.42);ell(k*62-5,-112+Math.abs(k)*24,16,36,b,k*.42)}
  g.fillStyle=a;g.beginPath();g.moveTo(-118,-28);g.bezierCurveTo(-124,-130,124,-130,118,-28);g.bezierCurveTo(112,50,48,104,0,106);g.bezierCurveTo(-48,104,-112,50,-118,-28);g.fill();
  ell(-32,-58,62,34,b,-.25);
  if(o.sheen!=null){g.save();g.beginPath();g.ellipse(0,-20,116,110,0,0,7);g.clip();g.globalAlpha=.55;g.rotate(.4);rect(-220+o.sheen*440,-200,34,400,'#ffe3b5');rect(-170+o.sheen*440,-200,12,400,'#ffe3b5');g.restore()}
  const e=o.eyes??1;for(const k of[-1,1]){ell(k*50,8,41,34,m([24,10,8]),k*-.28);if(e>0){ell(k*50,8,35,29*e,'#d3150c',k*-.28);ell(k*50,8,23,19*e,C.red,k*-.28);circ(k*50-9,8-8*e,6*e,'#ffd9cf')}}
  limb([[-16,72],[0,68],[16,72]],4,d);if(e>0){glow(-50,8,150,'rgba(255,40,20,.8)',.55*e);glow(50,8,150,'rgba(255,40,20,.8)',.55*e)}})})}
function wall(y,h,o=0){rect(-300,y,1700,h,C.wall);g.fillStyle='rgba(20,30,28,.22)';for(let r=0;r<h/46;r++)for(let i=0;i<16;i++)if(R(r*31+i)>.45)g.fillRect(-300+i*112+(r%2)*56-o%112,y+r*46+3,104,40);rect(-300,y-16,1700,20,'#5b5a49');g.fillStyle='rgba(15,28,28,.35)';g.fillRect(-300,y+h*.55,1700,h*.45);
 for(let i=0;i<9;i++)ell(-200+i*180-o*.0,y+18,60,14+R(i)*46,'rgba(30,60,45,.5)')}
function house(x,y,w,h,c,rf,lit){rect(x,y-h,w,h,c);g.fillStyle=rf;g.beginPath();g.moveTo(x-24,y-h+4);g.lineTo(x+w*.5,y-h-95);g.lineTo(x+w+24,y-h+4);g.fill();rect(x+w*.12,y-h*.68,w*.26,h*.32,lit?'#ffce6b':'#24393b',4);rect(x+w*.58,y-h*.62,w*.24,h*.62,'#3c2a24',4);rect(x+w*.25-3,y-h*.68,6,h*.32,c)}
function city(t,on){for(let i=0;i<34;i++){const x=(i%9)*150-90+(i/9|0)*46,y=760+(i/9|0)*150+R(i)*30,l=p(t,on+i*.05,on+i*.05+.12);house(x,y+90,112,86,shade(['#5d6f63','#6d5e4c','#4d6163'][i%3],.75),'#20302f',l>.5);if(l>.5)glow(x+30,y+50,100,'rgba(255,190,80,.5)',.45)}}
function hills(o,c1=C.far,c2=C.mid,y=1000){for(const[j,c]of[[0,c1],[1,c2]]){g.fillStyle=c;g.beginPath();g.moveTo(-300,H);for(let x=-300;x<=1400;x+=20)g.lineTo(x,y+j*75+Math.sin((x+o*(1+j))*.0052+j*2)*75+Math.sin((x+o)*.013)*22);g.lineTo(1400,H);g.fill()}}
function bubble(x,y,w,s,k,sz=52){if(k<=0)return;at(x,y,back(k),()=>{rect(-w/2,-58,w,116,C.cream,36);g.fillStyle=C.cream;g.beginPath();g.moveTo(-22,50);g.lineTo(-52,102);g.lineTo(26,50);g.fill();txt(s,0,3,sz,C.ink)})}
function tag(s,x,y,k,c){if(k<=0)return;at(x,y,back(k),()=>{g.font='54px Anton';const w=g.measureText(s).width+52;rect(-w/2,-44,w,88,c,12);txt(s,0,4,54,C.ink);})}
function cam(cx,cy,z,f,sh=0,t=0){g.save();g.translate(540+Math.sin(t*71)*sh,960+Math.cos(t*83)*sh);g.scale(z,z);g.translate(-cx,-cy);f();g.restore()}
const BR=[[-60.2,5.2],[-51.6,4.2],[-50,0],[-44.3,-2.6],[-40,-2.9],[-35.3,-5.2],[-34.8,-7.5],[-37,-11],[-39,-13.5],[-39.2,-17.8],[-41,-22],[-44.7,-23.2],[-48.5,-26],[-48.8,-28.5],[-52,-32.5],[-53.4,-33.7],[-57.6,-30.2],[-53.8,-27.2],[-54.6,-25.6],[-54.3,-24],[-57.8,-22.1],[-58,-19.8],[-57.6,-18],[-60.2,-16.3],[-60.4,-13.8],[-65.3,-11],[-65.4,-9.7],[-70.6,-11],[-73.9,-7.4],[-73,-5],[-69.9,-4.3],[-69.4,-1],[-69.8,1.7],[-67,1.2],[-64,2],[-64.5,4.1]];
const geo=(o,a)=>[540+(o+54)*22.5,800-(a+14)*22.5];
// ---- cenas
// ===== personagens v2 =====
const LI={n:'LILIANE',skin:'#8f5b3a',sh:'#74452b',hair:'#1c1210',top:'#d9573a',top2:'#f3e7c9',bot:'#34577a',st:0,h:1,co:'#f08a6d'},
VA={n:'VALQUÍRIA',skin:'#9c6643',sh:'#7e4d30',hair:'#2a1711',top:'#efb84a',top2:'#c9822b',bot:'#6b4a78',st:1,h:.9,co:'#f6cc6c'},
KA={n:'KÁTIA',skin:'#75472d',sh:'#5a3420',hair:'#120c0c',top:'#4fa79a',top2:'#2f7a70',bot:'#c9b58a',st:2,h:1.08,co:'#86d3c7'},
MA={n:'MÃE',skin:'#8a5838',sh:'#6f4229',hair:'#3a2f2c',top:'#8c4a5e',top2:'#f0dcc0',bot:'#5b2f42',st:3,h:1.07,co:'#d99ab0'};
function face(q,o){const m=o.em||'calma',lx=(o.look||0)*11,sd=q.st*1.3,bl=o.blink||(m!='panico'&&((T+sd)%2.7)<.11),hw=Math.sin(T*2.1+sd)*5+(o.wind||0)*-26,tk=o.talk||0;
 // cabelo de trás
 if(q.tras)q.tras(hw);
 if(q.st==0){g.fillStyle=q.hair;g.beginPath();g.moveTo(-60,-20);g.bezierCurveTo(-78,60,-72+hw,120,-58+hw,138);g.lineTo(52+hw,138);g.bezierCurveTo(74+hw*.6,100,70,30,60,-20);g.fill()}
 if(q.st==1){g.fillStyle=q.hair;const w=(o.wind||0)+Math.sin(T*2.6)*.12;g.beginPath();g.moveTo(-30,-50);g.bezierCurveTo(-110-w*30,-70,-118-w*50,20-w*30,-88-w*60,78-w*50);g.bezierCurveTo(-78,40,-70,10,-40,-10);g.fill();circ(-46,-44,13,'#e0503a')}
 if(q.st==2)for(let i=0;i<15;i++)circ(Math.cos(i*.42)*62,Math.sin(i*.42)*58-14,30,q.hair);
 if(q.st==3)circ(0,-76,30,q.hair);
 rect(-17,34,34,52,q.sh);if(o.back){ell(0,0,62,68,q.hair);return}for(const s of[-1,1])ell(s*54-lx*.4,8,10,15,q.sh);
 g.fillStyle=q.skin;g.beginPath();g.moveTo(-54,-12);g.bezierCurveTo(-56,-76,56,-76,54,-12);g.bezierCurveTo(54,34,26,64,0,64);g.bezierCurveTo(-26,64,-54,34,-54,-12);g.fill();
 for(const s of[-1,1])ell(s*31+lx,26,12,7,m=='medo'||m=='panico'?'rgba(255,255,255,.06)':'rgba(220,80,50,.25)');
 // franja
 g.fillStyle=q.hair;g.beginPath();g.moveTo(-60,4);g.bezierCurveTo(-68,-88,68,-88,60,4);if(q.st==0){g.bezierCurveTo(48,-34,20,-40,4,-46);g.bezierCurveTo(-14,-36,-46,-34,-60,4)}else{g.bezierCurveTo(50,-36,24,-42,0,-42);g.bezierCurveTo(-24,-42,-50,-36,-60,4)}g.fill();
 if(q.st==3)limb([[-30,-58],[-10,-66],[14,-60]],5,'#8d827c');if(q.st==2)limb([[-58,-34],[0,-66],[58,-34]],13,'#e8a13a');
 const big=m=='panico'?1.4:m=='medo'?1.25:1;
 for(const s of[-1,1]){const ex=s*22+lx;
  if(bl||m=='choro'){limb([[ex-12,4],[ex,m=='choro'?-3:9],[ex+12,4]],5,'#1a0f0c')}
  else{ell(ex,3,12.5*big,11.5*big,'#fffaf0');const pr=m=='panico'?5:m=='medo'?5.6:7.5;circ(ex+(o.look||0)*4,4+(o.ly||0),pr,'#2a1710');circ(ex+(o.look||0)*4-2.5,1+(o.ly||0),2.2,'#fff');if(m!='panico'&&m!='medo')limb([[ex-13,-4],[ex,-11],[ex+13,-4]],4.5,'#1a0f0c')}
  const br={calma:[-20,-20],feliz:[-21,-31],medo:[-21,-34],panico:[-26,-41],choro:[-15,-28],triste:[-17,-27],serio:[-23,-16],tenso:[-25,-14],duvida:s>0?[-35,-39]:[-19,-19]}[m];
  limb([[ex+s*13,br[0]],[ex-s*10,br[1]]],6,q.hair);
  if(m=='choro'){g.fillStyle='#9fdcf0';for(const k of[0,1]){const y=18+((o.t||0)*38+k*19)%38;g.beginPath();g.ellipse(ex+s*4,y+6,4.5,8,0,0,7);g.fill()}}
 }
 limb([[lx+2,8],[lx+8,20],[lx-1,22]],3.5,q.sh);
 const mo=lx*.9;if(tk>.12){const hh=5+tk*17,ww=m=='feliz'?18:14;ell(mo,42,ww,hh,'#3a1010');ell(mo,42+hh*.55,ww*.6,hh*.35,'#b5493f');if(tk>.3)rect(mo-ww*.6,42-hh+2,ww*1.2,5,'#fff',2)}else if(m=='feliz'){g.fillStyle='#5a1a1a';g.beginPath();g.moveTo(mo-21,31);g.quadraticCurveTo(mo,36,mo+21,31);g.quadraticCurveTo(mo+14,58,mo,58);g.quadraticCurveTo(mo-14,58,mo-21,31);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(mo-17,33);g.quadraticCurveTo(mo,38,mo+17,33);g.quadraticCurveTo(mo,46,mo-17,33);g.fill()}
 else if(m=='panico'){ell(mo,44,14,16,'#3a1010');ell(mo,53,8,5,'#b5493f');rect(mo-8,30,16,5,'#fff',2)}
 else if(m=='medo'){limb([[mo-12,42],[mo-4,36],[mo+2,42]],4.5,'#4a1c14');limb([[mo+2,42],[mo+7,37],[mo+13,43]],4.5,'#4a1c14')}
 else if(m=='choro'){g.fillStyle='#4a1717';g.beginPath();g.moveTo(mo-17,49);g.quadraticCurveTo(mo,24,mo+17,49);g.quadraticCurveTo(mo,42,mo-17,49);g.fill()}
 else if(m=='tenso')limb([[mo-12,42],[mo+12,42]],5,'#4a1c14');else if(m=='duvida')limb([[mo-11,44],[mo+2,41],[mo+13,37]],4.5,'#4a1c14');else if(m=='triste')limb([[mo-12,44],[mo,36],[mo+12,44]],4.5,'#4a1c14');else limb([[mo-12,38],[mo,45],[mo+12,38]],4.5,'#4a1c14');
 if((m=='medo'||m=='panico')&&!o.nosweat){g.fillStyle='#bfe6f0';g.beginPath();g.ellipse(46+2*Math.sin(T),-28+((T*.7+sd)%1)*34,5,9,.2,0,7);g.fill()}}
// arm poses: L/R = [cotovelo,mão]
const PO={hips:0,boca:{L:[[-74,-236],[-14,-316]],R:[[74,-236],[16,-314]]},cabeca:{L:[[-92,-292],[-52,-366]],R:[[92,-292],[52,-366]]},aponta:{R:[[84,-288],[158,-318]]},abraco:{L:[[-96,-240],[-104,-196]],R:[[96,-240],[104,-196]]},frente:{L:[[-66,-230],[-10,-216]],R:[[66,-230],[14,-210]]}};
function P(x,y,s,q,o={}){at(x,y,s*q.h,()=>{g.scale(o.dir||1,1);const w=o.w||0,a=o.ph||0,sw=Math.sin(a)*w,br=o.heavy?Math.sin(T*8+q.st)*5:Math.sin(T*2.6+q.st*1.7)*2.6,bob=-Math.abs(Math.cos(a))*9*w+br,po=PO[o.pose]||{},pk=o.pk??1;if(o.tremor)g.translate(Math.sin(T*47+q.st)*o.tremor,0);
 if(!o.nosh)ell(0,4,80,13,'rgba(0,0,0,.3)');at(0,0,1,()=>{
 for(const k of[-1,1]){const f=sw*k*56,l=Math.max(0,Math.cos(a)*k)*30*w,kx=k*17+f*.45+12*w,c=k<0?shade(q.bot,.74):q.bot,bare=q.st==1;
  if(q.st!=3){limb([[k*17,-175+bob],[kx,-92]],37,c);limb([[kx,-92],[k*18+f,-18-l]],bare?22:31,bare?(k<0?q.sh:q.skin):c)}else limb([[k*18,-120],[k*20+f,-18-l]],22,q.sh);
  g.fillStyle='#f0ead8';g.beginPath();g.roundRect(k*18+f-16,-20-l,48,22,[10,16,5,5]);g.fill();rect(k*18+f-16,-5-l,48,8,q.st==3?'#5a3a2a':q.top,3)}
 const arm=k=>{const pp=k<0?po.L:po.R,sh=[k*44,-290+bob],re=[k*60-sw*k*18,-232+bob],rh=[k*50-sw*k*54,-176+bob],wg=pp?Math.sin(T*3.1+k)*3:0,e=pp?[lerp(re[0],pp[0][0],pk),lerp(re[1],pp[0][1]+br,pk)]:re,h=pp?[lerp(rh[0],pp[1][0]+wg,pk),lerp(rh[1],pp[1][1]+br+(o.pat&&k>0?Math.sin(T*7)*9:0),pk)]:rh;limb([sh,[lerp(sh[0],e[0],.55),lerp(sh[1],e[1],.55)]],28,k<0&&!pp?shade(q.top,.78):q.top);const sk=k<0&&!pp?q.sh:q.skin;limb([[lerp(sh[0],e[0],.5),lerp(sh[1],e[1],.5)],e],19,sk);limb([e,h],18,sk);circ(h[0],h[1],q.glove?17:13,q.glove||sk);if(o.held)o.held(k,h)};
 if(!po.L)arm(-1);if(!po.R&&o.pose!='x'){if(w)arm(1)}
 g.fillStyle=q.top;g.beginPath();g.moveTo(-50,-298+bob);g.quadraticCurveTo(0,-322+bob,50,-298+bob);
 if(q.st==3){g.quadraticCurveTo(38,-230,74,-88);g.lineTo(-74,-88);g.quadraticCurveTo(-38,-230,-50,-298+bob)}else{g.quadraticCurveTo(38,-225,46,-158+bob);g.lineTo(-46,-158+bob);g.quadraticCurveTo(-38,-225,-50,-298+bob)}g.fill();
 g.save();g.clip();if(q.st==0)for(const y of[-268,-238,-208])rect(-70,y+bob,140,11,q.top2);if(q.st==1){g.fillStyle=q.top2;g.beginPath();for(let i=0;i<10;i++){const r=i%2?9:22,b=i*Math.PI/5-1.57;g.lineTo(Math.cos(b)*r,-232+bob+Math.sin(b)*r)}g.fill()}
 if(q.st==2){rect(-70,-190+bob,140,40,q.top2)}if(q.st==3){rect(-34,-215,68,140,q.top2,8);rect(-70,-222,140,10,q.top2)}if(q.deco)q.deco(bob);g.restore();
 if(!po.R&&!w)arm(1);
 at(0,-378+bob,1.02,()=>face(q,o),(o.tilt||0)+Math.sin(T*1.7+q.st*2)*.025);if(po.L)arm(-1);if(po.R)arm(1)},o.lean||0)})}
// ===== criatura v2 : magra, pele marrom oleosa, 3 saliências, olhos vermelhos grandes =====
function ET(x,y,s,t,o={}){at(x,y,s,()=>{const D=o.dark||0,br=Math.sin(t*2)*3,m=k=>`rgb(${lerp(k[0],7,D)|0},${lerp(k[1],14,D)|0},${lerp(k[2],15,D)|0})`,a=m([88,50,30]),b=m([128,78,46]),d=m([54,29,19]),hi=`rgba(255,222,170,${.55*(1-D)})`;
 if(!o.nosh)ell(0,8,200,22,'rgba(0,0,0,.5)');
 // pernas dobradas
 for(const k of[-1,1]){limb([[k*34,-50],[k*132,-196]],36,d);limb([[k*132,-196],[k*92,-14]],27,a);limb([[k*139,-180],[k*108,-60]],6,hi);g.fillStyle=a;g.beginPath();g.ellipse(k*104,-4,44,13,0,0,7);g.fill();for(let i=0;i<3;i++)ell(k*(118+i*13),2,13,7,d)}
 // tronco estreito, costelas
 g.fillStyle=a;g.beginPath();g.moveTo(-50,-208+br);g.bezierCurveTo(-64,-120,-46,-40,-40,-22);g.lineTo(40,-22);g.bezierCurveTo(46,-40,64,-120,50,-208+br);g.fill();
 for(let i=0;i<4;i++)for(const k of[-1,1])limb([[k*7,-172+i*24+br],[k*28,-178+i*24+br],[k*44,-160+i*24+br]],4,d);
 // pescoço fino
 rect(-17,-250+br,34,56,d);
 // braços longos entre as pernas
 for(const k of[-1,1]){limb([[k*50,-198+br],[k*78,-112]],21,a);limb([[k*78,-112],[k*24,-22]],17,a);limb([[k*56,-190+br],[k*78,-126]],5,hi);for(let i=-1;i<2;i++)limb([[k*24,-22],[k*24+i*13,14]],8,b)}
 at(0,-318+br,1,()=>{
  // cranio
  g.fillStyle=a;g.beginPath();g.moveTo(-112,-22);g.bezierCurveTo(-122,-86,-92,-122,-60,-122);
  g.bezierCurveTo(-70,-124,-76,-112,-74,-108);g.bezierCurveTo(-68,-142,-34,-146,-27,-122);g.bezierCurveTo(-20,-154,20,-154,27,-122);g.bezierCurveTo(34,-146,68,-142,74,-108);g.bezierCurveTo(76,-112,70,-124,60,-122);
  g.bezierCurveTo(92,-122,122,-86,112,-22);g.bezierCurveTo(104,40,40,96,0,98);g.bezierCurveTo(-40,96,-104,40,-112,-22);g.fill();
  // três saliências (volume)
  for(const k of[-1,0,1]){const y=k?-110:-120;ell(k*49,y+4,k?20:22,k?17:19,b,k*.35);ell(k*49-6,y-3,9,5,hi,-.3+k*.3);limb([[k*49-24,y+17],[k*49,y+27],[k*49+24,y+17]],4,d)}
  // veias
  for(const k of[-1,1]){limb([[k*82,-88],[k*92,-62],[k*78,-40]],4,d);limb([[k*70,-74],[k*82,-66]],3,d)}
  ell(-40,-62,44,18,`rgba(160,102,62,${1-D})`,-.35);ell(-54,-70,22,7,hi,-.4);ell(66,-60,12,5,hi,.5);ell(-14,74,16,5,hi,.2);
  const e=o.eyes??1;for(const k of[-1,1]){ell(k*50,0,46,36,d,k*-.32);if(e>0){ell(k*50,0,39,30*e,'#b5120a',k*-.32);ell(k*50,3,31,22*e,C.red,k*-.32);ell(k*50-12+Math.sin(t*1.3)*4,-10*e,10,6*e,'rgba(255,225,215,.95)',-.4)}else ell(k*50-12,-10,9,4,hi,-.4)}
  for(const k of[-1,1])ell(k*6,50,2.6,4.5,d);limb([[-13,74],[0,71],[13,74]],3.5,d);
  if(o.sheen!=null){g.globalAlpha=.5;limb([[-88+o.sheen*60,-96],[-58+o.sheen*60,30]],16,'#ffe3b5');g.globalAlpha=1}
  if(e>0){glow(-50,0,140,'rgba(255,40,20,.8)',.5*e);glow(50,0,140,'rgba(255,40,20,.8)',.5*e)}},(o.tilt||0)+Math.sin(t*1.1)*.045)})}
function drama(){g.globalAlpha=.85;txt('DRAMATIZAÇÃO',60,250,34,C.cream,{a:'left',k:8});g.globalAlpha=1}
function day(t){sky('#2c484b','#6f908a','#d0c596');clouds(t+40,.42)}
function fence(x){for(let i=0;i<4;i++){rect(x-i*150,1080,20,330,'#3b2a20',4);for(const y of[1130,1215,1300])rect(x-i*150-150,y,150,5,'#a9a38c')}}
function sign(x,y){at(x,y,1,()=>{rect(-8,0,16,230,'#3b2a20');rect(-110,-110,220,130,C.ocre,8);txt('TERRENO',0,-68,50,C.ink);txt('BALDIO',0,-18,50,C.ink)},.06)}
function room(t){rect(-200,-200,1500,2400,'#7a5539');g.fillStyle='rgba(0,0,0,.07)';for(let i=0;i<12;i++)g.fillRect(i*130-160,-200,65,1600);rect(-200,1330,1500,26,'#54382a');rect(-200,1356,1500,900,'#432c22');
 g.fillStyle='rgba(255,255,255,.04)';for(let i=0;i<8;i++)g.fillRect(i*170-100,1356,82,900);
 rect(80,500,300,370,'#2b1d18',10);rect(98,518,264,334,'#24434a');g.save();g.beginPath();g.rect(98,518,264,334);g.clip();rain(t,50,.35);g.restore();rect(224,518,12,334,'#2b1d18');for(const k of[0,1]){g.fillStyle='#c98a4a';g.beginPath();g.moveTo(k?395:65,490);g.lineTo(k?310:150,490);g.quadraticCurveTo((k?330:130)+Math.sin(T*1.8+k)*16,700,(k?395:65)+Math.sin(T*1.8+k*2)*14,885);g.fill()}rect(50,478,360,16,'#2b1d18',8);
 rect(700,560,220,170,'#caa35c',6);rect(714,574,192,142,'#6f8f86');circ(770,650,26,'#8a5636');circ(840,642,28,'#74452b');rect(735,676,140,40,'#d9573a',12);
 at(540,-200,1,()=>{rect(-4,0,8,540,'#1a110e');g.fillStyle='#e8a13a';g.beginPath();g.moveTo(-70,600);g.lineTo(-35,525);g.lineTo(35,525);g.lineTo(70,600);g.fill();glow(0,630,760,'rgba(255,190,90,.55)',.62+.04*Math.sin(T*11))},Math.sin(T*1.6)*.045)}
function truck(x,y,t,peek){at(x,y,1.12,()=>{rect(0,-120,790,50,'#1d2a1e');rect(600,-300,215,215,'#4c5b38',22);rect(690,-275,95,85,'#9fb7a8',10);rect(800,-150,40,50,'#2b3524',8);circ(745,-222,24,'#2b2018');rect(715,-250,60,16,'#3c4a2c',8);
 g.fillStyle='#5d6c42';g.beginPath();g.moveTo(0,-100);g.lineTo(0,-330);g.quadraticCurveTo(290,-440,580,-330);g.lineTo(580,-100);g.fill();g.strokeStyle='#46532f';g.lineWidth=9;for(let i=1;i<5;i++){g.beginPath();g.moveTo(i*116,-370-(i==2||i==3?14:0));g.lineTo(i*116,-100);g.stroke()}
 rect(190,-262,200,70,'#46532f',8);txt('EXÉRCITO',290,-224,46,C.cream);
 for(const q of[110,270,700]){circ(q,-55,62,'#0d1112');circ(q,-55,27,'#6b7050');at(q,-55,1,()=>rect(-4,-26,8,52,'#0d1112'),t*9)}
 g.save();g.globalAlpha=.32;const l=g.createLinearGradient(830,0,1300,0);l.addColorStop(0,'#ffe9a8');l.addColorStop(1,'rgba(255,233,168,0)');g.fillStyle=l;g.beginPath();g.moveTo(832,-140);g.lineTo(1320,-260);g.lineTo(1320,20);g.lineTo(832,-105);g.fill();g.restore();
 if(peek)for(const s of[-1,1]){ell(60+s*20,-240,13,9,C.red,s*-.28);glow(60+s*20,-240,70,'rgba(255,40,20,.8)',.7)}})}
const night=t=>{sky('#0e2024','#28484a','#5a6f60');clouds(t+80,.8)};
const _face=face;face=function(q,o){_face(q,o);if(q.hat&&!o.back)q.hat(o)};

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
  const br={calma:[-20,-20],feliz:[-21,-31],medo:[-21,-34],panico:[-26,-41],choro:[-15,-28],triste:[-17,-27],serio:[-23,-16]}[m];
  limb([[ex+s*13,br[0]],[ex-s*10,br[1]]],6,q.hair);
  if(m=='choro'){g.fillStyle='#9fdcf0';for(const k of[0,1]){const y=18+((o.t||0)*38+k*19)%38;g.beginPath();g.ellipse(ex+s*4,y+6,4.5,8,0,0,7);g.fill()}}
 }
 limb([[lx+2,8],[lx+8,20],[lx-1,22]],3.5,q.sh);
 const mo=lx*.9;if(tk>.12){const hh=5+tk*17,ww=m=='feliz'?18:14;ell(mo,42,ww,hh,'#3a1010');ell(mo,42+hh*.55,ww*.6,hh*.35,'#b5493f');if(tk>.3)rect(mo-ww*.6,42-hh+2,ww*1.2,5,'#fff',2)}else if(m=='feliz'){g.fillStyle='#5a1a1a';g.beginPath();g.moveTo(mo-21,31);g.quadraticCurveTo(mo,36,mo+21,31);g.quadraticCurveTo(mo+14,58,mo,58);g.quadraticCurveTo(mo-14,58,mo-21,31);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(mo-17,33);g.quadraticCurveTo(mo,38,mo+17,33);g.quadraticCurveTo(mo,46,mo-17,33);g.fill()}
 else if(m=='panico'){ell(mo,44,14,16,'#3a1010');ell(mo,53,8,5,'#b5493f');rect(mo-8,30,16,5,'#fff',2)}
 else if(m=='medo'){limb([[mo-12,42],[mo-4,36],[mo+2,42]],4.5,'#4a1c14');limb([[mo+2,42],[mo+7,37],[mo+13,43]],4.5,'#4a1c14')}
 else if(m=='choro'){g.fillStyle='#4a1717';g.beginPath();g.moveTo(mo-17,49);g.quadraticCurveTo(mo,24,mo+17,49);g.quadraticCurveTo(mo,42,mo-17,49);g.fill()}
 else if(m=='triste')limb([[mo-12,44],[mo,36],[mo+12,44]],4.5,'#4a1c14');else limb([[mo-12,38],[mo,45],[mo+12,38]],4.5,'#4a1c14');
 if((m=='medo'||m=='panico')&&!o.nosweat){g.fillStyle='#bfe6f0';g.beginPath();g.ellipse(46+2*Math.sin(T),-28+((T*.7+sd)%1)*34,5,9,.2,0,7);g.fill()}}
// arm poses: L/R = [cotovelo,mão]
const PO={hips:0,boca:{L:[[-74,-236],[-14,-316]],R:[[74,-236],[16,-314]]},cabeca:{L:[[-92,-292],[-52,-366]],R:[[92,-292],[52,-366]]},aponta:{R:[[84,-288],[158,-318]]},abraco:{L:[[-96,-240],[-104,-196]],R:[[96,-240],[104,-196]]},frente:{L:[[-66,-230],[-10,-216]],R:[[66,-230],[14,-210]]}};
function P(x,y,s,q,o={}){at(x,y,s*q.h,()=>{g.scale(o.dir||1,1);const w=o.w||0,a=o.ph||0,sw=Math.sin(a)*w,br=o.heavy?Math.sin(T*8+q.st)*5:Math.sin(T*2.6+q.st*1.7)*2.6,bob=-Math.abs(Math.cos(a))*9*w+br,po=PO[o.pose]||{},pk=o.pk??1;if(o.tremor)g.translate(Math.sin(T*47+q.st)*o.tremor,0);
 if(!o.nosh)ell(0,4,80,13,'rgba(0,0,0,.3)');at(0,0,1,()=>{
 for(const k of[-1,1]){const f=sw*k*56,l=Math.max(0,Math.cos(a)*k)*30*w,kx=k*17+f*.45+12*w,c=k<0?shade(q.bot,.74):q.bot,bare=q.st==1;
  if(q.st!=3){limb([[k*17,-175+bob],[kx,-92]],37,c);limb([[kx,-92],[k*18+f,-18-l]],bare?22:31,bare?(k<0?q.sh:q.skin):c)}else limb([[k*18,-120],[k*20+f,-18-l]],22,q.sh);
  g.fillStyle='#f0ead8';g.beginPath();g.roundRect(k*18+f-16,-20-l,48,22,[10,16,5,5]);g.fill();rect(k*18+f-16,-5-l,48,8,q.st==3?'#5a3a2a':q.top,3)}
 const arm=k=>{const pp=k<0?po.L:po.R,sh=[k*44,-290+bob],re=[k*60-sw*k*18,-232+bob],rh=[k*50-sw*k*54,-176+bob],wg=pp?Math.sin(T*3.1+k)*3:0,e=pp?[lerp(re[0],pp[0][0],pk),lerp(re[1],pp[0][1]+br,pk)]:re,h=pp?[lerp(rh[0],pp[1][0]+wg,pk),lerp(rh[1],pp[1][1]+br+(o.pat&&k>0?Math.sin(T*7)*9:0),pk)]:rh;limb([sh,[lerp(sh[0],e[0],.55),lerp(sh[1],e[1],.55)]],28,k<0&&!pp?shade(q.top,.78):q.top);const sk=k<0&&!pp?q.sh:q.skin;limb([[lerp(sh[0],e[0],.5),lerp(sh[1],e[1],.5)],e],19,sk);limb([e,h],18,sk);circ(h[0],h[1],13,sk)};
 if(!po.L)arm(-1);if(!po.R&&o.pose!='x'){if(w)arm(1)}
 g.fillStyle=q.top;g.beginPath();g.moveTo(-50,-298+bob);g.quadraticCurveTo(0,-322+bob,50,-298+bob);
 if(q.st==3){g.quadraticCurveTo(38,-230,74,-88);g.lineTo(-74,-88);g.quadraticCurveTo(-38,-230,-50,-298+bob)}else{g.quadraticCurveTo(38,-225,46,-158+bob);g.lineTo(-46,-158+bob);g.quadraticCurveTo(-38,-225,-50,-298+bob)}g.fill();
 g.save();g.clip();if(q.st==0)for(const y of[-268,-238,-208])rect(-70,y+bob,140,11,q.top2);if(q.st==1){g.fillStyle=q.top2;g.beginPath();for(let i=0;i<10;i++){const r=i%2?9:22,b=i*Math.PI/5-1.57;g.lineTo(Math.cos(b)*r,-232+bob+Math.sin(b)*r)}g.fill()}
 if(q.st==2){rect(-70,-190+bob,140,40,q.top2)}if(q.st==3){rect(-34,-215,68,140,q.top2,8);rect(-70,-222,140,10,q.top2)}g.restore();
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
// ===== filme =====
const C_=[0,3.6,8.6,12.25,14.5,18.7,21.3,23.3,24.5,26.85,29.75,32.05,34.5,37.1,38.85,42.55,46.02,49.38,54.38,56.42,61.25,63.5];
const env=t=>{const i=t*30-1,a=ENV[Math.max(0,i|0)]||0,b=ENV[Math.max(0,(i|0)+1)]||0;return lerp(a,b,i-(i|0))};
const talk=(t,a,b)=>t>a&&t<b?env(t):0;
const win=(t,a,b,f=.25)=>p(t,a,a+f)*(1-p(t,b-f,b));
function birds(t,n,y){for(let i=0;i<n;i++){const x=((i*170+t*95)%1500)-200,yy=y+R(i)*120+Math.sin(t*2+i)*14,f=Math.sin(t*11+i*2)*13;limb([[x-20,yy-f],[x-6,yy-4],[x,yy]],5,'#17292b');limb([[x,yy],[x+6,yy-4],[x+20,yy-f]],5,'#17292b')}}
function fog(t,y,a){for(let i=0;i<6;i++)ell(((i*330+t*(38+i*9))%1900)-400,y+Math.sin(t*.6+i)*26,300,46,`rgba(170,200,190,${a})`)}
function leaves(t,n,v,c){for(let i=0;i<n;i++){const x=((R(i)*1500+t*v*(.6+R(i+3)))%1500+1500)%1500-200,y=500+R(i+7)*850+Math.sin(t*3+i)*45;ell(x,y,11,5,c,t*4+i)}}
function flash(a){if(a>0){g.fillStyle=`rgba(236,244,226,${a})`;g.fillRect(-400,-400,W+800,H+800)}}
function bolt(x,s,k){if(k<=0)return;g.globalAlpha=k;g.strokeStyle='#f3f7dc';g.lineJoin='round';for(const w of[22,8]){g.lineWidth=w;g.globalAlpha=w>10?k*.3:k;g.beginPath();g.moveTo(x,-20);let xx=x;for(let i=1;i<8;i++){xx+=(R(i+s)-.5)*150;g.lineTo(xx,i*115)}g.stroke()}g.globalAlpha=1}
function car(x,y,c,t){at(x,y,1,()=>{ell(0,6,150,12,'rgba(0,0,0,.3)');g.fillStyle=c;g.beginPath();g.moveTo(-140,-20);g.bezierCurveTo(-140,-80,-95,-78,-80,-80);g.bezierCurveTo(-60,-140,50,-142,72,-82);g.bezierCurveTo(130,-80,142,-60,142,-20);g.fill();g.fillStyle='#bcd6d2';g.beginPath();g.moveTo(-62,-84);g.bezierCurveTo(-45,-124,38,-126,54,-84);g.fill();rect(-8,-122,8,40,c);for(const k of[-82,84]){circ(k,-14,30,'#15191a');circ(k,-14,14,'#c9c9bd');at(k,-14,1,()=>rect(-2,-13,4,26,'#15191a'),t*12)}})}
const SC=[
// 1 atalho
t=>{const k=t/3.6;cam(540,960+30*k,1+.12*eio(cl(k)),()=>{day(t+20);birds(t,4,520);hills(t*22,'#4d6f64','#35564f');wall(1010,190,t*30);grass(1190,110,120,'#2f5547',t,t*48);const ph=t*6.3;P(250+t*14,1345,.8,LI,{w:1,ph,look:1});P(500+t*14,1355,.8,VA,{w:1.1,ph:ph*1.1+2,look:Math.sin(t*2)});P(750+t*14,1345,.8,KA,{w:1,ph:ph+4,look:-1});grass(1410,200,110,'#17302b',t,t*110);leaves(t,7,170,'#8d9a5a')});vig(.4)},
// 2 título
t=>{const f=win(t,3.62,3.95,.1)+.7*win(t,4.05,4.25,.07)+.8*win(t,6.9,7.1,.08);cam(540,960,1+.05*(t-3.6)/5,()=>{night(t);bolt(760,3,win(t,3.65,4.2,.1));bolt(300,9,win(t,6.9,7.25,.1));wall(1010,300);grass(1290,130,120,'#0f201f',t);fog(t,1290,.07)});g.fillStyle=`rgba(5,11,13,${.72-.35*cl(f)})`;g.fillRect(0,0,W,H);
 const b=t>6.35&&t<6.47?.08:1,e=back(p(t,4.75,5))*b;if(t>4.75){const dx=Math.sin(t*1.2)*10;for(const s of[-1,1]){glow(540+dx+s*120,1130,330,'rgba(255,40,20,.8)',.5+.12*Math.sin(t*5));ell(540+dx+s*120,1130,86,58*e,'#b5120a',s*-.32);ell(540+dx+s*120,1132,68,43*e,C.red,s*-.32);ell(540+dx+s*120-24,1130-18*e,20,12*e,'#ffd9cf',-.4)}}
 const a=p(t,5.5,5.75),v=p(t,5.7,5.95),pt=p(t,6.2,6.4),fl=1+.012*Math.sin(t*3);if(a>0)at(540,400,back(a)*fl,()=>txt('O ET DE',0,0,120,C.cream));if(v>0)at(540,585,lerp(1.7,1,eo(v))*fl,()=>{g.globalAlpha=v;txt('VARGINHA',0,0,238,C.ocre);g.globalAlpha=1});if(pt>0)at(540,793,back(pt),()=>{rect(-120,-38,240,76,C.red,8);txt('PARTE 1',0,2,52,C.cream)});rain(t,60,.16);flash(cl(f)*.3)},
// 3 calendário
t=>{const u=t-8.6;g.fillStyle='#8f3a24';g.fillRect(-300,-300,W+600,H+600);g.fillStyle='rgba(0,0,0,.1)';for(let i=-1;i<15;i++)g.fillRect(i*160-((t*46)%160),-300,80,H+600);
 const N=9,fr=i=>8.75+i*.13,n=Math.min(20,11+[...Array(N).keys()].filter(i=>t>fr(i)).length);const pop=1+.09*Math.sin(p(t,9.95,10.25)*Math.PI);
 at(540,800,pop+.03*u/3.6,()=>{rect(-318,-385,660,850,'rgba(0,0,0,.35)',26);rect(-330,-400,660,850,C.cream,26);rect(-330,-400,660,190,C.ink,26);rect(-330,-250,660,40,C.ink);txt('JANEIRO',0,-295,120,C.cream);for(const s of[-1,1])rect(s*240-14,-440,28,90,'#b9b19a',14);txt(String(n),0,35,390,n==20?C.red:C.ink);const y=p(t,10.7,10.95);if(y>0)at(0,350,lerp(1.8,1,eo(y)),()=>{g.globalAlpha=y;txt('1996',0,0,130,C.ink);g.globalAlpha=1});
  if(n==20){const k=p(t,10.15,10.7);g.strokeStyle=C.red;g.lineWidth=13;g.lineCap='round';g.beginPath();g.ellipse(0,30,245,205,-.12,-1.2,-1.2+k*6.6);g.stroke()}},-.03+.022*Math.sin(t*2.2));
 for(let i=0;i<N;i++){const k=(t-fr(i))/1.1;if(k>0&&k<1)at(540+(i%2?1:-1)*k*(560+R(i)*300),830-k*560+k*k*1500,1-.35*k,()=>{rect(-300,-190,600,430,'#e2d4b0',14);txt(String(11+i),0,30,300,'#8d8063')},(i%2?1:-1)*k*2.2)}},
// 4 mapa
t=>{const u=t-12.25,[vx,vy]=geo(-45.4,-21.55),z=lerp(.95,1.75,eio(p(t,12.3,13.5)))+.07*u;g.fillStyle='#12282b';g.fillRect(-300,-300,W+600,H+600);cam(lerp(540,vx-40,eio(p(t,12.3,13.5))),lerp(870,vy-10,eio(p(t,12.3,13.5))),z,()=>{g.strokeStyle='rgba(255,255,255,.06)';g.lineWidth=2;const o=(t*18)%80;for(let i=-6;i<26;i++){g.beginPath();g.moveTo(i*80+o,-500);g.lineTo(i*80+o,2400);g.moveTo(-500,i*80+o);g.lineTo(1600,i*80+o);g.stroke()}const poly=(d,c)=>{g.fillStyle=c;g.beginPath();BR.forEach((q,i)=>{const[x,y]=geo(...q);i?g.lineTo(x+d,y+d):g.moveTo(x+d,y+d)});g.closePath();g.fill()};poly(12,'#081315');poly(0,'#4c7a5c');for(let i=0;i<3;i++)cloud(((i*420+t*60)%1500)-250,560+i*170,.7,'rgba(230,240,225,.13)');
  const d=p(t,12.4,12.65);if(d>=1)for(const j of[0,.5]){const r=(t*.9+j)%1;g.strokeStyle=`rgba(255,46,31,${1-r})`;g.lineWidth=5;g.beginPath();g.arc(vx,vy,r*85,0,7);g.stroke()}const bn=d>=1?-Math.abs(Math.sin((t-12.65)*7))*26*Math.exp(-(t-12.65)*3)-3*Math.sin(t*4):0;if(d>0)at(vx,vy-(1-d*d)*600+bn,.8,()=>{g.fillStyle=C.red;g.beginPath();g.arc(0,-70,36,Math.PI*.85,Math.PI*.15);g.lineTo(0,0);g.fill();circ(0,-70,14,C.cream)})});
 const a=p(t,12.5,12.75),b=p(t,13.3,13.55);if(a>0)at(540,390,back(a)*(1+.012*Math.sin(t*4)),()=>txt('VARGINHA',0,0,190,C.cream,{k:26}));if(b>0)at(540,540,back(b),()=>{rect(-215,-46,430,92,C.ocre,10);txt('SUL DE MINAS GERAIS',0,4,50,C.ink)})},
// 5 rua
t=>{const u=t-14.5;cam(540,960,lerp(1.16,1.02,eo(p(t,14.5,16.5)))+.01*Math.sin(t),()=>{day(t+40);birds(t+3,5,560);hills(u*25,'#4d6f64','#35564f',930);const cs=['#d0a06a','#93b09c','#bd705a','#dcc68a'];for(let i=0;i<8;i++){const x=((i*330-u*95)%2640+2640)%2640-650;house(x,1190,235,235,cs[i%4],'#8f4633',0);rect(x+250,1130,46,56,'#3f6b4f',20);const sw=Math.sin(t*3+i)*8;if(i%2){limb([[x+236,1010],[x+290,1022],[x+330,1008]],3,'#26393b');g.fillStyle=i%4==1?'#e8e0c8':'#d9573a';g.beginPath();g.moveTo(x+255,1016);g.lineTo(x+305,1016);g.lineTo(x+303+sw,1080);g.lineTo(x+256+sw,1080);g.fill()}}
  for(let i=0;i<4;i++){const x=((i*700-u*95)%2800+2800)%2800-700;rect(x,640,14,560,'#3b2a20');rect(x-40,665,94,10,'#3b2a20');for(const y of[668,690])limb([[x+7,y],[x+350,y+66+Math.sin(t*2)*5],[x+707,y]],4,'#26393b')}
  rect(-300,1185,1700,60,'#a8a488');car(1500-u*420,1262,'#3f7f9a',-t);rect(-300,1240,1700,900,'#475759');car(1500-u*420,1262,'#3f7f9a',-t);g.fillStyle='#d8c98a';for(let i=0;i<9;i++)g.fillRect(((i*240-u*210)%2160+2160)%2160-400,1405,130,12);
  const ph=t*6.6;P(220,1360,1,LI,{w:1,ph,look:1,em:'feliz'});P(525,1365,1,VA,{w:1.25,ph:ph*1.12+2,look:-1,em:'feliz'});P(845,1360,1,KA,{w:1,ph:ph+4,look:-1,em:u>2.5?'feliz':'calma'});
  [[LI,220,810,14.75],[VA,525,850,15.45],[KA,850,775,16.25]].forEach(([q,x,y,s],i)=>tag(q.n,x,y+Math.sin(t*3+i)*7,p(t,s,s+.22),q.co))});
 const k=p(t,16.9,17.15);if(k>0)at(840,420,back(k)*.85,()=>{circ(0,0,130,C.ink);circ(0,0,115,C.cream);const h=lerp(1.2,3.5,eo(p(t,16.95,17.9)));at(0,0,1,()=>rect(-6,-90,12,95,C.red,6),(h%1)*6.283);at(0,0,1,()=>rect(-8,-62,16,70,C.ink,8),h*Math.PI/6);circ(0,0,12,C.ink);at(0,0,1,()=>rect(-2,-100,4,115,'#8f3a24'),Math.floor(t*4)*.105)},.05*Math.sin(t*5))},
// 6 atalho?
t=>{const u=t-18.7,pt=eo(p(t,19,19.3));cam(lerp(500,545,eio(p(t,19,20.4))),1040,lerp(1.02,1.12,eio(p(t,19,21))),()=>{day(t+50);birds(t+8,3,560);hills(60+u*10,'#4d6f64','#35564f',960);wall(1040,170);grass(1200,120,130,'#35604f',t);fence(1130);at(955,1090,1,()=>sign(0,0),.03*Math.sin(t*2.4));rect(-300,1395,1700,800,'#6d6a55');for(let i=0;i<14;i++)ell(-200+i*115,1440+R(i)*260,24,7,'rgba(0,0,0,.12)');leaves(t,8,240,'#9aa65f');
  const hop=Math.abs(Math.sin(t*7))*16*p(t,19.6,19.9);P(205,1500,1.25,LI,{ph:1,look:pt>.5?1:-.4,em:'feliz',pose:'aponta',pk:pt,lean:.05*pt,talk:talk(t,18.8,21.2)});P(480,1500-hop,1.2,VA,{w:.25,ph:t*7,look:Math.sin(t*2.6)>0?1:-1,em:'feliz'});P(715,1490,1.12,KA,{ph:0,look:t>20?1:-1,em:t>20.1?'serio':'calma',tilt:t>20.1?.07:0})});drama()},
// 7 entrando
t=>{const u=t-21.3;cam(520+u*30,1000,1.04+.05*u,()=>{sky('#1d3539','#4f706b','#9c9a78');clouds(t+60,.6);wall(960,330,u*40);grass(1250,150,130,'#27493f',t,u*60);const ph=t*5;P(230+u*22,1420,1.05,LI,{w:.8,ph,look:1});P(480+u*22,1430,1.05,VA,{w:.85,ph:ph+2,look:1});P(725+u*22,1420,1.05,KA,{w:.75,ph:ph+4,look:u>.9?1:-.5,em:u>.9?'medo':'calma',nosweat:1});ell(1030-u*12,1300+Math.sin(t*2)*4,70,92,'rgba(5,12,12,.85)');grass(1500,280,100,'#12261f',t,u*140,1.5);fog(t,1330,.05)});vig(.6);rain(t,25,.12)},
// 8 susto
t=>{const h=p(t,23.42,23.52);cam(540,lerp(1080,1120,h),lerp(1,1.17,eo(h))+.05*(t-23.3),()=>{sky('#15292d','#3a5a58','#7d8568');clouds(t+70,.75);wall(1100,300);grass(1330,130,120,'#1f3b34',t,0,1.4);const w=1-p(t,23.3,23.45),ph=t*5,s=t>23.42,re=eo(p(t,23.55,24.2))*20;P(200-re,1760,1.75,LI,{w:w*.6,ph,look:1,em:s?'medo':'calma',tremor:s?2.2:0,lean:-.03*h});P(545-re,1760,1.8,VA,{w:w*.6,ph:ph+2,look:1,em:s?'panico':'calma',pose:'boca',pk:back(p(t,23.5,23.75)),tremor:s?2.8:0});P(890-re,1770,1.7,KA,{w:w*.6,ph:ph+4,look:1,em:s?'medo':'calma',tilt:.05,tremor:s?2:0});grass(1800,170,70,'#0e211d',t,0,1.5)},7*(h>0?1-p(t,23.5,24):0),t);const k=p(t,23.44,23.62);if(k>0)at(540,430,back(k)*(1+.05*Math.sin(t*22)),()=>txt('!',0,0,330,C.red,{k:30}),.08+.03*Math.sin(t*18));vig(.65);rain(t,30,.14)},
// 9 close
t=>{const u=t-24.5;cam(540,980,1+.05*u,()=>{sky('#0f2024','#2b4a4b','#5d6f5c');clouds(t+75,.8);wall(700,1100);g.fillStyle='rgba(5,12,14,.35)';g.fillRect(-200,-200,1500,2400);rain(t,50,.16);const lk=.8+.35*Math.sin(t*5)*(t<25.9?1:.3);P(540,2560,4.6,LI,{look:lk,em:'medo',nosh:1,tilt:.03,tremor:.7,heavy:1,talk:talk(t,24.55,26.8)*.8})},1.2,t);vig(.8);drama()},
// 10 silhueta
t=>{const k=p(t,26.85,29.75);cam(555,1060,1.02+.22*eio(k),()=>{night(t);wall(760,560);ET(560,1330,.8,t,{dark:.88,eyes:0,tilt:.14*eio(p(t,28.4,29.3))});grass(1340,130,130,'#10211f',t,0,1.3);fog(t,1330,.06);P(60,2010+Math.sin(t*4)*6,2.1,{...LI,skin:'#0a1416',sh:'#0a1416',hair:'#081012',top:'#0b1719',top2:'#0b1719',bot:'#0a1416'},{nosh:1,back:1,tremor:1.4,heavy:1});grass(1540,280,90,'#071012',t,0,1.7)});rain(t,55,.17);vig(.9)},
// 11 pele
t=>{const u=t-29.75,f=win(t,29.76,30.05,.09)+.6*win(t,30.15,30.35,.07);cam(540,lerp(1080,1010,u/2.3),1+.13*u/2.3,()=>{night(t);bolt(240,5,win(t,29.76,30.25,.09));wall(520,860);ET(540,1440,1.7,t,{dark:lerp(.5,.05,eo(p(t,29.75,30.3))),eyes:0,sheen:((t-29.9)*.75)%1.6});grass(1480,140,100,'#0d1b1b',t,0,1.3)});rain(t,45,.17);vig(.75);flash(cl(f)*.26)},
// 12 saliências
t=>{const u=t-32.05;cam(540,lerp(960,840,eio(p(t,32.05,33.2))),1+.2*eio(p(t,32.05,33.4))+.02*u,()=>{night(t);wall(300,1300);ET(540,1960,3,t,{dark:.12,eyes:0});const ti=Math.sin(t*1.1)*.045,by=1960+(-318+Math.sin(t*2)*3)*3;at(540,by,3,()=>{g.strokeStyle=C.ocre;g.lineWidth=2.8;[-1,0,1].forEach((s,i)=>{const q=p(t,33.1+i*.18,33.4+i*.18);if(q>0){g.beginPath();g.ellipse(s*49,s?-106:-116,27+Math.sin(t*6+i),25+Math.sin(t*6+i),0,-1.57,-1.57+q*6.283);g.stroke()}})},ti)});rain(t,40,.13);vig(.75)},
// 13 olhos
t=>{const e=t<35.96?0:(t>36.7&&t<36.82?.1:back(p(t,35.96,36.2))),k=p(t,34.5,37.1);g.fillStyle='#0a1012';g.fillRect(-300,-300,W+600,H+600);cam(540,940,.92+.22*k,()=>{ET(540,2380,4.5,t,{dark:lerp(.72,.36,cl(e)),eyes:e})},e?6*(1-p(t,35.96,36.6))+1.5:.6,t);if(e)glow(540,940,900,'rgba(180,20,10,.7)',.3+.1*Math.sin(t*9));rain(t,35,.12);vig(.88)},
// 14 fuga
t=>{const u=t-37.1;cam(540+Math.sin(t*3)*20,1000,1.06,()=>{sky('#1d3539','#4f706b','#b09a68');clouds(t*7,.7);hills(300+u*240,'#365a52','#27453f');wall(1030,190,u*900);grass(1210,130,130,'#2b4e43',t,u*900,1.8);const ph=t*15;P(800+Math.sin(t*4)*25,1390,1.05,KA,{w:1.7,ph,look:.6,em:'panico',lean:.17});P(265+Math.sin(t*3)*20,1390,1.05,VA,{w:1.8,ph:ph*1.05+2,look:.3,em:'panico',lean:.2,wind:1.1});P(535,1410,1.12,LI,{w:1.8,ph:ph+4,look:u>.35&&u<1.2?-.9:.4,em:'panico',lean:.17,wind:1.5,talk:talk(t,37.2,38.9)});grass(1460,230,100,'#14291f',t,u*1800,2);leaves(-t,16,900,'#6f8a55');g.strokeStyle='rgba(243,231,201,.33)';g.lineWidth=6;for(let i=0;i<16;i++){const y=300+R(i)*1100,x=1300-((t*3300+R(i+5)*1900)%1900);g.beginPath();g.moveTo(x,y);g.lineTo(x+260,y);g.stroke()}},7,t);drama();rain(t,70,.22);vig(.45)},
// 15 em casa
t=>{const u=t-38.85,en=eo(p(t,39,39.9)),mv=1-p(t,39.6,39.95);cam(lerp(640,520,eio(p(t,39,40.6))),1090,lerp(1.22,1.05,eio(p(t,38.9,40.6)))+.02*u,()=>{room(t);rect(690,800,320,560,'#2b1d18',6);rect(710,820,280,540,'#527474');g.save();g.beginPath();g.rect(710,820,280,540);g.clip();rain(t,60,.35);g.restore();const dr=eo(p(t,38.85,39.1))*(1+.03*Math.sin(t*3));g.fillStyle='#6b3f2a';g.beginPath();g.moveTo(990,820);g.lineTo(990-280*(1-dr)+60*dr,820-30*dr);g.lineTo(990-280*(1-dr)+60*dr,1360+40*dr);g.lineTo(990,1360);g.fill();
  P(lerp(1020,790,en),1500,1.35,VA,{em:'choro',t,look:-1,pose:'boca',pk:p(t,39.8,40.1),heavy:1,w:mv*1.3,ph:t*13});P(lerp(900,500,en),1530,1.45,LI,{em:'choro',t,look:-.9,pose:'frente',pk:p(t,39.8,40.1),lean:-.06+.02*Math.sin(t*6),heavy:1,w:mv*1.4,ph:t*13+2,talk:talk(t,38.88,42.5)});P(lerp(150,205,eo(p(t,41,42.4))),1530,1.4,MA,{em:t>39.25?(t>41.2?'triste':'medo'):'calma',nosweat:1,look:1,pose:'boca',pk:back(p(t,39.3,39.6))*(1-p(t,41,41.4)),w:.5*win(t,41,42.4),ph:t*6})},2*(1-p(t,38.9,39.4)),t);drama();vig(.4)},
// 16 abraço
t=>{const u=t-42.55,j=eo(p(t,42.55,43.2)),sw=Math.sin(t*1.5)*.018;cam(540,1085,1.1+.13*eio(p(t,42.55,46)),()=>{room(t);const ce=t>45.1?'triste':'choro';P(lerp(840,752,j),1530,1.4,VA,{em:ce,t,look:-.8,lean:-.12*j+sw,heavy:t<44.3});P(lerp(220,315,j),1540,1.45,LI,{em:ce,t,look:.8,lean:.1*j+sw,heavy:t<44.3});P(540,1570,1.6,MA,{em:'triste',look:Math.sin(t*1.3)>0?-.6:.6,pose:'abraco',pk:j,pat:1,tilt:-.06+sw*2,lean:sw,talk:talk(t,42.6,46)})});glow(540,900,700,'rgba(255,180,90,.5)',.33+.04*Math.sin(t*3));drama();vig(.45)},
// 17 cidade
t=>{cam(540,960,lerp(1.25,1.02,eo(p(t,46,48.6))),()=>{night(t);hills(0,'#152a2b','#10211f',640);city(t,46.1);for(let i=0;i<5;i++)for(let j=0;j<4;j++){const k=(t*.3+j/4+i*.13)%1;ell(110+i*215+Math.sin(t+j)*18+k*30,860+(i%3)*150-k*170,12+k*24,9+k*16,`rgba(200,215,205,${.16*(1-k)})`)}});
 [[290,560,330,'VOCÊ VIU?',46.5,52],[780,470,360,'É VERDADE?',47,52],[520,715,430,'UM BICHO ESTRANHO!',47.65,46],[800,860,330,'NOSSA...',48.2,52]].forEach(([x,y,w,s,a,z],i)=>at(x,y+Math.sin(t*3+i)*8,1,()=>bubble(0,0,w,s,p(t,a,a+.22),z),Math.sin(t*2.3+i)*.025));vig(.55);rain(t,20,.1)},
// 18 boato
t=>{const u=t-49.38,sh=win(t,50.55,51,.05)*9;cam(540+u*4,980,1.02+.05*u/5,()=>{sky('#0b171a','#1d3438','#3b5350');clouds(t+30,.85);bolt(850,12,win(t,52.6,53,.09));hills(u*70,'#17302f','#112422',960);for(let i=0;i<6;i++){const x=((i*420-u*430)%2520+2520)%2520-500;rect(x,900,16,400,'#0d1a1b');for(const k of[-1,1])ell(x+8+k*40,905,75,34,'#10211f',Math.sin(t*3+i)*.08)}rect(-300,1290,1700,900,'#222e30');g.fillStyle='#6b7360';for(let i=0;i<9;i++)g.fillRect(((i*260-u*620)%2340+2340)%2340-400,1440,140,12);for(let i=0;i<9;i++)ell(((i*300-u*620)%2700+2700)%2700-500,1520+i%3*50,90,9,'rgba(160,195,190,.12)');const x=lerp(-1000,40,eo(p(t,49.4,50.9)))+Math.sin(t*1.3)*12;truck(x,1350+Math.sin(t*21)*3,t,t>52.7&&!(t%1.3<.1));for(let i=0;i<8;i++){const k=(t*1.6+i/8)%1;ell(x-20-k*170,1300-k*60,16+k*42,12+k*28,`rgba(150,165,155,${.2*(1-k)})`)}},sh+1,t);rain(t,130,.27);vig(.65);flash(.2*win(t,52.6,52.85,.08));const k=p(t,50.4,50.56);if(k>0)at(540,560,lerp(2.6,1,k*k)*(1+.012*Math.sin(t*5)),()=>{g.globalAlpha=k;g.strokeStyle=C.red;g.lineWidth=14;g.strokeRect(-240,-110,480,220);txt('BOATO?',0,6,170,C.red);g.globalAlpha=1},-.1+.012*Math.sin(t*3))},
// 19 parte 2
t=>{g.fillStyle=C.red;g.fillRect(-300,-300,W+600,H+600);for(let i=0;i<18;i++){g.fillStyle='rgba(0,0,0,.09)';g.beginPath();g.moveTo(540,820);const a=i*Math.PI/9+t*.5;g.lineTo(540+Math.cos(a)*1900,820+Math.sin(a)*1900);g.lineTo(540+Math.cos(a+.17)*1900,820+Math.sin(a+.17)*1900);g.fill()}const a=p(t,54.5,54.72),b=p(t,55.2,55.42);if(a>0)at(540,560,back(a),()=>txt('CONTINUA NA',0,0,110,C.ink),-.04+.02*Math.sin(t*4));at(540,820,lerp(2.2,1,eo(b))*(1+.025*Math.sin(t*7)),()=>{if(b>0){g.globalAlpha=b;txt('PARTE 2',0,0,320,C.cream,{k:26});g.globalAlpha=1}},-.04)},
// 20 pergunta
t=>{const u=t-56.42;cam(540,1010,1+.17*eio(p(t,56.42,61.25)),()=>{night(t);wall(800,440);ET(540,1290,.95,t,{dark:.52,eyes:(t%2.3<.12)?.1:1,tilt:.1*Math.sin(t*.9)});grass(1270,130,120,'#10211f',t,0,1.3);fog(t,1310,.07);grass(1400,220,90,'#091416',t,0,1.7)});rain(t,50,.15);vig(.75);
 if(t<59){const k=p(t,57.72,57.95);if(k>0)at(540,440,back(k)*(1+.012*Math.sin(t*4))*(1-p(t,58.85,59)),()=>{txt('SE FOSSE',0,-125,140,C.cream,{k:22});txt('VOCÊ ALI...',0,80,160,C.ocre,{k:22})})}
 const a=p(t,59.2,59.42),b=p(t,59.95,60.17);if(a>0)at(285,480+Math.sin(t*3)*8,back(a),()=>{rect(-225,-125,450,250,C.ocre,26);txt('CORRIA',0,5,140,C.ink)},-.05+.015*Math.sin(t*4));if(b>0){at(800,480-Math.sin(t*3)*8,back(b),()=>{rect(-235,-125,470,250,C.red,26);txt('CHEGAVA',0,-45,96,C.cream);txt('PERTO',0,55,96,C.cream)},.05-.015*Math.sin(t*4));at(540,680,back(b),()=>txt('OU',0,0,90,C.cream,{k:16}))}},
// 21 comenta
t=>{const u=t-61.25;cam(540,1080,1+.1*u,()=>{night(t);wall(560,900);ET(540,1470,1.45,t,{dark:.4,eyes:t>62.3&&t<62.42?.1:1,tilt:lerp(0,.2,eio(p(t,61.4,62.1)))});grass(1430,150,100,'#0b1818',t,0,1.5);fog(t,1440,.07)});rain(t,50,.15);vig(.75);const k=p(t,61.42,61.65),n=Math.abs(Math.sin(t*6))*12;if(k>0)at(540,420,back(k)*(1+.03*Math.sin(t*8)),()=>{rect(-330,-80,660,160,C.cream,80);txt('COMENTA AÍ',-34,5,104,C.ink);limb([[255,-34+n],[255,24+n]],14,C.red);limb([[231,4+n],[255,28+n]],14,C.red);limb([[279,4+n],[255,28+n]],14,C.red)})}];
// transições: [tipo,duração] na entrada da cena i+1
const TR=[['cut'],['whip',.3,-1],['in',.36],['in',.4],['whip',.3,-1],['cut'],['cut'],['punch',.2],['in',.34],['cut'],['in',.34],['out',.26],['cut'],['whip',.3,1],['in',.36],['out',.44],['whip',.3,-1],['drop',.24],['iris',.4],['in',.3]];
const mk=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c.getContext('2d')},A=mk(),B=mk();
function paint(ctx,i,t){g=ctx;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=C.ink;g.fillRect(0,0,W,H);g.save();SC[i](t);g.restore();g.globalAlpha=1;g=G}
function put(ctx,z,a,x=0,y=0){G.globalAlpha=a;G.drawImage(ctx.canvas,540-540*z+x,900-900*z+y,W*z,H*z);G.globalAlpha=1}
const CAP=[[0,1.7,'Três jovens cortaram caminho'],[1.7,3.6,'por um *terreno baldio.*'],[3.75,5.6,'O que elas dizem ter visto ali'],[5.65,8.55,'virou um dos maiores *mistérios* do Brasil.'],[8.85,10.2,'Vinte de janeiro'],[10.2,12.2,'de *1996.*'],[12.35,13.2,'*Varginha,*'],[13.2,14.45,'sul de Minas.'],[14.65,16.75,'Liliane, Valquíria e Kátia'],[16.8,18.65,'estavam a pé, *perto de casa.*'],[18.8,20.05,'— Vamos por aqui, gente!'],[20.05,21.28,'*É mais rápido!*'],[21.35,23.25,'E aí, perto do muro...'],[23.42,24.5,'elas *travaram.*'],[24.6,25.65,'— Gente...'],[25.72,26.85,'— *o que é aquilo?*'],[26.95,28.65,'Tinha *alguma coisa* ali.'],[28.75,29.75,'*Agachada.*'],[29.95,32.05,'Elas contam que a pele *brilhava.*'],[32.15,34.5,'Que a cabeça tinha uns *relevos estranhos.*'],[34.65,35.85,'E que os olhos...'],[35.93,37.1,'eram *vermelhos.*'],[37.18,38.85,'— *Corre! Corre!*'],[38.9,40.2,'— Mãe!'],[40.2,42.5,'— Mãe, a gente viu *um bicho!*'],[42.6,44.8,'— Calma, filha... respira.'],[44.88,46,'— *Eu acredito em você.*'],[46.15,49.35,'Logo, a *cidade inteira* só falava disso.'],[49.5,51,'E vieram os *boatos:*'],[51.05,52.7,'diziam que o *Exército*'],[52.7,54.38,'tinha capturado a criatura.'],[54.5,56.4,'Mas isso é na *parte dois.*'],[56.58,57.65,'Agora me diz:'],[57.7,59.1,'se fosse *você* ali...'],[59.18,59.9,'*corria,*'],[59.9,61.3,'ou *chegava mais perto?*'],[61.42,63.4,'*Comenta aí!*']];
function caps(t){const c=CAP.find(c=>t>=c[0]&&t<c[1]);if(!c)return;const Z=68,ws=[];let hi=0;for(let w of c[2].split(' ')){if(w[0]=='*')hi=1;ws.push([w.replace(/\*/g,''),hi]);if(w.endsWith('*'))hi=0}g.font=Z+'px "Archivo Black"';const sp=20,L=[[]];let lw=0;for(const w of ws){const m=g.measureText(w[0]).width;if(lw+m>860&&L.at(-1).length){L.push([]);lw=0}L.at(-1).push([...w,m]);lw+=m+sp}
 let n=0;L.forEach((l,i)=>{let x=540-l.reduce((a,w)=>a+w[2]+sp,-sp)/2;const y=1545+(i-(L.length-1)/2)*88;for(const w of l){const k=p(t,c[0]+n*.05,c[0]+n*.05+.12);n++;if(k>0)at(x+w[2]/2,y+(1-k)*14,lerp(.8,1,back(k))*(w[1]?1+.018*Math.sin(t*7):1),()=>txt(w[0],0,0,Z,w[1]?'#ffc247':'#fff',{f:'Archivo Black',k:20,kc:'#070d0f'}));x+=w[2]+sp}})}
function draw(t){T=t;let i=0;while(i<20&&t>=C_[i+1])i++;let j=-1,k=0;for(const q of[i-1,i])if(q>=0&&q<20&&TR[q][0]!='cut'){const d=TR[q][1],v=(t-C_[q+1]+d/2)/d;if(v>0&&v<1){j=q;k=v}}
 G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;
 if(j<0){paint(A,i,t);G.drawImage(A.canvas,0,0)}else{const[ty,,di]=TR[j],e=eio(k);G.fillStyle=C.ink;G.fillRect(0,0,W,H);
  if(ty=='whip'){paint(A,j,t);paint(B,j+1,t);const v=Math.sin(k*Math.PI)*34;for(let s=0;s<6;s++){const o=(s-2.5)*v/2,a=1/(s+1);put(A,1,a,di*e*W+o);put(B,1,a,di*(e-1)*W+o)}}
  else if(ty=='in'){paint(A,j,t);paint(B,j+1,t);put(A,1+e*1.5,1);put(B,lerp(.72,1,eo(k))+.0,cl((k-.35)/.5))}
  else if(ty=='out'){paint(A,j,t);paint(B,j+1,t);put(B,lerp(1.5,1,eo(k)),1);put(A,lerp(1,.45,e),1-cl((k-.25)/.55))}
  else if(ty=='punch'){paint(A,i,t);put(A,1+Math.sin(k*Math.PI)*.22,1)}
  else if(ty=='drop'){paint(A,j,t);paint(B,j+1,t);put(A,1,1);put(B,1,1,0,-(1-k*k)*H)}
  else if(ty=='iris'){paint(A,j,t);paint(B,j+1,t);put(A,1,1);G.save();G.beginPath();G.arc(540,900,e*1450,0,7);G.clip();put(B,1,1);G.restore()}}
 g=G;g.fillStyle='rgba(255,255,255,.035)';const f=Math.floor(t*12);for(let n=0;n<240;n++)g.fillRect(R(n+f*7.3)*W,R(n*1.7+f*3.1)*H,3,3);caps(t);const o=p(t,63.05,63.4);if(o){g.fillStyle=`rgba(5,9,11,${o})`;g.fillRect(0,0,W,H)}}
const st={_t:0,get t(){return this._t},set t(v){this._t=v;draw(v)}};
const tl=gsap.timeline({paused:true});tl.fromTo(st,{t:0},{t:63.4,duration:63.4,ease:'none'},0);
window.__timelines=window.__timelines||{};window.__timelines.main=tl;draw(0);document.fonts.load('60px Anton').then(()=>document.fonts.load('60px "Archivo Black"')).then(()=>draw(st._t));

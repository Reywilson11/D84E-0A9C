const cz0=(h,k=.38,T_=[16,44,58])=>{const n=parseInt(h.slice(1),16);return'#'+[n>>16,n>>8&255,n&255].map((v,i)=>(lerp(v,T_[i],k)|0).toString(16).padStart(2,'0')).join('')};

const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v, ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)}, L=(a,b,t)=>a+(b-a)*t;
const $=s=>document.querySelector(s);
/* a new scene comes up over the old one and pulls into focus; the old one stays under it, so the picture never dips to black */
function vis(el,t,a,b,c,d){const i=a===null?1:ss(a,b,t),on=t>=(a===null?-99:a)&&(d===null||t<=d);el.style.opacity=on?i:0;el.style.visibility=on&&i>.002?'visible':'hidden';el.style.zIndex=i<1?3:(c!==null&&t>c?1:2);const f=(1-i)*10;el.style.filter=f>.15?`blur(${f.toFixed(2)}px)`:'none'}
/* place an image so that point (px,py) of it sits at the middle of the frame, w = width on screen */
function cam(el,iw,ih,px,py,w){const k=w/iw,x=480-px*w,y=600-py*ih*k;el.style.width=iw+'px';el.style.height=ih+'px';el.style.transform=`translate(${x.toFixed(3)}px,${y.toFixed(3)}px) scale(${k.toFixed(6)})`}
function line(el,t,a,b,c,d,rise=16){const i=ss(a,b,t),o=ss(c,d,t),v=i*(1-o);el.style.opacity=v;el.style.transform=`translateY(${((1-i)*rise-o*rise*.6).toFixed(2)}px)`;const f=(1-v)*5;el.style.filter=f>.15?`blur(${f.toFixed(2)}px)`:'none'}

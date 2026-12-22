
/* On The Way To Winning: the road scene. Shared by the case study hero and the film.
   makeRoad(wD, tD) -> { render(ctx, W, H, s), layout(W, H), skyTop(s) }
   s = { dawn, day, rise, gap, words, travel, cap, capA, tag, tagA, grain }
*/
function makeRoad(wD, tD){
  var PW = new Path2D(wD), PT = new Path2D(tD);
  var INK=[11,11,11], PAPER=[255,255,255], SAND=[234,222,210], SAND2=[246,241,235], SAND3=[221,207,191], BRONZE=[122,105,87], WARM=[58,50,43];
  function cl(v,a,b){return v<a?a:v>b?b:v}
  function mix(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
  function rgba(c,a){return "rgba("+Math.round(c[0])+","+Math.round(c[1])+","+Math.round(c[2])+","+(a==null?1:+a.toFixed(4))+")"}
  function via(a,m,b,t){return t<0.5?mix(a,m,t*2):mix(m,b,(t-0.5)*2)}
  function ease(t){t=cl(t,0,1);return t*t*(3-2*t)}
  function eo(t){t=cl(t,0,1);return 1-Math.pow(1-t,3)}

  function layout(W,H,o){
    var portrait = H > W*0.9;
    var y0 = o&&o.y0 ? o.y0 : H*(portrait?0.6:0.585);
    var lw = o&&o.lw ? o.lw : Math.min(W*(portrait?0.9:0.7), H*(portrait?0.9:1.3));
    var k = lw/1103, lh = 385*k;
    return {W:W,H:H,cx:W/2,y0:y0,lw:lw,k:k,lh:lh,lx:W/2-lw/2,ly:y0-195*k,
      Rb:Math.max(W*(portrait?0.62:0.36),170)*(o&&o.rb?o.rb:1), gh:H-y0, portrait:portrait};
  }
  function skyTop(s){ return mix(via(INK,[96,80,66],SAND2,ease(s.morn||0)),PAPER,ease(s.day||0)); }

  var noise=null;
  function grainTile(){
    if(noise) return noise;
    noise=document.createElement("canvas"); noise.width=noise.height=256;
    var c=noise.getContext("2d"), d=c.createImageData(256,256), seed=7;
    for(var i=0;i<d.data.length;i+=4){ seed=(seed*16807)%2147483647; var v=seed%255; d.data[i]=d.data[i+1]=d.data[i+2]=v; d.data[i+3]=255; }
    c.putImageData(d,0,0); return noise;
  }

  function render(ctx,W,H,s){
    var L=layout(W,H,s.o), cx=L.cx, y0=L.y0, k=L.k;
    var dawn=ease(s.dawn||0), day=ease(s.day||0), rise=eo(s.rise||0), gap=ease(s.gap||0), words=ease(s.words||0);
    var night=1-dawn;

    var morn=ease(s.morn||0);
    /* sky: ink night, bronze dawn, sand morning, paper day */
    var top=mix(via(INK,[96,80,66],SAND2,morn),PAPER,day);
    var hor=mix(via(mix([20,18,16],WARM,dawn),[176,148,120],SAND,morn),PAPER,day);
    var g=ctx.createLinearGradient(0,0,0,y0);
    g.addColorStop(0,rgba(top)); g.addColorStop(0.5,rgba(mix(top,hor,0.3))); g.addColorStop(1,rgba(hor));
    ctx.fillStyle=g; ctx.fillRect(0,0,W,y0+1);
    if(dawn>0.001){
      var R=Math.max(W,H)*0.62, gk=dawn*(1-morn);
      var gl=ctx.createRadialGradient(cx,y0,0,cx,y0,R);
      gl.addColorStop(0,rgba(BRONZE,0.85*gk));
      gl.addColorStop(0.35,rgba(BRONZE,0.32*gk));
      gl.addColorStop(1,rgba(BRONZE,0));
      ctx.fillStyle=gl; ctx.fillRect(0,0,W,y0+1);
      if(morn>0.001 && day<0.999){
        var gm=ctx.createRadialGradient(cx,y0,0,cx,y0,R*0.8);
        gm.addColorStop(0,rgba(PAPER,0.9*morn*(1-day))); gm.addColorStop(1,rgba(PAPER,0));
        ctx.fillStyle=gm; ctx.fillRect(0,0,W,y0+1);
      }
    }

    /* the W, rising like the sun */
    if(rise>0.001){
      var dy=(1-rise)*200*k;
      ctx.save();
      ctx.translate(L.lx, L.ly+dy); ctx.scale(k,k);
      ctx.fillStyle=rgba(SAND);
      ctx.fill(PW,"evenodd");
      ctx.restore();
    }

    /* ground: always opaque. Ink, then warm, then sand, then paper */
    var ga=1-day;
    var gc=mix(via(mix(INK,[24,21,18],dawn*0.8),[120,100,82],SAND2,morn),PAPER,day);
    if(day<0.999){ ctx.fillStyle=rgba(gc); ctx.fillRect(0,y0,W,H-y0); }
    if(day>0.001){
      /* as day comes the ground clears and the lower half of the W shows */
      ctx.save(); ctx.beginPath(); ctx.rect(0,y0,W,H-y0); ctx.clip();
      ctx.fillStyle=rgba(PAPER,day); ctx.fillRect(0,y0,W,H-y0);
      ctx.globalAlpha=day; ctx.translate(L.lx,L.ly); ctx.scale(k,k); ctx.fillStyle=rgba(SAND); ctx.fill(PW,"evenodd");
      ctx.restore();
      var fl=ctx.createRadialGradient(cx,H*1.04,0,cx,H*1.04,Math.max(W*0.6,H*0.7));
      fl.addColorStop(0,rgba(SAND2,day*0.9)); fl.addColorStop(1,rgba(SAND2,0));
      ctx.fillStyle=fl; ctx.fillRect(0,y0,W,H-y0);
    }

    /* the road */
    if(ga>0.001){
      var Rb=L.Rb, gh=L.gh, lc=mix(SAND,INK,morn);
      ctx.save(); ctx.globalAlpha=ga;
      var rg=ctx.createLinearGradient(0,y0,0,H);
      var lit=0.10+0.55*dawn+0.35*morn;
      rg.addColorStop(0,rgba(SAND,0)); rg.addColorStop(0.35,rgba(SAND,lit*0.55)); rg.addColorStop(1,rgba(SAND,Math.min(1,lit)));
      ctx.fillStyle=rgba(via(mix([18,16,14],[40,35,30],dawn),[150,128,106],SAND2,morn));
      ctx.beginPath(); ctx.moveTo(cx-Rb,H); ctx.lineTo(cx,y0); ctx.lineTo(cx+Rb,H); ctx.closePath(); ctx.fill();
      ctx.fillStyle=rg; ctx.fill();
      ctx.strokeStyle=rgba(lc,0.10+0.06*dawn); ctx.lineWidth=1;
      [2.1,3.6].forEach(function(m){ctx.beginPath();ctx.moveTo(cx-Rb*m,H);ctx.lineTo(cx,y0);ctx.moveTo(cx+Rb*m,H);ctx.lineTo(cx,y0);ctx.stroke();});
      ctx.strokeStyle=rgba(lc,0.75+0.25*morn); ctx.lineWidth=Math.max(1.2,W/1100);
      ctx.beginPath(); ctx.moveTo(cx-Rb,H); ctx.lineTo(cx,y0); ctx.lineTo(cx+Rb,H); ctx.stroke();
      var tr=s.travel||0, P=1.1, Ld=0.45, dw=Rb*0.022, z, z2, n;
      for(n=Math.ceil((tr+1-Ld)/P); ; n++){
        z=n*P-tr; if(z>60) break; z2=z+Ld; if(z2<1) continue;
        var za=Math.max(z,0.6);
        ctx.fillStyle=rgba(lc,cl(3.2/za,0,1)*0.95);
        ctx.beginPath();
        ctx.moveTo(cx-dw/za,y0+gh/za); ctx.lineTo(cx+dw/za,y0+gh/za);
        ctx.lineTo(cx+dw/z2,y0+gh/z2); ctx.lineTo(cx-dw/z2,y0+gh/z2); ctx.closePath(); ctx.fill();
      }
      var P2=2.2, ph=gh*0.72;
      for(n=Math.ceil((tr+0.55)/P2); ; n++){
        z=n*P2-tr; if(z>60) break; if(z<0.55) continue;
        var a=cl(2.4/z,0,0.9);
        ctx.strokeStyle=rgba(lc,a); ctx.lineWidth=Math.max(0.6,2.6*W/1440/z);
        [-1,1].forEach(function(sd){
          var x=cx+sd*Rb*1.42/z, yb=y0+gh/z, top=yb-ph/z;
          ctx.beginPath(); ctx.moveTo(x,yb); ctx.lineTo(x,top); ctx.stroke();
          if(sd===1 && n%4===2){
            var sz=gh*0.20/z, sy=top-sz*0.55;
            ctx.save(); ctx.translate(x,sy); ctx.rotate(Math.PI/4);
            ctx.fillStyle=rgba(lc,a); ctx.fillRect(-sz/2,-sz/2,sz,sz);
            ctx.restore();
            ctx.save(); ctx.translate(x-sz*0.30,sy-sz*0.19); var ws=sz*0.6/571; ctx.scale(ws,ws); ctx.translate(-266,-9);
            ctx.fillStyle=rgba(mix(INK,PAPER,morn),a); ctx.fill(PW,"evenodd"); ctx.restore();
          }
        });
      }
      ctx.restore();
    }

    /* the horizon becomes the rules */
    var th=Math.max(1, 1+(6*k-1)*ease(Math.max(day,morn*0.6)));
    var hc=mix(SAND,INK,morn), ha=0.30+0.70*Math.max(morn,day);
    var half=gap*369*k;
    ctx.fillStyle=rgba(hc,ha);
    if(half<0.5){ ctx.fillRect(0,y0-th/2,W,th); }
    else { ctx.fillRect(0,y0-th/2,cx-half,th); ctx.fillRect(cx+half,y0-th/2,W-(cx+half),th); }

    /* the words land last */
    if(words>0.001){
      ctx.save(); ctx.globalAlpha=words;
      ctx.translate(L.lx, L.ly+(1-words)*10*k); ctx.scale(k,k);
      ctx.fillStyle=rgba(INK); ctx.fill(PT,"evenodd");
      ctx.restore();
    }

    /* the before, one line at a time */
    if(s.cap && s.capA>0.001){
      var fs=Math.round(Math.min(W*(L.portrait?0.068:0.046), H*0.075));
      ctx.save(); ctx.globalAlpha=cl(s.capA,0,1);
      ctx.font="italic 400 "+fs+"px 'Playfair Display', Georgia, serif";
      ctx.textAlign="center"; ctx.textBaseline="alphabetic";
      ctx.fillStyle=rgba(mix(SAND,INK,morn));
      var lines=wrap(ctx,s.cap,W*(L.portrait?0.84:0.8));
      var lh2=fs*1.18, ys=(s.o&&s.o.capY?s.o.capY:(L.portrait?y0*0.42:y0*0.40))-(lines.length-1)*lh2/2 + (1-cl(s.capA,0,1))*fs*0.25;
      for(var i=0;i<lines.length;i++) ctx.fillText(lines[i],cx,ys+i*lh2);
      ctx.restore();
    }
    /* the end line */
    if(s.tag && s.tagA>0.001){
      var ts=Math.round(Math.max(11, L.lw*0.0205));
      ctx.save(); ctx.globalAlpha=cl(s.tagA,0,1);
      ctx.font="500 "+ts+"px Montserrat, Inter, Arial, sans-serif";
      if("letterSpacing" in ctx) ctx.letterSpacing=(ts*0.42)+"px";
      ctx.textAlign="center"; ctx.fillStyle=rgba(BRONZE);
      ctx.fillText(s.tag.toUpperCase(), cx+(("letterSpacing" in ctx)?ts*0.21:0), y0+L.lh*0.72);
      ctx.restore();
    }
    if(s.grain){
      ctx.save(); ctx.globalAlpha=s.grain; ctx.globalCompositeOperation="overlay";
      var pat=ctx.createPattern(grainTile(),"repeat"); ctx.fillStyle=pat; ctx.fillRect(0,0,W,H);
      ctx.restore();
    }
  }
  function wrap(ctx,text,max){
    var w=text.split(" "), out=[], line="";
    for(var i=0;i<w.length;i++){ var t=line?line+" "+w[i]:w[i]; if(ctx.measureText(t).width>max && line){out.push(line); line=w[i];} else line=t; }
    if(line) out.push(line); return out;
  }
  return {render:render, layout:layout, skyTop:skyTop, ease:ease};
}

/* the before, from the site */
var ROAD_LINES=["The early losses.","The empty rooms.","The bets nobody believed in.","The cuts, the injuries and the 5am workouts nobody saw.","The garage, the first customer and the near misses.","The moments before it worked."];

/* hero: p in [0,1] -> scene state */
function roadState(p){
  function ss(a,b,x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x)}
  var s={travel:p*17, dawn:ss(0.40,0.74,p), rise:ss(0.58,0.88,p), morn:ss(0.76,0.89,p), day:ss(0.87,0.945,p), gap:ss(0.93,0.97,p), words:ss(0.955,1,p)};
  var a=0.03,b=0.65,n=ROAD_LINES.length,seg=(b-a)/n,i=Math.floor((p-a)/seg);
  if(p>=a && i>=0 && i<n){ var f=(p-a-i*seg)/seg; s.cap=ROAD_LINES[i]; s.capA=Math.min(1,f/0.22,(1-f)/0.22); s.idx=i; }
  return s;
}

/* On The Way To Winning: the road, lit. A WebGL scene with a 2D overlay for the crisp parts.
   makeRoadGL(wD, tD) -> { render(ctx, W, H, s), skyTop(s), layout } or null when WebGL is missing.
   s = { dawn, morn, day, rise, gap, words, travel, cap, capA, tag, tagA, o, sc, t }
*/
function makeRoadGL(wD, tD){
  var glc=document.createElement("canvas"), gl=null;
  try{ gl=glc.getContext("webgl",{premultipliedAlpha:false,antialias:false,preserveDrawingBuffer:true}); }catch(e){}
  if(!gl) return null;
  var PW=new Path2D(wD), PT=new Path2D(tD);
  function cl(v,a,b){return v<a?a:v>b?b:v}
  function ease(t){t=cl(t,0,1);return t*t*(3-2*t)}
  function eo(t){t=cl(t,0,1);return 1-Math.pow(1-t,3)}

  var VS="attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
  var FS=[
"precision highp float;",
"uniform vec2 R;uniform float T,G,trav,dawn,morn,day,hy,cx,Rb,SS;uniform vec4 TR;uniform vec2 SC;uniform sampler2D WT;",
"float h11(float n){return fract(sin(n*12.9898)*43758.5453);}",
"float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
"float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h11(i),h11(i+1.),f);}",
"float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+vec2(1.,1.)),f.x),f.y);}",
"float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n2(p);p=p*2.03+vec2(17.1,9.2);a*=.5;}return v;}",
"float f1(float x){return .55*n1(x)+.3*n1(x*2.1+7.)+.15*n1(x*4.3+3.);}",
"vec3 W3(vec2 fc){vec2 t=(fc-TR.xy)/TR.zw;if(t.x<0.||t.x>1.||t.y<0.||t.y>1.)return vec3(0.);return texture2D(WT,t).rgb;}",
"void main(){",
" vec2 fc=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);float x=fc.x,y=fc.y,H=R.y,Wd=R.x;",
" float u=(x-cx)/H; float nite=1.-dawn;",
" vec3 hc=vec3(1.,.84,.62);",
/* sky */
" float t=clamp(y/hy,0.,1.);",
" vec3 skyN=mix(vec3(.018,.019,.026),vec3(.075,.064,.058),pow(t,2.6));",
" vec3 skyD=mix(mix(vec3(.045,.04,.042),vec3(.24,.17,.12),smoothstep(.05,.75,t)),vec3(.86,.62,.40),pow(smoothstep(.5,1.,t),1.5));",
" vec3 skyM=mix(vec3(.90,.84,.76),vec3(1.,.90,.76),pow(t,1.3));",
" vec3 hor=mix(mix(vec3(.075,.064,.058),vec3(.86,.62,.40),dawn),vec3(1.,.90,.76),morn);",
" vec3 col=mix(mix(skyN,skyD,dawn),skyM,morn);",
/* sun halo, centered on the W */
" vec2 dv=(fc-SC)/SS; float dist=length(dv*vec2(.8,1.3));",
" float halo=exp(-dist*2.6)*.5+exp(-dist*.8)*.2;",
/* ridges */
" float rf=hy-H*(.010+.032*f1(u*2.2+1.7));",
" float rm=hy-H*(.003+.014*f1(u*4.2+8.3));",
" if(y<hy){",
"  float cm=fbm(vec2(u*1.3+3.1,y/H*7.5)); float cmask=smoothstep(.52,.78,cm)*smoothstep(.02,.3,t)*(1.-smoothstep(.62,.9,t));",
"  vec3 ccol=mix(col*1.25+.01,mix(vec3(.96,.72,.50),vec3(1.,.97,.92),morn),.55*max(dawn,morn));",
"  col=mix(col,ccol,cmask*(.25+.45*dawn)*(1.-day));",
/* stars */
"  float cs=H*.011; vec2 cid=floor(fc/cs); float r=h21(cid); vec2 sp=(cid+.2+.6*vec2(h21(cid+3.1),h21(cid+7.7)))*cs;",
"  float sd=length(fc-sp); float tw=.6+.4*sin(T*(1.+3.*r)+r*40.);",
"  float st=0.; if(r>.955) st=exp(-sd*sd/(.45+(r-.955)*30.))*tw*(.5+.5*h21(cid+1.3));",
"  col+=vec3(.95,.92,.86)*st*nite*(1.-t*.85)*(1.-morn);",
"  col+=hc*halo*(.6*dawn+.25*morn)*(1.-day);",
/* the W and its rays */
"  vec3 wt=W3(fc)*step(y,rf);",
"  if(y<rf){",
"   col+=hc*(wt.g*.22+wt.b*.22)*(1.-wt.r)*dawn*(1.-morn*.5)*(1.-day);",
"   float wv=clamp((fc.y-(SC.y-SS*.32))/(SS*.64),0.,1.); vec3 lumW=mix(vec3(1.,.97,.90),vec3(1.,.86,.66),wv);",
"   vec3 wc=mix(vec3(.918,.871,.824),lumW,dawn*(1.-morn*.85));",
"   col=mix(col,wc,wt.r);",
"  }",
"  vec2 p=fc; vec2 d=(SC-fc)/40.; float il=1.,acc=0.;",
"  for(int i=0;i<40;i++){p+=d; float m=W3(p).r; m*=step(p.y,rf); acc+=m*il; il*=.93;}",
"  float ang=atan(fc.y-SC.y,fc.x-SC.x); float stk=.45+.55*n1(ang*22.+4.)*(.6+.4*n1(ang*57.+1.));",
"  col+=hc*acc/40.*1.9*stk*dawn*(1.-morn*.7)*(1.-day)*smoothstep(0.,.2,t)*(1.-wt.r);",
/* dunes */
"  float far=smoothstep(rf-.8,rf+.8,y), mid=smoothstep(rm-.8,rm+.8,y);",
"  vec3 dfar=mix(mix(vec3(.05,.045,.042),mix(hor,vec3(.30,.22,.16),.55),dawn),mix(vec3(.88,.78,.66),vec3(.96,.88,.76),.3),morn);",
"  vec3 dmid=mix(mix(vec3(.032,.029,.027),vec3(.17,.125,.095),dawn),vec3(.80,.70,.59),morn);",
"  float rim=exp(-max(y-rf,0.)/1.6)*far*(dawn*.8+morn*.3)*(1.-day);",
"  col=mix(col,dfar+hc*rim*.6,far); col=mix(col,dmid,mid);",
" } else {",
/* ground */
"  float dy=max(y-hy,.5); float gh=H-hy; float z=gh/dy; float X=(x-cx)/Rb*z; float Zw=z+trav;",
"  float fx=z/Rb, fz=z*z/gh;",
"  float hl=exp(-z*.22)*(1.-smoothstep(.5,2.2,abs(X)/(1.+z*.06)))*nite;",
"  vec3 gN=vec3(.03,.027,.024), gD=vec3(.20,.15,.11), gM=vec3(.88,.80,.70);",
"  vec3 g=mix(mix(gN,gD,dawn),gM,morn);",
"  float rip=n2(vec2(X*.28,Zw*1.4))*.6+n2(vec2(X*1.1,Zw*5.))*.4; float ra=1./(1.+fz*4.);",
"  g*=1.+(rip-.5)*.35*ra;",
"  g+=vec3(.95,.8,.6)*hl*.16;",
"  vec3 c=g;",
"  if(abs(X)<1.12){",
"   vec3 aN=vec3(.04,.038,.036), aD=vec3(.14,.12,.105), aM=vec3(.62,.56,.50);",
"   vec3 a=mix(mix(aN,aD,dawn),aM,morn);",
"   float gr=.6*n2(vec2(X*190.,Zw*190.))+.4*n2(vec2(X*60.,Zw*60.)); float ga=1./(1.+fx*190.+fz*120.);",
"   a*=1.+(gr-.5)*.32*ga;",
"   float fres=smoothstep(1.2,22.,z);",
"   vec3 refl=mix(hor,hc,.35)*(.25+.75*dawn);",
"   a=mix(a,refl,fres*(.18+.45*dawn)*(1.-morn*.5));",
"   a+=hc*exp(-X*X*2.)*fres*dawn*.55*(1.-morn*.5);",
"   a+=vec3(.95,.8,.6)*hl*.30;",
"   float shoulder=smoothstep(1.0,1.12,abs(X)); a=mix(a,g,shoulder);",
"   float lit=.22+2.2*hl+1.1*dawn+.6*morn;",
"   vec3 mc=mix(vec3(.918,.871,.824),vec3(.06),morn*.0);",
"   float ed=abs(abs(X)-.93); float ec=clamp((.022-ed)/fx+.5,0.,1.)*min(1.,.044/fx);",
"   float cd=abs(X); float ph=fract(Zw/1.7); float along=smoothstep(0.,.02+fz/1.7,ph)*(1.-smoothstep(.42,.44+fz/1.7,ph));",
"   along=mix(along,.43,smoothstep(.3,1.2,fz)); float dc=clamp((.028-cd)/fx+.5,0.,1.)*min(1.,.056/fx)*along;",
"   float mk=max(ec,dc)*(1.-shoulder); a=mix(a,mc*min(lit,1.6),mk*.92);",
"   c=a;",
"  }",
/* reflective studs */
"  float sx=max(.03,fx*1.4), sz=max(.08,fz*1.6);",
"  float s1z=(fract(Zw/3.4+.5)-.5)*3.4; float s1=0.;",
"  for(int k=0;k<2;k++){float xs=k==0?-.975:.975; float dx=X-xs; s1+=exp(-dx*dx/(sx*sx)-s1z*s1z/(sz*sz));}",
"  float s2z=(fract(Zw/1.7-.72+.5)-.5)*1.7; float s2=exp(-X*X/(sx*sx)-s2z*s2z/(sz*sz));",
"  float sint=(nite*1.35+dawn*.35)*(1.-morn)*(1./(1.+z*.015));",
"  c+=vec3(1.,.72,.42)*(s1+s2*.8)*sint;",
/* haze */
"  float fog=1.-exp(-z*.05); c=mix(c,mix(hor,vec3(.3,.22,.16),.25*dawn*(1.-morn)),fog*.92);",
"  col=c;",
" }",
/* light flood, vignette, grain */
" vec2 vq=(fc-vec2(cx,H*.5))/vec2(Wd,H); float vg=1.-.42*pow(length(vq*vec2(1.,1.25))*1.25,2.2);",
" col*=mix(1.,clamp(vg,0.,1.),.9*(1.-morn));",
" col+=hc*halo*morn*.25*(1.-day)*(1.-W3(fc).r*step(y,hy));",
" col=mix(col,vec3(1.),day);",
" col+=(h21(fc+fract(G*.37)*91.)-.5)*.04*(1.-day*.7);",
" gl_FragColor=vec4(clamp(col,0.,1.),1.);",
"}"].join("\n");

  function sh(type,src){var s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)){console.error(gl.getShaderInfoLog(s));return null}return s}
  var vs=sh(gl.VERTEX_SHADER,VS), fs=sh(gl.FRAGMENT_SHADER,FS); if(!vs||!fs) return null;
  var pr=gl.createProgram(); gl.attachShader(pr,vs); gl.attachShader(pr,fs); gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){console.error(gl.getProgramInfoLog(pr));return null}
  gl.useProgram(pr);
  var buf=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,buf);
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  var loc=gl.getAttribLocation(pr,"p"); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
  var U={}; ["R","T","G","trav","dawn","morn","day","hy","cx","Rb","SS","TR","SC","WT"].forEach(function(n){U[n]=gl.getUniformLocation(pr,n)});

  /* the W as a texture: R sharp, G soft glow, B wide glow for the rays */
  var TW=1536, TH=1152, WK=1024/571, PX=256, PY=(TH-367*WK)/2;
  (function(){
    function layer(blur){var c=document.createElement("canvas");c.width=TW;c.height=TH;var x=c.getContext("2d");
      if(blur) x.filter="blur("+blur+"px)"; x.translate(PX,PY); x.scale(WK,WK); x.translate(-266,-9); x.fillStyle="#fff"; x.fill(PW,"evenodd"); return x.getImageData(0,0,TW,TH).data;}
    var a=layer(0), b=layer(34), c=layer(80), out=new Uint8Array(TW*TH*4);
    for(var i=0;i<out.length;i+=4){out[i]=a[i+3];out[i+1]=Math.min(255,b[i+3]*1.25);out[i+2]=Math.min(255,c[i+3]*1.5);out[i+3]=255;}
    var tex=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,tex);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,TW,TH,0,gl.RGBA,gl.UNSIGNED_BYTE,out);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    gl.uniform1i(U.WT,0);
  })();

  function layout(W,H,o){
    var portrait=H>W*0.9;
    var y0=o&&o.y0?o.y0:H*(portrait?0.6:0.585);
    var lw=o&&o.lw?o.lw:Math.min(W*(portrait?0.9:0.7),H*(portrait?0.9:1.3));
    var k=lw/1103;
    return {W:W,H:H,cx:W/2,y0:y0,lw:lw,k:k,lh:385*k,lx:W/2-lw/2,ly:y0-195*k,Rb:Math.max(W*(portrait?0.62:0.36),170)*(o&&o.rb?o.rb:1),gh:H-y0,portrait:portrait};
  }
  function skyTop(s){var m=ease(s.morn||0),d=ease(s.day||0),n=[5,5,7],mm=[242,235,222];return [n[0]+(mm[0]-n[0])*m+(255-(n[0]+(mm[0]-n[0])*m))*d,n[1]+(mm[1]-n[1])*m+(255-(n[1]+(mm[1]-n[1])*m))*d,n[2]+(mm[2]-n[2])*m+(255-(n[2]+(mm[2]-n[2])*m))*d];}

  function render(ctx,W,H,s){
    var L=layout(W,H,s.o), k=L.k;
    var dawn=ease(s.dawn||0), morn=ease(s.morn||0), day=ease(s.day||0), rise=eo(s.rise||0), gap=ease(s.gap||0), words=ease(s.words||0);
    var sc=s.sc||Math.min(1,1150/W), gw=Math.max(2,Math.round(W*sc)), gh=Math.max(2,Math.round(H*sc)); sc=gw/W;
    if(glc.width!==gw||glc.height!==gh){glc.width=gw;glc.height=gh;}
    gl.viewport(0,0,gw,gh);
    var dy=(1-rise)*215*k;
    var wx0=L.lx+266*k, wy0=L.ly+9*k+dy, ww=571*k, sS=ww/1024;
    gl.uniform2f(U.R,gw,gh); gl.uniform1f(U.T,s.t||0); gl.uniform1f(U.G,s.g==null?(s.t||0):s.g); gl.uniform1f(U.trav,s.travel||0);
    gl.uniform1f(U.dawn,dawn); gl.uniform1f(U.morn,morn); gl.uniform1f(U.day,day);
    gl.uniform1f(U.hy,L.y0*sc); gl.uniform1f(U.cx,L.cx*sc); gl.uniform1f(U.Rb,L.Rb*sc); gl.uniform1f(U.SS,ww*sc);
    gl.uniform4f(U.TR,(wx0-PX*sS)*sc,(wy0-PY*sS)*sc,TW*sS*sc,TH*sS*sc);
    gl.uniform2f(U.SC,(wx0+ww/2)*sc,(wy0+367*k*0.5)*sc);
    gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    ctx.save(); ctx.imageSmoothingEnabled=true; ctx.imageSmoothingQuality="high"; ctx.drawImage(glc,0,0,W,H); ctx.restore();

    var cx=L.cx, y0=L.y0, nite=1-dawn;
    /* roadside reflector posts: twin rows of amber points running to the horizon */
    if(day<0.999){
      var tr=s.travel||0, P=4.4, gh2=L.gh;
      ctx.save(); ctx.globalAlpha=1-day;
      for(var n=Math.ceil((tr+0.6)/P);;n++){
        var z=n*P-tr; if(z>70) break; if(z<0.6) continue;
        var yb=y0+gh2/z, ph=gh2*0.42/z, a=Math.min(1,3.2/z);
        [-1,1].forEach(function(sd){
          var x=cx+sd*L.Rb*1.55/z;
          ctx.strokeStyle="rgba("+(nite>0.5?"40,36,32":"20,18,16")+","+(a*(0.5+0.5*morn)*(0.4+0.6*dawn))+")";
          ctx.lineWidth=Math.max(0.7,2.4*W/1440/z); ctx.beginPath(); ctx.moveTo(x,yb); ctx.lineTo(x,yb-ph); ctx.stroke();
          var r=Math.max(0.8,3.2*W/1440/z), gi=(nite*0.95+dawn*0.35)*(1-morn)*a;
          if(gi>0.01){
            ctx.globalCompositeOperation="lighter";
            var g=ctx.createRadialGradient(x,yb-ph,0,x,yb-ph,r*5);
            g.addColorStop(0,"rgba(255,190,120,"+(0.9*gi)+")"); g.addColorStop(0.25,"rgba(255,160,90,"+(0.35*gi)+")"); g.addColorStop(1,"rgba(255,160,90,0)");
            ctx.fillStyle=g; ctx.fillRect(x-r*5,yb-ph-r*5,r*10,r*10);
            ctx.globalCompositeOperation="source-over";
          }
        });
      }
      ctx.restore();
    }
    /* as the light floods in, the crisp W takes over */
    if(day>0.001){
      ctx.save(); ctx.globalAlpha=day; ctx.translate(L.lx,L.ly+dy); ctx.scale(k,k); ctx.fillStyle="#eaded2"; ctx.fill(PW,"evenodd"); ctx.restore();
    }
    /* the horizon becomes the rules */
    var ra=ease(Math.max(day, morn*0.0));
    if(ra>0.001){
      var th=Math.max(1,6*k), half=gap*369*k;
      ctx.fillStyle="rgba(11,11,11,"+ra+")";
      if(half<0.5) ctx.fillRect(0,y0-th/2,W,th);
      else { ctx.fillRect(0,y0-th/2,cx-half,th); ctx.fillRect(cx+half,y0-th/2,W-(cx+half),th); }
    }
    if(words>0.001){
      ctx.save(); ctx.globalAlpha=words; ctx.translate(L.lx,L.ly+(1-words)*10*k); ctx.scale(k,k); ctx.fillStyle="#0b0b0b"; ctx.fill(PT,"evenodd"); ctx.restore();
    }
    /* the before, one line at a time, lit like the stars */
    if(s.cap && s.capA>0.001){
      var fs=Math.round(Math.min(W*(L.portrait?0.068:0.046),H*0.075)), A=cl(s.capA,0,1);
      ctx.save(); ctx.globalAlpha=A;
      ctx.font="italic 400 "+fs+"px 'Playfair Display', Georgia, serif"; ctx.textAlign="center"; ctx.textBaseline="alphabetic";
      var lines=wrap(ctx,s.cap,W*(L.portrait?0.84:0.78)), lh2=fs*1.18;
      var yc=(s.o&&s.o.capY)?s.o.capY:(L.portrait?y0*0.42:y0*0.38);
      var ys=yc-(lines.length-1)*lh2/2+(1-A)*fs*0.22;
      ctx.shadowColor="rgba(255,214,170,"+(0.35*nite+0.2)+")"; ctx.shadowBlur=fs*0.45;
      ctx.fillStyle=morn>0.5?"#0b0b0b":"#f6ecdf";
      for(var i=0;i<lines.length;i++) ctx.fillText(lines[i],cx,ys+i*lh2);
      ctx.restore();
    }
    if(s.tag && s.tagA>0.001){
      var ts=Math.round(Math.max(11,L.lw*0.0205));
      ctx.save(); ctx.globalAlpha=cl(s.tagA,0,1); ctx.font="500 "+ts+"px Montserrat, Inter, Arial, sans-serif";
      var hasLS=("letterSpacing" in ctx); if(hasLS) ctx.letterSpacing=(ts*0.42)+"px";
      ctx.textAlign="center"; ctx.fillStyle="#7a6957"; ctx.fillText(s.tag.toUpperCase(),cx+(hasLS?ts*0.21:0),y0+L.lh*0.72); ctx.restore();
    }
  }
  function wrap(ctx,text,max){var w=text.split(" "),out=[],line="";for(var i=0;i<w.length;i++){var t=line?line+" "+w[i]:w[i];if(ctx.measureText(t).width>max&&line){out.push(line);line=w[i];}else line=t;}if(line)out.push(line);return out;}
  return {render:render,layout:layout,skyTop:skyTop,ease:ease,gl:true};
}


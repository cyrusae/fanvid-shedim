#version 410
uniform sampler2D relief, billTex, spec; uniform float time, day, fov, doorOpen, sea, song, swash, depth, sunI, pw, ph; uniform vec3 cam, tgt; uniform vec2 sun; uniform vec4 plan, door, bill;
in vec2 uv; out vec4 o;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n2(p);p=p*2.03+7.1;a*=.5;}return s;}
vec3 sunDir(){return normalize(vec3(sun.x,sun.y,1.));}
float sandH(vec2 p){
  float b=(sea-p.y)*.055; b=p.y<sea-6.?.33+.02*(sea-6.-p.y):b;                      // beach falling to the sea
  b+=.35*(fbm(p*.22)-.45)*smoothstep(3.,14.,sea-p.y); b+=.012*n2(p*vec2(1.6,5.))*smoothstep(0.,3.,sea-p.y);
  vec2 q=(p-plan.xy)/plan.zw; if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.)b+=depth*2.*(texture(relief,q).r-.5);
  return b; }
float song1(vec2 p,float d){ float x=clamp(abs(p.x)/max(6.,d*.9+6.),0.,1.),y=(time-max(d,0.)*.28)*24./5700.,v=0.,w=0.; for(int i=-3;i<=3;i++){float g=exp(-float(i*i)/4.);v+=g*texture(spec,vec2(x+float(i)*.022,y+float(i)*.00035)).r;w+=g;} return v/w; }
float waterH(vec2 p){
  float d=p.y-sea; float w=.03*sin(p.y*1.3-time*1.1+p.x*.15)*smoothstep(-1.,4.,d); w+=.02*(n2(p*vec2(.8,2.5)+vec2(0,-time*.6))-.5)*smoothstep(0.,3.,d);
  float s=song>0.?song1(p,d):0.;       // each swell is a moment of the song, receding
  w+=.045*(n2(vec2(p.x*.55+time*.05,time*.22))-.5)*smoothstep(4.,0.,abs(d)); w+=.016*(n2(vec2(p.x*2.3,time*.5))-.5)*smoothstep(2.,0.,abs(d)); return swash+w+song*s*s*.75*smoothstep(1.,7.,d); }
bool calm=false;
vec3 sky(vec3 r,bool hi){
  float y=max(r.y,0.); vec3 S=sunDir(); float a=max(dot(r,S),0.);
  vec3 zen=mix(vec3(.012,.018,.07),mix(vec3(.10,.12,.38),vec3(.20,.42,.72),smoothstep(.5,1.,day)),smoothstep(0.,.55,day));
  vec3 mid=mix(vec3(.06,.05,.16),mix(vec3(.75,.24,.34),vec3(.52,.56,.62),smoothstep(.55,1.,day)),smoothstep(0.,.5,day));
  vec3 hor=mix(vec3(.20,.12,.22),mix(vec3(1.4,.62,.26),vec3(1.25,.86,.5),smoothstep(.5,1.,day)),smoothstep(0.,.5,day));
  vec3 c=mix(hor,mid,smoothstep(0.,.20,y)); c=mix(c,zen,smoothstep(.10,.65,y));
  float cl=smoothstep(.45,.8,fbm(vec2(r.x/(y+.12)*.7+time*.01,1./(y+.12)*.8))); if(!calm)c=mix(c,hor*vec3(1.05,.8,.85),cl*.45*smoothstep(.02,.2,y));
  c+=vec3(1.3,.7,.35)*pow(a,12.)*.35*day*sunI; c+=vec3(1.6,1.,.5)*pow(a,90.)*.7*sunI*day; if(hi)c+=vec3(7.,4.6,2.4)*smoothstep(.9989,.9994,a)*sunI*step(.02,day);
  if(day<.5&&!calm){vec2 g=vec2(atan(r.x,r.z),r.y)*90.; vec2 i=floor(g); float s=h1(i); c+=step(.93,s)*vec3(.9,.95,1.)*smoothstep(.35,.0,length(fract(g)-.5))*(1.-day*2.)*smoothstep(.03,.2,y)*(.6+.4*sin(time*3.+s*90.));}
  return c; }
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
// door: xyz foot centre, w = 1 on. leaf hinged at the left, light in the frame
float sdDoor(vec3 p,out float id){ vec3 q=p-door.xyz; float f=box(q-vec3(0,ph,0),vec3(pw+.09,ph+.09,.07)); f=max(f,-box(q-vec3(0,ph-.02,0),vec3(pw,ph+.01,.3)));
  float a=doorOpen*1.9; vec3 h=q-vec3(-pw,0,0); h.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*h.xz; float l=box(h-vec3(pw,ph,0),vec3(pw-.012,ph-.01,.025)); id=l<f?1.:0.; return min(l,f); }
void main(){
  vec3 f=normalize(tgt-cam),r=normalize(cross(vec3(0,1,0),f)),u=cross(f,r); vec2 s=(uv-.5)*vec2(16./9.,1.)*fov; vec3 rd=normalize(f+s.x*r+s.y*u); vec3 S=sunDir();
  float t=.02,T=140.; int hit=0; float pd=0.;
  for(int i=0;i<150;i++){ vec3 p=cam+rd*t; float hs=p.y<1.6?sandH(p.xz):0.,hw=p.z>sea-9.?waterH(p.xz):-9.; float d=p.y-max(hs,hw); if(p.y>1.6)d=p.y-1.4;
    if(d<.0015*t+.0008){hit=hw>hs?2:1;break;} t+=clamp(d*.55,.004,1.5+t*.15); if(t>T||(rd.y>0.&&p.y>3.))break; }
  if(hit==0&&rd.y<-.0008){hit=2;t=min(cam.y/-rd.y,900.);}
  vec3 c; vec3 p=cam+rd*t; vec3 sc=mix(vec3(.25,.22,.42),mix(vec3(1.5,.72,.36),vec3(1.5,1.2,.85),smoothstep(.5,1.,day)),smoothstep(.05,.5,day)); calm=true; vec3 amb=sky(normalize(vec3(0,.6,-.3)),false)*1.25+.03; calm=false;
  vec3 warm=vec3(2.6,1.7,.8);
  if(hit==0)c=sky(rd,true);
  else if(hit==1){ float e=.006+t*.0012; vec3 n=normalize(vec3(sandH(p.xz-vec2(e,0))-sandH(p.xz+vec2(e,0)),2.*e,sandH(p.xz-vec2(0,e))-sandH(p.xz+vec2(0,e))));
    float sh=1.,tt=.02; vec3 L=normalize(vec3(S.x,max(S.y,.16),S.z)); for(int i=0;i<26;i++){vec3 q=p+L*tt;float d=q.y-sandH(q.xz);sh=min(sh,clamp(d*9./tt*.35+.3,0.,1.));tt+=.012+tt*.16;}
    vec3 al=vec3(.72,.52,.36)*(.85+.3*n2(p.xz*9.)); float wet=smoothstep(.16,.0,p.y-swash-.012); al*=mix(1.,.42,wet);
    c=al*(amb*(.5+.5*n.y)+sc*max(dot(n,L),0.)*sh*1.35*sunI); vec3 R=reflect(rd,n); c+=wet*.4*sky(vec3(R.x,abs(R.y),R.z),false)*pow(1.-max(dot(-rd,n),0.),3.);
    if(door.w>0.){ vec2 q=p.xz-door.xz; float dz=-q.y; if(dz>0.){float o1=smoothstep(0.,1.,doorOpen)*2.*pw; float l=-pw,rr=-pw+o1; float k=1.+dz*.33; float m=smoothstep(0.,.05+dz*.05,q.x-l*k)*smoothstep(0.,.05+dz*.05,rr*k-q.x); c+=al*warm*m*door.w*1.5*exp(-dz*.22)*(.45+.8*clamp(-n.z*3.+.4,0.,1.));} }
  } else { float d=p.z-sea; float e=.02+t*.004; vec3 n=normalize(vec3(waterH(p.xz-vec2(e,0))-waterH(p.xz+vec2(e,0)),2.*e,waterH(p.xz-vec2(0,e))-waterH(p.xz+vec2(0,e))));
    vec2 rp=(n2(vec2(p.x*7.,p.z*11.-time*1.7))-.5)*vec2(.12,.16)+(n2(vec2(p.x*23.,p.z*31.+time*2.3))-.5)*vec2(.10,.12); n=normalize(n+vec3(rp.x,0,rp.y)/(1.+t*.03));
    float fr=.05+.95*pow(1.-max(dot(-rd,n),0.),4.); vec3 R=reflect(rd,n); R.y=abs(R.y); vec3 deep=mix(vec3(.01,.03,.08),mix(vec3(.05,.12,.22),vec3(.04,.26,.32),day),day); float th=p.y-sandH(p.xz);
    c=mix(mix(vec3(.35,.24,.17)*amb*1.6,deep,smoothstep(0.,.5,th)),sky(R,false),clamp(fr,0.,1.)); c+=vec3(3.4,2.1,1.)*pow(max(dot(R,S),0.),220.)*sunI*smoothstep(0.,.3,day)*2.;
    float fo=smoothstep(.035,.0,th)+.6*smoothstep(.62,.75,n2(vec2(p.x*3.,p.z*9.-time)))*smoothstep(2.2,.0,d)*step(0.,th); c=mix(c,(amb*1.2+sc*.6)*vec3(.95),clamp(fo,0.,1.)*.75);
    float sg=song>0.?song1(p.xz,d):0.; float ln=smoothstep(.045,.0,abs(fract(d*.9)-.5))*exp(-t*.06); c+=song*ln*sg*sg*mix(vec3(.2,1.1,1.),vec3(1.6,.6,.25),clamp(abs(p.x)/14.,0.,1.))*1.1*smoothstep(.5,4.,d);
  }
  c=hit>0?mix(c,sky(normalize(vec3(rd.x,.01,rd.z)),false),1.-exp(-t*.012)):c;
  float zt=hit>0?t:1e3;
  if(door.w>0.){ float td=0.; float id; bool H=false; for(int i=0;i<70;i++){float d=sdDoor(cam+rd*td,id); if(d<.002){H=true;break;} td+=d*.9; if(td>60.)break;}
    float tz=(door.z-cam.z)/rd.z; vec3 q=cam+rd*tz-door.xyz; bool in_=tz>0.&&abs(q.x)<pw&&q.y<2.*ph&&q.y>-.1;
    if(in_&&tz<zt&&cam.z<door.z){ vec3 r2=rd; vec3 g=mix(sky(normalize(vec3(rd.x,rd.y+.03,rd.z)),true),c,.65); c=g*1.15+warm*.16*(1.-smoothstep(0.,.9,doorOpen)*.9);}
    if(H&&td<zt){vec3 P=cam+rd*td; c=vec3(.035,.02,.03)+amb*.05; if(id>.5){vec3 q=P-door.xyz; c+=.03*step(.5,n2(vec2(q.y*2.,P.x*40.)));} c+=warm*.22*smoothstep(.07,.0,abs(abs(P.x-door.x)-pw))*smoothstep(0.,.05,doorOpen);} }
  if(bill.w>0.){ float tb=(bill.z-cam.z)/rd.z; if(tb>0.&&tb<zt+.6){vec3 q=cam+rd*tb; vec2 b=vec2((q.x-bill.x)/(bill.w*16./9.)+.5,(q.y-bill.y)/bill.w); if(b.x>0.&&b.x<1.&&b.y>0.&&b.y<1.){vec4 k=texture(billTex,b); c=mix(c,(1.-k.r/max(k.a,.01))*vec3(2.4,1.5,.7)+vec3(.02,.014,.02),k.a);} } }
  o=vec4(c,1);
}

#version 410
// an image, re-laid in grains of coloured sand
uniform sampler2D src, overTex; uniform vec2 res; uniform float time, grain; in vec2 uv; out vec4 o;
vec3 h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
void main(){ vec2 q=uv*res; vec3 C=vec3(0); float A=1.;
 for(int l=0;l<2;l++){ float sc=(l==0?2.1:3.0)*grain; vec2 p=q/sc+float(l)*11.7,ip=floor(p),fp=fract(p); float bd=9.; vec2 bi=ip; vec3 br=vec3(0);
  for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 c=vec2(x,y); vec3 r=h3(vec3(ip+c,float(l)*31.+floor(time*8.)*0.)); vec2 v=c+.2+.6*r.xy-fp; float d=dot(v,v); if(d<bd){bd=d;bi=ip+c+.2+.6*r.xy;br=r;}}
  vec3 s=texture(src,(bi-float(l)*11.7)*sc/res).rgb; float m=smoothstep(.75,.2,sqrt(bd)); vec3 h=h3(vec3(floor(bi),float(l)+5.));
  vec3 g=s*(.62+.75*h.x)*(.6+.5*m)*mix(vec3(1),vec3(1.12,1.,.86)*(.9+.3*h.y),.6); g*=1.+2.5*step(.992,h.z);
  if(l==0){C=g;A=step(h.y,.6);}else C=mix(g,C,A);
 }
 vec4 ov=texture(overTex,uv); C=C*(1.-ov.a)+ov.rgb*ov.rgb*1.2; o=vec4(C,1); }

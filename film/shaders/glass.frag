#version 410
// backlit sand on glass: three stochastic layers of grains over a coloured light
uniform sampler2D state, gelTex, overTex; uniform vec2 res; uniform float time, grain, front, light, reveal; uniform float emit; uniform vec3 sandCol, frontCol;
in vec2 uv; out vec4 o;
vec3 h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
void main(){
  vec2 q=uv*res; vec3 gel=texture(gelTex,uv).rgb; gel*=gel; vec3 L=gel*light; vec3 F=vec3(0); float hh=texture(state,uv).r;
  vec2 e=2.5/res; vec2 g=vec2(texture(state,uv+vec2(e.x,0)).r-texture(state,uv-vec2(e.x,0)).r,texture(state,uv+vec2(0,e.y)).r-texture(state,uv-vec2(0,e.y)).r);
  for(int l=0;l<3;l++){
    float sc=(l==0?3.1:l==1?2.3:1.7)*grain; vec2 p=q/sc+float(l)*17.3; vec2 ip=floor(p),fp=fract(p); float bd=9.; vec2 bi=vec2(0); vec3 br=vec3(0);
    for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 c=vec2(x,y); vec3 r=h3(vec3(ip+c,float(l)*31.)); vec2 v=c+.15+.7*r.xy-fp; float d=dot(v,v); if(d<bd){bd=d;bi=ip+c+.15+.7*r.xy;br=r;}}
    vec2 cu=(bi-float(l)*17.3)*sc/res; vec2 st=texture(state,cu).rg; float cov=1.-pow(1.-clamp(st.r,0.,.999),.62);
    vec3 r2=h3(vec3(floor(bi)+st.g*91.,float(l)*7.+3.)); 
    if(r2.x<cov){ float m=smoothstep(.62,.18,sqrt(bd)); vec3 tr=mix(vec3(.03,.018,.01),sandCol*(.35+.9*r2.y),step(.72,r2.z)*.8+.08);
      L*=mix(vec3(.55),tr,m); F=mix(F,frontCol*(.35+.9*r2.y*r2.y)*(.5+.5*m)*(1.+3.*step(.985,r2.z)),.8); }
  }
  L*=exp(-max(hh-.55,0.)*7.);
  float rel=clamp(.5+dot(g,vec2(-.7,.9))*1.8,0.,1.6);
  vec3 c=L+F*front*rel*(.25+hh);
  if(emit>0.){ // self-luminous sand: the light is in the grains now
    vec3 n=h3(vec3(floor(q/2.2),7.)); float gl=clamp(1.-dot(L,vec3(.33))/max(.001,dot(gel*light,vec3(.33))),0.,1.);
    vec3 E=gel*light*hh*(.25+1.5*n.x*n.x)*(1.+5.*step(.985,n.y))*gl+F*.4*hh; c=mix(c,E,emit); }
  vec4 ov=texture(overTex,uv); c=c*(1.-ov.a)+ov.rgb*ov.rgb*1.2;
  o=vec4(c,1);
}

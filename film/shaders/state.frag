#version 410
// persistent sand bed: thickness (r), per-place reseed (g), residue (b)
uniform sampler2D sandTex, prev; uniform vec2 res; uniform float time, release, attack, boil, erode; uniform vec2 wind; uniform bool reset;
in vec2 uv; out vec4 o;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
void main(){
  vec2 px=1./res; vec2 q=uv*res; float tk=floor(time*12.);
  vec2 d=vec2(n2(q*.045+tk*7.3),n2(q*.045+40.+tk*3.1))-.5; d+=.6*(vec2(n2(q*.21+tk*1.7),n2(q*.21+9.+tk*5.))-.5);
  vec2 s=uv+d*boil*px;
  float T=texture(sandTex,s).r*.4+.15*(texture(sandTex,s+px*vec2(1.6,0)).r+texture(sandTex,s-px*vec2(1.6,0)).r+texture(sandTex,s+px*vec2(0,1.6)).r+texture(sandTex,s-px*vec2(0,1.6)).r);
  if(reset){o=vec4(T,h1(q),0,1);return;}
  float gust=n2(q*.012-wind*time*.02)*n2(q*.05+time);
  vec4 P=texture(prev,uv-wind*px*(.4+1.6*gust));
  float h=T>P.r?mix(P.r,T,attack):mix(P.r,T,release);
  h=max(0.,h-erode*gust);
  float sd=abs(h-P.r)>.02?h1(q*.37+tk*.713):P.g;
  o=vec4(h,sd,P.b,1);
}

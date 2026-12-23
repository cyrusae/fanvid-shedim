#version 410
uniform sampler2D src,b1,b2; uniform vec2 res,weave; uniform float time,bloom,vig,expo,sat,ca,grainAmt,flash,fade,zoom; uniform vec3 tint;
in vec2 uv; out vec4 o;
float h1(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 S(vec2 u){return texture(src,u).rgb+bloom*(texture(b1,u).rgb*.6+texture(b2,u).rgb*.7);}
void main(){
  vec2 u=(uv-.5)/zoom+.5+weave/res; vec2 d=(u-.5); vec3 c=ca>0.?vec3(S(u+d*ca).r,S(u).g,S(u-d*ca).b):S(u);
  c*=expo*tint; c*=mix(1.,smoothstep(1.05,.25,length(d*vec2(1.,.8))),vig);
  c=c*(1.+flash*5.)+vec3(9.)*flash*flash*flash;
  c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14); float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,sat);
  c=pow(clamp(c,0.,1.),vec3(1./2.2)); c+=(h1(vec3(floor(uv*res),floor(time*24.)))-.5)*grainAmt; o=vec4(c*fade,1);
}

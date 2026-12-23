#version 410
uniform sampler2D src; in vec2 uv; out vec4 o; uniform vec2 dir; uniform bool first;
void main(){ if(first){vec3 c=texture(src,uv).rgb; o=vec4(min(c,vec3(6.))*smoothstep(.25,1.1,max(c.r,max(c.g,c.b))),1);return;}
 vec3 s=vec3(0);float w=0.;for(int i=-12;i<=12;i++){float g=exp(-float(i*i)/50.);s+=g*texture(src,uv+dir*float(i)).rgb;w+=g;}o=vec4(s/w,1);}

in vec2 uv;
out vec4 color;
uniform sampler2D source;
uniform float focus,blur,weight;
uniform vec2 texel;
uniform float mipOffset;
void main(){
    vec4 center=textureLod(source,uv,0.);
    vec3 c=center.rgb;
    float R=blur*min(.02,.0063*abs(1.-focus/max(.02,center.a)));
    float blend=smoothstep(.0004,.0045,R);
    if(blend>.0)c=mix(c,textureLod(source,uv,min(3.4,R*900.)).rgb,.88*blend);
    vec3 glow=textureLod(source,uv,4.).rgb;
    c+=max(vec3(0.),glow-.826)*.21;
    c+=vec3(1.,.48,.16)*max(0.,glow.r-1.22)*.12;
    vec3 d=ray(uv);
    c+=flash*gold*.047;
    c+=dawn*vec3(1.,.456,.117)*.115*exp(-abs(d.y-.05)*4.);
    c=(c-.43)*1.063+.429;
    c+=vec3(.014,.019,.042)*(1.-smoothstep(.11,.42,c.r));
    c=min(c,vec3(.891))+.126*(1.-exp(-max(c-.891,0.)*7.98));
    vec2 m=(uv-.5)*vec2(1.24,1.);
    c*=1.-.33*pow(dot(m,m),1.52);
    c+=(hash(gl_FragCoord.xy+fract(tm)*111.)-.5)*.003;
    color=vec4(c,1.)*weight;
}

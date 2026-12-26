void deform(inout vec3 p,inout vec3 n){}
void paint(inout vec3 col,int k,vec3 p,vec3 n,float nl,float a,float grit){
float L=.61+.39*nl+.13*n.z;
if(k==133)col=vec3(.065,.43,.49)*(.95+.12*sin(13.*p.z+sin(p.x*5.))+grit*.09);
if(k==134)col=vec3(.47,.88,.83);
if(k==97)col=vec3(.16,.61,.94);
if(k==98)col=vec3(.91,.93,.98);
if(k==96)col=vec3(.568,.179,.776)*L;
if(k==93)col=vec3(.031,.082,.18);
if(k==94)col=vec3(.055,.179,.26);
if(k==95)col=vec3(.027,.404,.618);
if(k==80)col=mix(vec3(.11,.26,.3),vec3(.59,.77,.81),smoothstep(1.15,2.5,p.y))+.036*sin(26.*(p.x-p.y*.48));
if(k==81)col=vec3(.70,.455,.25)*L+.042*sin((p.z+p.y*.62)*155.+sin(p.x*5.)+sin(30.*p.z+p.x))+.022*sin((p.z+p.y*.62)*490.+sin(p.x*11.));
if(k==82)col=vec3(.055,.235,.26);
if(k==83)col=vec3(.29,.58,.115)*L*(.94+.09*sin(3.*p.x+4.*p.z)+.045*sin(p.x*97.)*cos(p.z*110.));
if(k==83 && p.y>3.4)col=mix(vec3(.028,.19,.087),vec3(.57,.79,.104),clamp(.32+.42*n.y+.35*nl+.19*sin(p.x*13.+p.y*9.)+.085*grit,0.,1.));
if(k==83 && p.y<.02)col*=.75+.31*texture(field,p.xz*.24).r+.14*grit;
if(k==84)col=vec3(.76,.32,.16)*L*(.95+.08*cos(p.x*47.))+.045*grit;
if(k==85)col=vec3(.056,.622,.97)*L;
if(k==86)col=mix(vec3(.14,.66,.86),vec3(.89,1.,1.),clamp(.48+n.y*.26+.23*sin(15.*p.y+p.x*4.)+.15*sin(18.*p.z+6.*p.x),0.,1.))*L;
if(k==87)col=vec3(.154,.048,.022);
if(k==88)col=vec3(.96,1.,1.1)*L;
if(k==92){
float a=texture(field,p.xz*.31).r;
float b=texture(field,p.xz*.054).r;
col=mix(vec3(.57,.316,.15),vec3(.964,.75,.458),.53+.42*(a-.5)+.65*(b-.5)+.15*sin(3.*p.x+p.z*5.))+.056*grit;
}
if(k==95)col=vec3(.54,.72,.12)*L;
if(k==96)col=vec3(1.15,.68,.085)*L;
if(k==98)col=vec3(1.06,1.035,.97)*(.79+.21*nl);
if(k==99)col=mix(vec3(.031,.18,.052),vec3(.25,.64,.067),clamp(.34+.43*nl+.5*p.y,0.,1.));
if(k==100 || k==101)col=(k==100?vec3(1.22,.78,.012):vec3(1.23,.4,.027))*(.80+.26*abs(nl));
if(k==102)col=vec3(.41,.126,.009)*L+.14*grit;
if(k==103){
 vec2 q=(p.xz-vec2(.94,-.35));
 float r=length(q)+.003*sin(atan(q.x,q.y)*7.)+.004*sin(q.x*41.);
 col=mix(vec3(1.,.78,.48)-.102*sin(165.*r)-.071*sin(317.*r),vec3(.31,.116,.025),smoothstep(.196,.209,r));
 if(abs(q.x-.3*q.y)<.001+.018*(r-.1)&&q.y>.05)col*=.44;
}
if(k==104)col=mix(vec3(.21,.082,.022),vec3(.61,.282,.062),.54+.23*sin(atan(p.x-.94,p.z+.35)*21.+sin(p.y*7.))+.11*sin(p.x*245.+p.y*7.)+.27*grit)*L;
if(k==105)col=vec3(.248,.699,.636)*L+.038*grit;
if(k==106)col=vec3(.48,.71,.053)*L;
if(k==107)col=mix(vec3(.70,.26,.014),vec3(1.,.792,.064),.55+.36*sin(165.*(p.x+p.z))+.23*grit);
if(k==108 || k==104){
 float grain=atan(p.x-.94,p.z+.35)+.036*sin(5.*p.y+4.*p.x)+.018*sin(10.*p.y+2.*p.z);
 float bark=.52+.09*sin(27.*grain)+.11*sin(55.*grain+sin(p.y*6.))+.17*sin(92.*grain)+.32*grit;
 if(k==108)bark=.49+.19*sin(68.*(p.x+p.z)+8.*p.y)+.28*grit;
 col=mix(vec3(.13,.072,.041),vec3(.56,.381,.233),bark)*(.68+.36*nl+.13*n.z);
}
if(k==109){
 float tone=clamp(.26+.47*nl+.12*sin(p.x*3.+p.y*7.)+.12*(p.y-3.),0.,1.);
 col=mix(vec3(.014,.118,.059),vec3(.366,.682,.094),tone);
}
if(k==110)col=mix(vec3(1.19,.532,.013),vec3(.71,.836,.036),smoothstep(2.23,3.64,p.y))*(.78+.27*nl+.09*n.z);
if(k==111)col=vec3(.72,.64,.53)*L+.059*grit;
if(k==112)col=vec3(1.17,.826,.505)*L*(.91+.063*sin(79.*p.x+.63*sin(7.*p.y))+.05*grit);
if(k==113)col=vec3(.525,.246,.111)*L+.055*sin(91.*p.x+.44*sin(p.y*5.));
if(k==114)col=vec3(1.14,.863,.474);
if(k==105 || k==112 || k==113){
 col*=.95+.12*smoothstep(.29,1.68,p.y);
 col+=vec3(.044,.026,.014)*sin(136.*p.x+1.52*sin(4.*p.y+p.x*12.));
}
if(k==92){
 vec2 q=p.xz;
 float dust=texture(field,q*1.35).r;
 float fleck=smoothstep(.75,.97,dust)*(.44+.54*cos(7.*q.x));
 col-=vec3(.21,.156,.08)*fleck;
 col+=.032*(texture(field,q*3.).r-.5);
}
if(k==115)col=vec3(.972,.624,.11)*(.71+.48*nl)+vec3(.3,.194,.11)*pow(max(0.,n.y),5.);
}

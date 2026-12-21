def pose(kind,t):
 values={}
 def key(b,v,chan='rotation'):values[(b,chan)]=[round(q,5)+0 for q in v]
 a=t*tau;step=kind=='walk';deploy=kind=='deploy';glide=kind=='glide'
 # One grounded beat before liftoff. Wrists lead on extension, tips follow.
 u=min(t,1-t)
 ext=sm((u-.048)/.212) if deploy else float(kind in ['flight','glide'])
 lift=sm((u-.169)/.169) if deploy else ext
 # Pull back, flare the wings and lunge. Feet remain on the ground.
 def pulse(p,q,r,s):return sm((t-p)/(q-p))*(1-sm((t-r)/(s-r))) if kind=='threat' else 0.
 brace=pulse(.06,.24,.24,.34)
 lunge=pulse(.23,.35,.53,.85)
 snarl=pulse(.29,.37,.54,.71)
 flare=pulse(.17,.36,.47,.84)
 ext+=.34*flare
 flap=3*a-pi if deploy else a
 weight=0 if glide else (sm((u-.181)/.135) if deploy else 1)
 base=(-.31-.19*cos(2*a) if step else .062*sin(a))*(1-lift)
 base-=1.12*brace+1.74*lunge
 if deploy:base-=.98*sin(pi*clamp((u-.05)/.138))**2
 bob=(-1.38*cos(flap-.56)*weight if not glide else .82*sin(a))
 key(body,(0,base+lift*(18+bob),0),'position')
 key(neck,((4.8*sin(a-.5) if not step else 3*sin(2*a))+lift*(17-3*cos(flap))-10*brace+24*lunge,0,0))
 key(head,(-3.3*sin(a-.4)-lift*(23-2*cos(flap))+10*brace-36*lunge-9*snarl,sin(a)*9*(not step)*(1-ext)+11*snarl,-8*lunge))
 key(jaw,(-1.6+snarl*(24+2.5*sin(a*10))+max(0,sin(a-.6))**8*(10 if deploy else 4),0,0))
 for i in range(8):
  key('tail_'+str(i),([14,18,19,-7,-21,-20,-15,-11][i]*lift+(2.5+lift*1.6)*sin(2*a-i*1.05),(4+i*.7)*sin(a-i*.66)+flare*11*sin(2*a-i*.83),3*sin(a-i*.67)))
 for s,side in [(1,'l'),(-1,'r')]:
  key('ear_'+side,(4*sin(a*s)-14*lift-18*lunge,s*(5*sin(2*a)+12*max(0,sin(a+.53*s))**16),s*4*sin(a)))
  key('stirrup_'+side,(1.7*sin(a+s*.38)+(4+2*cos(flap))*lift,0,s*2))
  def blend(x,y):return x+(y-x)*ext
  key('wing_'+side,(blend(-17,-3)+12*flare,0,0))
  key('arm_'+side,(0,0,s*blend(66+sin(a),11+32*cos(flap)*weight*(1-flare)+3*sin(a)*(1-weight))))
  key('fan_'+side,(1,1,blend(.55,1)),'scale')
  key('fan_'+side,(0,s*(blend(81,6)+6*flare),s*blend(24,-5+17*cos(flap-.92)*weight+4*sin(a-.72)*(1-weight))))
 legs_pose(key,step,t,base,lift,flap)
 return values






root=bone('root',None,(0,0,0))
black='111320';deep='080917';char='202336';mid='34374b';slate='525970';rim='798499'
brass='ac6732';gold='e5a447';lit='ffdb85';ivory='fce6b4';pale='efe4d1';hide='442233';red='952b39';ice='89fcf2'
def clamp(x):return min(1,max(0,x))
def sm(x):return clamp(x)**2*(3-2*clamp(x))
def pulse(t,a,b,c,d):return sm((t-a)/(b-a))*(1-sm((t-c)/(d-c)))
def animate():
 v={}
 def k(node,x=0,y=0,z=0,ch='rotation'):v[node,ch]=[round(float(i),5)+0 for i in [x,y,z]]
 return v,k
def chain(node,label,pts,thick,colors):
 for i,(a,b) in enumerate(zip(pts,pts[1:])):
  d=thick[min(i,len(thick)-1)]
  rod(node,label,a,b,d,d,colors[min(i,len(colors)-1)],over=min(.24,.36*d))
both=[(-1,'r'),(1,'l')]

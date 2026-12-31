from t24 import *
with P() as p:
 b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page();g.goto(U);g.wait_for_selector('#home .hc');g.evaluate("T.loadLyd('steinway')")
 for v in(40,65,80,105):
  L=[(m,db(ren(g,'steinway',[[0.05,1.3,m,v]],2).mean(0)[2400:30000]),db(ren(g,'steinway',[[0.05,1.3,m,v]],2)[:,2400:30000])) for m in range(34,97,3)];print(v,L)
 print(g.evaluate("JSON.stringify(T.LYD.steinway.ix.map(q=>[q[0],q[1],q[4]]))"))

import os
from pathlib import Path
from playwright.sync_api import sync_playwright
z=sync_playwright().start();b=z.chromium.launch(channel=os.getenv('CHROME_CHANNEL'),args=['--enable-unsafe-swiftshader'])
p=b.new_page(viewport=dict(width=390,height=844),has_touch=True)
errors=[]
p.on('pageerror',lambda e:errors.append(str(e)))
p.set_default_timeout(12000)
p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
p.locator('#play').tap()
cd=p.context.new_cdp_session(p)
def touch(a,x=0,y=0):cd.send('Input.dispatchTouchEvent',dict(type='touch'+a,touchPoints=[] if a=='End' else [dict(x=x,y=y)]))
touch('Start',90,710);touch('Move',90,540);p.wait_for_timeout(450);touch('End');assert p.evaluate('dist>0 && py==0')
p.locator('#jump').tap();p.wait_for_timeout(120);assert p.evaluate('py>0')
def run():
 print(p.evaluate("""()=>{let a=part;for(let i=0;i<2000&&a==part&&state=='play';i++){time+=.01;let f=fruit[part][count];stick={dx:clamp(((f?.[1]||0)-px+road(dist))*2,-1,1),dz:1};update(.01)}stick=null;return [part,score,state,gl.getError()]}"""))
run()
for k in [3,6,9]:
 p.wait_for_function('Math.abs(dist-[17.7,20.9,24,28.5][count])<.05')
 p.wait_for_timeout(390)
 x,y,u,v=p.evaluate('()=>{let b=bubbles.find(b=>b[2]=='+str(k)+');return [b[0],b[1],...targets]}')[:4]
 print(k,x,y,u,v)
 touch('Start',x,y);touch('Move',u,v);touch('End')
p.wait_for_function('part==2')
p.reload();p.locator('#play').tap();assert p.evaluate('part==2 && score>0')
run()
for j,x in enumerate([312,194,60]):
 p.wait_for_timeout(650)
 p.touchscreen.tap(x,460)
 p.wait_for_timeout(420)
 p.wait_for_function('choice==null')
 print('river',p.evaluate('[part,count,score]'))
run()
assert p.evaluate("state==='won' && gl.getError()===0 && score>0")
assert not errors,errors
b.close()
z.stop()
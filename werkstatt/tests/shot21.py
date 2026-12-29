import asyncio,random
from playwright.async_api import async_playwright
URL='file:///home/claude/wortarten-rutsche/index.html?test'
async def play(pg,level,shots,prefix,wrong_every=0):
    await pg.click('#intro') if await pg.is_visible('#intro') else None
    await pg.wait_for_timeout(200)
    await pg.click(f'#L{level}');await pg.wait_for_timeout(1500)
    seen=set();n=0;landed=0
    for step in range(200):
        ph=await pg.evaluate('window.__wr.S.ph')
        if ph!='play': break
        if await pg.is_visible('#wei'):
            st=await pg.evaluate('window.__wr.S.s')
            if 'land' not in seen and await pg.evaluate("document.querySelector('.probe').classList.contains('landed')"):
                seen.add('land');await pg.screenshot(path=f'/home/claude/{prefix}_land.png')
            await pg.click('#wei');await pg.wait_for_timeout(500);continue
        if await pg.evaluate('window.__wr.busy()'):
            await pg.wait_for_timeout(150);continue
        s=await pg.evaluate('window.__wr.S.s');c=await pg.evaluate('window.__wr.right()')
        if s not in seen and s in shots:
            seen.add(s);await pg.screenshot(path=f'/home/claude/{prefix}_st{s}.png')
        n+=1
        ans=c if not(wrong_every and n%wrong_every==0) else (not c)
        await pg.click('#yes' if ans else '#no');await pg.wait_for_timeout(250)
    return await pg.evaluate('window.__wr.S.ph')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for (w,h,name,lvl,we) in [(390,844,'m1',1,4),(375,667,'s2',2,0),(1280,800,'d3',3,5),(768,1024,'t1',1,0)]:
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
            await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(URL);await pg.wait_for_timeout(1500)
            if name=='m1': await pg.screenshot(path='/home/claude/v2_intro.png')
            ph=await play(pg,lvl,{1,2,3,4},name,we)
            await pg.screenshot(path=f'/home/claude/{name}_end.png')
            print(name,'phase',ph,'errors',errs)
            await pg.close()
        await b.close()
asyncio.run(main())

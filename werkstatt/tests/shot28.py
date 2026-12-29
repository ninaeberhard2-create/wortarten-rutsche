import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for (w,h,name,touch) in [(844,390,'pl',True),(980,453,'dl',True),(980,2000,'dp',True),(1024,768,'tl',True),(390,844,'pp',True),(768,1024,'tp',True),(1920,1080,'bb',False)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<1200 else 1,has_touch=touch)
            pg=await ctx.new_page();await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/wortarten-rutsche/index.html?test');await pg.wait_for_timeout(1600)
            await pg.screenshot(path=f'/home/claude/r_{name}_intro.png')
            await pg.click('#intro');await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/home/claude/r_{name}_menu.png')
            await pg.click('#L1');await pg.wait_for_timeout(1500)
            shot=False
            for i in range(300):
                if await pg.evaluate('window.__wr.S.ph')!='play':break
                if await pg.is_visible('#wei'):
                    await pg.click('#wei');await pg.wait_for_timeout(200);continue
                if await pg.evaluate('window.__wr.busy()'):
                    await pg.wait_for_timeout(80);continue
                s=await pg.evaluate('window.__wr.S.s')
                if s>=1 and not shot:
                    shot=True;await pg.screenshot(path=f'/home/claude/r_{name}_play.png')
                c=await pg.evaluate('window.__wr.right()');await pg.click('#yes' if c else '#no');await pg.wait_for_timeout(80)
            info=await pg.evaluate("(()=>{const c=document.querySelector('.cab').getBoundingClientRect(),i=document.querySelector('.info').getBoundingClientRect();return {cabW:Math.round(c.width),cabH:Math.round(c.height),infoTop:Math.round(i.top),infoLeft:Math.round(i.left),cabBottom:Math.round(c.bottom),sw:document.documentElement.scrollWidth}})()")
            print(name,info,await pg.evaluate('window.__wr.S.ph'),errs);await ctx.close()
        await b.close()
asyncio.run(main())

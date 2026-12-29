import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/wortarten-rutsche/index.html?test');await pg.wait_for_timeout(700)
        cnt=await pg.evaluate("(()=>{const c={};window.__wr.W.forEach(r=>c[r[1]]=(c[r[1]]||0)+1);return [window.__wr.W.length,c]})()")
        print('W',cnt)
        await pg.click('#intro');await pg.click('#LO');await pg.wait_for_timeout(800)
        tests=['hund','Elefannt','schoen','läuft','gros','xyzq','sein','Milch','größer','Laufen','oft','ihr','Fahrad','spilen','Schulle','tot','gelaufen','Dinosaurier','wir','die','zwei']
        for t in tests:
            r=await pg.evaluate(f"window.__wr.lookup({json.dumps(t)})")
            c=None
            if r and r.get('ok'): c=await pg.evaluate(f"(()=>{{const x=window.__wr.classify({json.dumps(r['ok'])});return [x.f.slice(0,2),x.note]}})()")
            print(t,'->',r, c)
        # type a batch
        await pg.fill('#wi','hund, Elefannt, schoen, läuft, sein, tot, Milch, oft')
        await pg.press('#wi','Enter');await pg.wait_for_timeout(200)
        steps=0
        while await pg.is_visible('.sugs') and steps<10:
            txt=await pg.text_content('#wsug');print('SUG:',txt)
            if steps==0: await pg.screenshot(path='/home/claude/own_sug.png')
            await pg.click('.sugs button >> nth=0');await pg.wait_for_timeout(150);steps+=1
        print('MSG:',await pg.text_content('#wsug'))
        print('OWN',await pg.evaluate('window.__wr.own()'))
        await pg.screenshot(path='/home/claude/own_list.png')
        await pg.click('#wgo');await pg.wait_for_timeout(1500)
        seen=set();notes=[]
        for i in range(500):
            ph=await pg.evaluate('window.__wr.S.ph')
            if ph!='play':break
            if await pg.is_visible('#wei'):
                await pg.click('#wei');await pg.wait_for_timeout(150);continue
            if await pg.evaluate('window.__wr.busy()'):
                await pg.wait_for_timeout(60);continue
            w=await pg.evaluate('window.__wr.S.q.length&&window.__wr.W[window.__wr.S.q[window.__wr.S.i]][0]')
            s=await pg.evaluate('window.__wr.S.s')
            if await pg.is_visible('#amb') and w not in seen:
                seen.add(w);notes.append((w,await pg.text_content('#amb')))
                if len(seen)==1: await pg.screenshot(path='/home/claude/own_note.png')
            if s==2 and w=='tot':
                print('tot t1 disabled',await pg.get_attribute('#t1','disabled'), await pg.text_content('#pt'))
            c=await pg.evaluate('window.__wr.right()');await pg.click('#yes' if c else '#no');await pg.wait_for_timeout(60)
        print('phase',await pg.evaluate('window.__wr.S.ph'))
        for n in notes: print('NOTE',n)
        await pg.screenshot(path='/home/claude/own_end.png')
        print('errors',errs);await b.close()
asyncio.run(main())

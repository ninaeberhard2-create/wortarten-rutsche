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
        # alle 500 eingebauten Wörter: kein Hinweis, gleiche Wortart wie im Wörterbuch
        res=await pg.evaluate("""(()=>{const out=[];for(const r of window.__wr.W.slice(0,500)){const w=r[0];const L=window.__wr.lookup(w);if(!L.ok){out.push([w,'nicht im Wörterbuch']);continue}
          const x=window.__wr.classify(w);if(x.note)out.push([w,x.note]);if(x.f[1]!==r[1])out.push([w,'Wortart '+x.f[1]+' statt '+r[1]]);
          const m=window.__wr.META[w];if(m&&m.note)out.push([w,'META note'])}return out})()""")
        print('Probleme bei den 500:',len(res)); [print(' ',r) for r in res]
        locks=await pg.evaluate("Object.entries(window.__wr.META).filter(([w,m])=>m.lock).map(([w,m])=>w+':'+m.lock)")
        print('Sperren',locks)
        for t in ['bitte','Bitte','jetzt','heute','danke','essen','Essen','weiß','heißen','morgen','abends','sehr','einfach','hier','jeder','sie','er','Tisch']:
            r=await pg.evaluate(f"window.__wr.lookup({json.dumps(t)})")
            c=None
            if r and r.get('ok'): c=await pg.evaluate(f"(()=>{{const x=window.__wr.classify({json.dumps(r['ok'])});return [x.f[1],x.note]}})()")
            print(t,'->',c if c else r)
        await pg.fill('#wi','bitte, jetzt')
        await pg.press('#wi','Enter');await pg.wait_for_timeout(200)
        await pg.click('#wgo');await pg.wait_for_timeout(1500)
        for i in range(2):
            await pg.wait_for_timeout(1800)
            w=await pg.evaluate('window.__wr.W[window.__wr.S.q[window.__wr.S.i]][0]')
            print('Runde', w, 'Hinweis sichtbar:', await pg.is_visible('#amb'), await pg.text_content('#amb'))
            await pg.screenshot(path=f'/home/claude/own_note_{i}.png')
            # Wort zu Ende spielen
            for k in range(8):
                if await pg.is_visible('#wei'): await pg.click('#wei');await pg.wait_for_timeout(400);break
                if await pg.evaluate('window.__wr.busy()'): await pg.wait_for_timeout(200);continue
                await pg.evaluate('window.__wr.right()');await pg.wait_for_timeout(900)
        print('errors',errs)
        await b.close()
asyncio.run(main())

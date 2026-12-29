import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/wortarten-rutsche/index.html?test');await pg.wait_for_timeout(700)
        await pg.click('#intro');await pg.click('#LO');await pg.wait_for_timeout(800)
        fp=await pg.evaluate("window.WR_LEX.L.split('\\n').map(l=>l.split('|')[0]).filter(w=>window.__wr.isBad(w))")
        print('gesperrte Lexikonwörter:',fp)
        import base64
        tests=base64.b64decode('QXJzY2hsb2NoIHZlcmFyc2NoZW4gTWFyc2NoIFdhcnNjaGF1IEhhYXJzY2huaXR0IFNwYXJzY2h3ZWluIEJyb3NjaMO8cmUgc2Now7xyZW4gZ2VpbCBzdXBlcmdlaWwgSHVyZW5zb2huIFNjaGVpw59lIHNjaGVpc3NlIFNjaGVpc3MgZ2VmaWNrdCBGaWNrIEthY2tlIFBpc3NlIFNleCBzZXh1ZWxsIFBlbmlzIEJ1c2VuIE5hemkgTmVnZXIgWmlnZXVuZXIgSWRpb3QgZHVtbSBkb29mIE1pc3Qgc2Nod3VsIEp1ZGUgT3BmZXIgU2Nod2FueiBIdW5kIEVsZWZhbm50IHZlcmRhbW10IEZyZXNzZSBmcmVzc2UgS290emU=').decode().split()
        for t in tests:
            r=await pg.evaluate(f"[window.__wr.isBad({json.dumps(t)}),window.__wr.lookup({json.dumps(t)})]")
            print(t, r)
        await pg.fill('#wi',', '.join(['Hund',tests[0],tests[8],'Marsch']))
        await pg.press('#wi','Enter');await pg.wait_for_timeout(300)
        print('MSG:',await pg.text_content('#wsug')); print('OWN',await pg.evaluate('window.__wr.own()'))
        print('errors',errs)
        await b.close()
asyncio.run(main())

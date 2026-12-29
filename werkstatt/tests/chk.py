import asyncio, json, random
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        await pg.goto('file:///home/claude/wortarten-rutsche/index.html?test');await pg.wait_for_timeout(500)
        W=await pg.evaluate('window.__wr.W')
        bad=[r for r in W if any((not x) or 'undefined' in x for x in r)]
        exp={'V':4,'A':5,'N':6,'B':7,'P':7,'R':3}
        badlen=[r for r in W if len(r)!=exp[r[1]]]
        print(len(W),'bad',bad[:5],'badlen',badlen[:5])
        names=[r[0] for r in W];dup=set(n for n in names if names.count(n)>1);print('dups',dup)
        random.seed(2)
        for r in random.sample(W[102:],14): print(r)
        await b.close()
asyncio.run(main())

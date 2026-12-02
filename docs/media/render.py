"""Render localized README media from the actual extension UI and synthetic data.

Requires: pip install playwright pillow; python -m playwright install chromium
Run from any directory: python docs/media/render.py
No live API or third-party work artwork is used.
"""
import base64
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
import json
from pathlib import Path
from threading import Thread

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'docs/assets'
ASSETS.mkdir(parents=True, exist_ok=True)
COPY = {
 'en': dict(head='A work ID becomes a preview.', lines=['A work ID becomes', 'a preview.'], sub='DLsite details and prices, right where you browse.',
  topic='Today’s recommendations', intro='A quiet soundtrack for your next reading break.', hint='Hover the work ID to take a closer look.', title='Rainy Day — A Small Musical Break', circle='DLook Demo Studio', voice='Demo narrator', category='Music', age='All ages',
  demo='From a work ID to the details', steps=['Hover a work ID', 'Check the preview', 'Copy the work link'], note='Fictional work and illustrative prices. Actual extension interface.',
  showcase='Everything you need, in one preview', subtitle='Work details, price context, and sharing without leaving the page.', preview='The work at a glance', prices='Three price states', states=['New low', 'At record low', 'Recorded low'], settings='Your sites. Your language.', share='Ready to share', sharetext='A cover, prices, and a QR code in one locally generated image.', small='5 interface languages · Chrome / Edge / Firefox', complete='Link copied — ready to share'),
 'zh-CN': dict(head='悬停作品编号，信息即刻呈现。', lines=['悬停作品编号，', '信息即刻呈现。'], sub='浏览其他网页时，直接查看 DLsite 作品与价格。',
  topic='今天的作品推荐', intro='适合阅读时聆听的一段安静旋律。', hint='把鼠标停在作品编号上，了解更多。', title='雨声里的小小休憩', circle='DLook 演示社团', voice='演示配音', category='音乐', age='全年龄',
  demo='从作品编号，到了解作品', steps=['悬停作品编号', '查看预览卡片', '复制作品链接'], note='虚构作品与演示价格 · 插件实际界面',
  showcase='作品、价格与分享，一张卡片就能看', subtitle='留在当前页面，了解作品信息与价格，再把发现分享出去。', preview='作品信息一目了然', prices='三种价格状态', states=['新史低', '史低', '记录低价'], settings='按网站开关，自由选择语言', share='把发现分享出去', sharetext='封面、价格与二维码，在本地生成一张分享图。', small='5 种界面语言 · Chrome / Edge / Firefox', complete='链接已复制，可以分享了'),
 'ja': dict(head='作品番号にカーソルを合わせるだけ。', lines=['作品番号にカーソルを', '合わせるだけ。'], sub='ほかのサイトで、DLsite作品の情報と価格を確認。',
  topic='今日のおすすめ作品', intro='読書のひとときに、静かな音楽はいかがですか。', hint='作品番号にカーソルを合わせてみてください。', title='雨音の中の小さな休憩', circle='DLook デモサークル', voice='デモナレーター', category='音楽', age='全年齢',
  demo='作品番号から、詳しい情報へ', steps=['作品番号にカーソルを合わせる', 'プレビューを確認', '作品リンクをコピー'], note='架空の作品・価格の表示例です。拡張機能の実際の画面。',
  showcase='作品も、価格も、シェアも', subtitle='ページを離れずに作品を確認し、気になる作品をシェア。', preview='作品情報をひと目で', prices='3種類の価格表示', states=['最安値更新', '最安', '記録最安値'], settings='サイトと表示言語を選ぶ', share='そのままシェア', sharetext='カバー・価格・QRコードを1枚に。画像はローカルで作成。', small='5言語対応 · Chrome / Edge / Firefox', complete='リンクをコピーしました'),
}

COVER = '''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600">
<rect width="800" height="600" fill="#edf3ff"/><circle cx="630" cy="130" r="70" fill="#efc243"/>
<path d="M0 425Q150 290 300 420T600 400T900 405V600H0Z" fill="#9ebdf1"/>
<path d="M0 480Q180 380 350 485T800 460V600H0Z" fill="#2c64e8"/>
<g stroke="#668acb" stroke-width="5" stroke-linecap="round"><path d="m135 95-16 36m110-51-16 36m110-51-16 36m110-51-16 36m110-51-16 36"/></g>
<rect x="120" y="205" width="420" height="110" rx="12" fill="#fff"/>
<text x="151" y="254" font-family="Segoe UI,sans-serif" font-size="29" font-weight="700" fill="#172033">Rainy Day</text>
<text x="151" y="290" font-family="Segoe UI,sans-serif" font-size="19" fill="#5b6882">DLook Lite · Demo</text>
<path d="M640 322v84m0-62 56-12v61" stroke="#172033" stroke-width="12" fill="none"/>
<ellipse cx="625" cy="410" rx="22" ry="15" fill="#172033"/><ellipse cx="681" cy="397" rx="22" ry="15" fill="#172033"/>
</svg>'''

STYLE = '''*{box-sizing:border-box}body{margin:0;color:#172033;background:#f5f8ff;font-family:'Segoe UI','Noto Sans SC','Yu Gothic UI','Microsoft YaHei',sans-serif}h1,h2,p{margin:0}img{display:block} .brand{display:flex;align-items:center;gap:10px}.brand img{width:170px;height:auto}.brand b{font-size:30px;color:#2c64e8}.note{color:#5b6882;font-size:16px}.cursor{position:fixed;z-index:2147483647;pointer-events:none;width:24px;height:31px;filter:drop-shadow(0 2px 2px #7784a0)}'''

def demo_html(lang):
 c = COPY[lang]
 return f'''<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>{STYLE}
 body{{width:1200px;height:850px;padding:40px 48px}}h1{{font-size:34px;line-height:1.35;margin-top:24px}}.brand img{{width:126px}}.brand b{{font-size:24px}}
 .forum{{margin-top:32px;padding:28px 30px;width:650px;height:535px;background:white;border:1px solid #d3def7;border-radius:16px}}.forum h2{{font-size:22px}}.forum p{{font-size:18px;line-height:1.6;margin-top:18px}}.source{{font-size:22px!important;color:#2c64e8;font-weight:600}}.ghost{{margin-top:45px;display:grid;gap:18px}}.ghost i{{height:9px;background:#eaf0fa;border-radius:6px}}.ghost i:nth-child(2){{width:78%}}.ghost i:nth-child(3){{width:88%}}
 .steps{{position:absolute;left:768px;top:238px;width:365px}}.step{{margin-bottom:28px;font-size:20px;line-height:1.5;color:#5b6882;display:flex;gap:14px;align-items:center}}.step b{{display:grid;place-items:center;background:#e8efff;color:#2c64e8;flex-shrink:0;width:35px;height:35px;border-radius:50%;font-size:17px}}.step.active{{color:#172033;font-weight:600}}.step.active b{{background:#2c64e8;color:white}}.result{{margin-top:45px;font-size:18px;color:#2c64e8;line-height:1.5}}.foot{{position:absolute;left:768px;bottom:44px;max-width:365px;font-size:14px;line-height:1.6;color:#5b6882}}</style>
 <div class="brand"><img src="/quick-preview-extension/dlook-logo.svg"><b>Lite</b></div><h1>{c['demo']}</h1>
 <div class="forum"><h2>{c['topic']}</h2><p>{c['intro']}</p><p class="source">RJ90000003</p><p class="note">{c['hint']}</p><div class="ghost"><i></i><i></i><i></i></div></div>
 <div class="steps">{''.join(f'<div class="step" id="step{i}"><b>{i+1}</b><span>{s}</span></div>' for i,s in enumerate(c['steps']))}<div class="result" id="result"></div></div><p class="foot">{c['note']}</p>
 <svg class="cursor" id="cursor" style="left:680px;top:565px" viewBox="0 0 24 31"><path d="M2 1v25l6-6 5 10 5-3-5-10h9Z" fill="#172033" stroke="white" stroke-width="2"/></svg>
 </html>'''

def item(lang, state='new-low'):
 c = COPY[lang]
 current = {'new-low':792,'low':990,'record':1386}[state]
 return dict(id='RJ90000003',found=True,title=c['title'],url='https://www.dlsite.com/home/work/=/product_id/RJ90000003.html',imageUrl='https://dlook.site/demo-cover.svg',circle={'name':c['circle']},authors=[],creators={'voice':[c['voice']]},category='music',categoryName=c['category'],floor={'id':'home','name':c['age']},ageCategory='1',releaseDate='2026-12-01',onSale=True,languages=['JPN'],rating={'stars':4.8,'count':120},salesCount=1200,price=dict(currency='JPY',current=current,original=1980,discountPercent={'new-low':60,'low':50,'record':30}[state],historicalLow=792 if state=='new-low' else 990,historicalLowOff=60 if state=='new-low' else 50,isHistoricalLow=state!='record',newLowUntil='2099-12-31T12:00:00Z' if state=='new-low' else None,saleEnd=None),editionLanguage='JPN',editions=[{'id':'RJ90000004','language':'ENG','url':'https://www.dlsite.com/home/work/=/product_id/RJ90000004.html'},{'id':'RJ90000005','language':'CHI_HANS','url':'https://www.dlsite.com/home/work/=/product_id/RJ90000005.html'}])

def setup(page, lang, state='new-low'):
 page.route('https://dlook.site/demo-cover.svg', lambda route: route.fulfill(body=COVER,content_type='image/svg+xml'))
 page.goto(BASE + '/docs/media/blank.html')
 page.set_content(demo_html(lang))
 page.evaluate('''({lang,item,base}) => {
 window.demoItem=item;
 const attach=Element.prototype.attachShadow;
 Element.prototype.attachShadow=function(options){const shadow=attach.call(this,options); window.demoShadow=shadow; return shadow;};
 const store={enabled:true,disabledSites:[],language:lang};
 window.chrome={i18n:{getUILanguage:()=>lang},runtime:{getURL:path=>base+'/quick-preview-extension/'+path,sendMessage:async message=>({items:{[item.id]:item}})},storage:{sync:{get:async()=>store},onChanged:{addListener(){}}}};
 }''',dict(lang=lang,item=item(lang,state),base=BASE))
 for name in ['core.js','i18n.js','card-style.js','vendor/qrcode.js','share-card.js','content.js']:
  page.add_script_tag(url=BASE+'/quick-preview-extension/'+name)
 page.wait_for_selector('[data-dlook-id]')
 page.wait_for_timeout(450)

def open_card(page):
 if not page.evaluate("document.querySelector('dlook-quick-preview')?.style.display === 'block'"):
  page.locator('[data-dlook-id]').hover()
 page.wait_for_function("document.querySelector('dlook-quick-preview').style.display === 'block' && window.demoShadow.querySelector('.price')")
 page.wait_for_timeout(200)

def capture_card(page, output):
 page.locator('dlook-quick-preview').screenshot(path=str(output))

def layout_html(lang, kind):
 c=COPY[lang]
 brand='<div class="brand"><img src="/quick-preview-extension/dlook-logo.svg"><b>Lite</b></div>'
 if kind=='banner':
  return f'''<html lang="{lang}"><meta charset="utf-8"><style>{STYLE}body{{width:1440px;height:480px;padding:47px 66px;background:#edf3ff;overflow:hidden}}h1{{font-size:{45 if lang=='ja' else 50}px;line-height:1.28;margin-top:30px;letter-spacing:-1px}}.sub{{font-size:20px;color:#5b6882;margin-top:18px}}.platform{{margin-top:26px;font-size:16px;color:#2c64e8}}.preview{{position:absolute;left:1050px;top:26px;width:245px;border-radius:12px;box-shadow:0 15px 34px #2c64e828}}.id{{position:absolute;left:780px;top:222px;color:#2c64e8;font-size:24px;text-decoration:underline dotted;text-underline-offset:7px}}.arrow{{position:absolute;left:815px;top:280px;color:#2c64e8;font-size:55px}}</style>{brand}<h1>{'<br>'.join(c['lines'])}</h1><p class="sub">{c['sub']}</p><p class="platform">{c['small']}</p><span class="id">RJ90000003</span><span class="arrow">↗</span><img class="preview" src="/docs/assets/preview-{lang}.png"></html>'''
 price_html=''.join(f'<div class="pricecase"><p>{label}</p><img src="/docs/assets/price-{state}-{lang}.png"></div>' for label,state in zip(c['states'],['new-low','low','record']))
 return f'''<html lang="{lang}"><meta charset="utf-8"><style>{STYLE}body{{width:1440px;height:1080px;padding:44px 54px;background:white}}h1{{font-size:38px;line-height:1.4}}.sub{{font-size:20px;color:#5b6882;margin-top:10px}}.cols{{display:grid;grid-template-columns:350px 420px 350px;gap:74px;margin-top:34px}}h2{{font-size:23px;margin-bottom:20px;line-height:1.5}}.preview{{width:340px;border-radius:12px;box-shadow:0 8px 24px #2c64e81a}}.pricecase{{margin-bottom:18px}}.pricecase p{{font-size:16px;color:#5b6882;margin-bottom:7px}}.pricecase img{{width:380px}}.settings{{margin-top:32px}}.popup{{width:300px;border:1px solid #d3def7;border-radius:12px;box-shadow:0 8px 24px #2c64e81a}}.share{{width:350px;border:1px solid #d3def7;border-radius:16px}}.desc{{font-size:18px;line-height:1.8;margin-top:22px;color:#5b6882;max-width:340px}}.foot{{position:absolute;bottom:24px;left:54px;font-size:15px;color:#5b6882}}</style><h1>{c['showcase']}</h1><p class="sub">{c['subtitle']}</p><div class="cols"><section><h2>{c['preview']}</h2><img class="preview" src="/docs/assets/preview-{lang}.png"></section><section><h2>{c['prices']}</h2>{price_html}<h2 class="settings">{c['settings']}</h2><img class="popup" src="/docs/assets/settings-{lang}.png"></section><section><h2>{c['share']}</h2><img class="share" src="/docs/assets/share-{lang}.png"><p class="desc">{c['sharetext']}</p></section></div><p class="foot">{c['note']}</p></html>'''

class QuietHandler(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass

def render():
 global BASE
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(ROOT)))
 Thread(target=server.serve_forever,daemon=True).start()
 BASE=f'http://127.0.0.1:{server.server_port}'
 try:
  with sync_playwright() as p:
   browser=p.chromium.launch()
   for lang,c in COPY.items():
    context=browser.new_context(viewport={'width':1200,'height':850},device_scale_factor=2,locale=lang,color_scheme='light',permissions=['clipboard-read','clipboard-write'])
    page=context.new_page()
    setup(page,lang)
    frames=[]; durations=[]
    def frame(ms):
     frames.append(Image.open(BytesIO(page.screenshot())).convert('RGB').resize((1200,850),Image.Resampling.LANCZOS));durations.append(ms)
    page.evaluate("document.querySelector('#step0').classList.add('active')")
    frame(1100)
    anchor=page.locator('[data-dlook-id]').bounding_box()
    ax,ay=anchor['x']+anchor['width']/2,anchor['y']+anchor['height']/2
    for n in range(1,9):
     x=680+(ax-680)*n/8;y=565+(ay-565)*n/8
     page.mouse.move(x,y)
     page.evaluate('([x,y])=>Object.assign(document.querySelector("#cursor").style,{left:x+"px",top:y+"px"})',[x,y])
     frame(65)
    open_card(page)
    capture_card(page,ASSETS/f'preview-{lang}.png')
    page.evaluate("document.querySelector('#step0').classList.remove('active');document.querySelector('#step1').classList.add('active')")
    frame(1700)
    # Use the real locally-rendered share-image canvas.
    data=page.evaluate('''async ({lang,svg})=>{const cover=new Image();cover.src='data:image/svg+xml;base64,'+svg;await cover.decode();const logo=new Image();logo.src='/quick-preview-extension/dlook-logo.svg';await logo.decode();return DLookShareCard.render(demoItem,{cover,logo,qrText:demoItem.url,language:lang}).toDataURL('image/png').split(',')[1]}''',dict(lang=lang,svg=base64.b64encode(COVER.encode()).decode()))
    (ASSETS/f'share-{lang}.png').write_bytes(base64.b64decode(data))
    # Access to the closed root is retained only by this documentation harness.
    box=page.evaluate("()=>{const r=demoShadow.querySelector('.copy').getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}}")
    page.mouse.move(box['x'],box['y'])
    page.evaluate('p=>Object.assign(document.querySelector("#cursor").style,{left:p.x+"px",top:p.y+"px"})',box)
    page.evaluate("document.querySelector('#step1').classList.remove('active');document.querySelector('#step2').classList.add('active')")
    frame(600)
    page.mouse.click(box['x'],box['y'])
    page.wait_for_function("demoShadow.querySelector('.copy').classList.contains('done')")
    assert page.evaluate('navigator.clipboard.readText()')==item(lang)['url']
    page.evaluate('text=>document.querySelector("#result").textContent=text',c['complete'])
    frame(1500)
    frames[0].save(ASSETS/f'dlook-lite-demo-{lang}.gif',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True)
    # Screenshot each price state directly from the live card.
    for state in ['new-low','low','record']:
     statepage=context.new_page();setup(statepage,lang,state);open_card(statepage)
     pagebox=statepage.evaluate("()=>{const r=demoShadow.querySelector('.price').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}}")
     statepage.screenshot(path=str(ASSETS/f'price-{state}-{lang}.png'),clip=pagebox)
     statepage.close()
    popup=context.new_page()
    popup.add_init_script('''{const lang=LANG;const data={enabled:true,disabledSites:[],language:lang};window.chrome={i18n:{getUILanguage:()=>lang},storage:{sync:{get:async()=>data,set:async values=>Object.assign(data,values)},local:{get:async()=>({})}},runtime:{getManifest:()=>({version:'0.2.8'}),sendMessage:async()=>({ok:true})},tabs:{query:async()=>[{url:'https://example.com/'}]}};}'''.replace('LANG',json.dumps(lang)))
    popup.goto(BASE+'/quick-preview-extension/popup.html')
    popup.wait_for_function("document.querySelector('#site-row').hidden === false && document.documentElement.lang === "+json.dumps(lang))
    popup.locator('body').screenshot(path=str(ASSETS/f'settings-{lang}.png'))
    popup.close()
    for kind,size in [('banner',(1440,480)),('showcase',(1440,1080))]:
     layout=context.new_page()
     layout.set_viewport_size({'width':size[0],'height':size[1]})
     layout.goto(BASE+'/docs/media/blank.html')
     layout.set_content(layout_html(lang,kind))
     layout.wait_for_function('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)')
     layout.screenshot(path=str(ASSETS/f'dlook-lite-{kind}-{lang}.png'))
     layout.close()
    context.close()
    print('Rendered',lang,flush=True)
   browser.close()
 finally:
  server.shutdown()

if __name__=='__main__':render()

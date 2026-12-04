import json,sys
D='/home/user/claude-workflow/storyboard-preview/'
F="file:///home/user/vanessaliu036-lab/comfyui_rh_minmaxh3/剪片工作區/字體/全部字體"
CSS=open(D+'v01-remake.html').read().split('<style>')[1].split('</style>')[0]
CSS+=""".real{width:100%;border-radius:12px;border:2px solid #e6c4cf;box-shadow:0 6px 18px #a64d6d22}
.ttl{position:absolute;top:24px;left:14px;right:14px;text-align:center;font-family:GH;font-size:24px;line-height:1.3}
.big{font-family:GH;color:#a64d6d}
.cap{font-size:17px;line-height:1.35}"""
def page(name,sub,frames):
  cells=[]
  for i,(lab,ttl,cap,body,big) in enumerate(frames):
    q='' if big else '<img src="qban.png" style="position:absolute;right:8px;bottom:'+'96px;width:72px">'
    cells.append(f'<div><div class=t>{lab}</div><div class=f><div class=ttl>{ttl}</div><div class=mid style="top:{120 if ttl else 70}px">{body}</div>{q}<div class=cap>{cap}</div><div class=ft><span>● AI 收入研究所</span><span>@AI收入研究所</span></div></div></div>')
  return f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><style>{CSS}</style></head><body><h1>{name}</h1><div class=sub>{sub}</div><div class=grid>{"".join(cells)}</div></body></html>'
def R(v,i): return f'<img class=real src="real/{v}_{i+1:02d}.jpg">'
HL=lambda s:s.replace('[','<span class=hl>').replace(']','</span>')
def build(v,data):
  out=[]
  for i,d in enumerate(data):
    ttl,cap=d[0],HL(d[1]); body=d[2] if len(d)>2 and d[2] else R(v,i); big=len(d)>3
    out.append((f'{i*2}s',ttl,cap,body,big))
  return out
Q='<img src="qban.png" style="width:190px">'
v02=[['任何動畫都能拆！<br><span class=hl>AI 免費幫你複製</span>','Claude 現在可以[拆解]任何動畫',Q+'<div class=card>Claude ✳　＋　/reanimate</div>',1],
['','再[一模一樣]做出來'],['','這個 Skill 叫 [/reanimate]'],['丟什麼都可以','丟一支影片、一張圖'],['丟什麼都可以','或直接貼[網址]'],
['一格一格拆','它會把[每個元素]拆開'],['一格一格拆','動多久、怎麼動'],['一格一格拆','怎麼緩動：[先加速→再減速]'],
['','再寫成 [CSS、GSAP 或 three.js]'],['','再寫成 CSS、GSAP 或 three.js'],['','那[最狂]的是什麼？'],
['','它會[錄下]自己做的版本'],['','跟原版[一格一格]比對'],['','差多少就[修多少]'],['▲ Vercel 官方範例','官方範例裡 [Vercel] 的動畫'],
['▲ Vercel 官方範例','417 格，格格[都一樣]'],['▲ Vercel 官方範例','而且⋯','<div style="position:relative;width:100%"><img class=real src="real/v02_17.jpg"><div style="position:absolute;left:28%;top:20%;width:44%;height:75%;background:#fffafb;border-radius:10px"></div><img src="qban.png" style="position:absolute;left:28%;top:18%;width:44%"></div>'],['','還能[免費]用','<div class=big style="font-size:60px">FREE</div><div class=chip>MIT 開源授權</div>'+Q,1],
['想複製哪個動畫？','先[收藏]起來',Q,1],['想複製哪個動畫？<br>留言<span class=hl>「複製」</span>','留言「複製」，[連結私訊給你]',Q,1],
['想複製哪個動畫？<br>留言<span class=hl>「複製」</span>','追蹤我，更多 AI 小魔法不漏接',Q+'<div class=input>AI 收入研究所 <span class=chip>追蹤</span></div>',1],
['想複製哪個動畫？<br>留言<span class=hl>「複製」</span>','追蹤我，更多 AI 小魔法不漏接',Q+'<div class=input>AI 收入研究所 <span class=chip>追蹤中 ✓</span></div>',1]]
N='<div class=big style="font-size:48px">%s</div><div style="font-family:HN;font-size:12px">次安裝・skills.sh 排行榜第 1 名</div>'
v03=[['裝了[四百萬次]'.replace('[','<span class=hl>').replace(']','</span>'),'裝了四百萬次的 [skill]',N%'4,088,133'],
['裝了<span class=hl>四百萬次</span>','其實它[什麼事都不會做]',N%'4,100,000'],['裝了<span class=hl>四百萬次</span>','你的 AI 會[自己學會新技能]'],
['Skill 是<span class=hl>工具包</span>','Skill 就是 AI 的[工具包]'],['Skill 是<span class=hl>工具包</span>','裝上它，它就[多會一件事]'],
['Skill 是<span class=hl>工具包</span>','你現在看到的這支影片'],['Skill 是<span class=hl>工具包</span>','就是 AI 裝了[做影片的 skill] 做的'],
['Skill 是<span class=hl>工具包</span>','問題是 skill [上百萬個]'],['Skill 是<span class=hl>工具包</span>','哪些[適合你的專案]？'],
['<span class=hl>find-skills</span> 出現了','所以 [find-skills] 就出現了'],['<span class=hl>find-skills</span> 出現了','它幫你[找尋]'],['<span class=hl>find-skills</span> 出現了','現階段[最適合你]的技能'],
['一句話<span class=hl>找到就裝</span>','你只要跟 AI 說'],['一句話<span class=hl>找到就裝</span>','它先去[排行榜]幫你查'],['一句話<span class=hl>找到就裝</span>','它[不會急著]推給你'],
['一句話<span class=hl>找到就裝</span>','先看[安裝數]、再看[是誰做的]'],['一句話<span class=hl>找到就裝</span>','最後挑出[最適合你]的'],['一句話<span class=hl>找到就裝</span>','等你確認，它就[幫你裝好]'],
['<span class=hl>二十種</span> AI 都能裝','而且[不只 Claude]'],['<span class=hl>二十種</span> AI 都能裝','Cursor、Codex、Gemini'],['<span class=hl>二十種</span> AI 都能裝','[二十種] AI 工具，它都能裝'],
['留言<span class=hl>「找技能」</span>','我把 find-skills [安裝連結]傳給你',Q+'<div class=input>找技 <span></span></div>',1],
['留言<span class=hl>「找技能」</span>','我把 find-skills [安裝連結]傳給你',Q+'<div class=input>找技能 <span class=chip>發佈</span></div>',1]]
T='<span class=hl>60 秒</span>學剪影片<br><span style="font-size:17px">教你用 Claude 剪影片</span>'
c4=['現在人人都在用 [Claude 剪影片]','但多數人把方法[鎖進課程]裡','給我 [60 秒]，整套教給你','第一步，下載 [Claude 桌面版]','在裡面打開 [Claude Code]，別用瀏覽器',
'第二步，建資料夾 [AI Video Editor]','建好[專案資料夾]','[原始素材]、[參考影片]、[匯出成品]','新開 Claude Code 對話，選[「本地」]','選這個資料夾，Claude 就能[用你的檔案]',
'第三步，裝上[剪輯工具]，共五個','[Remotion、HyperFrames] 做影片和動畫','[FFmpeg] 負責剪輯匯出','[Whisper] 生成字幕','[yt-dlp] 下載參考影片',
'不用自己裝，[貼上提示詞]就行','第四步，讓 Claude 學會[你的品味]','挑 3～5 支喜歡的影片，[貼連結]','最關鍵：[受啟發，不是照抄]','這樣你的剪輯才[不會和別人一樣]',
'最後，[照平常那樣拍]','原片丟進[「原始素材」]，再貼提示詞','Claude 會[剪掉空白、加字幕]','[配音樂、排好版]等你審','哪裡不對，直接[說大白話]',
'像「[把開頭放大一點]」，它就會改','從空資料夾到完整 Reel，[這就是全流程]','工具負責剪輯，[品味]決定其餘','留言[「editor」]，三段提示詞全發你','追蹤我，下期展示[我的剪輯風格]']
v04=[[T,c] for c in c4]
for v,d,name in [('v02',v02,'02 翻拍預覽｜AI 免費幫你複製任何動畫（43 秒）'),('v03',v03,'03 翻拍預覽｜find-skills 一句話找到就裝（46 秒）'),('v04',v04,'04 翻拍預覽｜60 秒學 Claude 剪影片（60 秒）')]:
  open(D+v+'-remake.html','w').write(page(name,'依原片每 2 秒一格逐格重做｜中間畫面＝原片真實素材｜原作者本人畫面改為 Q 版｜字體：源泉圓體 H/B/M、粉圓',build(v,d)))

from pathlib import Path
import sys,shutil
root=Path(sys.argv[1])
folder=Path(__file__).parent
if (folder/'safety').resolve()!=(root/'safety').resolve():shutil.copytree(folder/'safety',root/'safety',dirs_exist_ok=True)
dst=root/'role-designs/guide-page'
dst.mkdir(parents=True,exist_ok=True)
for n in ['guide-foreground','collection']:shutil.copyfile(folder/(n+'.webp'),dst/(n+'.webp'))
p=root/'index.html'
s=p.read_text()
if 'id="traffic-safety"' in s:sys.exit()
assert '<section id="reading-shelf"' in s
s=s.replace('额头贴着蓝色出版社社标','额前饰有书页与道路图案').replace('额头上的蓝色社标','额前的书路图案').replace('亮蓝色出版社徽贴','书页道路图案').replace('guide-foreground.webp?v=hat-badges','guide-foreground.webp?v=bookroad').replace('collection.webp?v=','collection.webp?v=bookroad-')
s=s.replace('<a href="#reading-shelf">','<a href="#traffic-safety">交通安全IP</a><a href="#reading-shelf">',1)
html="""<style>
#traffic-safety{scroll-margin-top:100px;padding-block:32px}
.safety-list{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.safety-list article{background:white;border-radius:20px;overflow:hidden;border:1px solid #dce6f2}
.safety-list button{display:block;width:100%;border:none;cursor:zoom-in;background:radial-gradient(ellipse at center,#fff,var(--wash));padding:18px}
.safety-list img{height:248px;width:100%;object-fit:contain;transition:transform .2s}
.safety-list button:hover img{transform:scale(1.05)}
.safety-list h3{font-size:18px;margin:16px 16px 6px;color:#142c49}
.safety-list p{margin:0 16px 20px;line-height:1.7;font-size:15px;color:#4c6580}
#safety-view{border:none;border-radius:22px;padding:20px;text-align:center;color:#142c49;max-width:92vw}
#safety-view::backdrop{background:#071e40aa}
#safety-view img{display:block;max-height:65vh;max-width:75vw;margin:12px auto}
#safety-view button{cursor:pointer;border:0;border-radius:22px;background:#164fd1;color:white;padding:9px 24px}
@media(max-width:920px){.safety-list{grid-template-columns:repeat(2,minmax(0,1fr))}.head nav{overflow-x:auto;white-space:nowrap;max-width:100%}.safety-list img{height:190px}}
@media(max-width:520px){.safety-list{gap:9px}.safety-list h3{font-size:15px;margin:12px 9px 6px}.safety-list p{font-size:13px;margin:0 9px 14px}.safety-list img{height:155px}}
</style>"""
html=html.replace('</style>','''#traffic-safety .safety-list button{padding:0;overflow:hidden}
#traffic-safety .safety-list img{display:block;height:auto;aspect-ratio:4/5;object-fit:cover}
.safety-list article{display:flex;flex-direction:column}
#traffic-safety .safety-list .more{margin-top:auto;background:#eff5ff;color:#124bb2;font-weight:600;padding:13px 2px;font-size:14px;cursor:pointer}
#safety-view{width:min(850px,96vw);max-width:96vw;padding:16px;max-height:94dvh}
#safety-view .tabs{display:flex;justify-content:center;gap:5px;flex-wrap:wrap;margin:12px auto}
#safety-view .tabs button{background:#edf3fb;color:#16427c;padding:9px 12px;font-size:14px}
#safety-view .tabs button[aria-pressed=true]{background:#164fd1;color:white}
#safety-view img{max-height:59dvh;max-width:100%;cursor:zoom-in}
#safety-view p{font-size:14px;color:#40536c;margin:8px}
#safety-view form{display:flex;align-items:center;justify-content:space-between}
@media(max-width:520px){#safety-view{padding:10px}#safety-view .tabs button{padding:8px 6px;font-size:13px}#traffic-safety .safety-list .more{font-size:12px}}
</style>''')
html+='<section id="traffic-safety"><div class="section-head"><h2>交通安全IP</h2><p>认识“小安家族”的四位安全讲解员，点击角色查看三视图与文创设计。</p></div><div class="safety-list">'
for i,(n,c,t) in enumerate([('交通安全主IP','d8eaff','身穿蓝白立领制服，头戴社标安全帽，手持盾牌，讲解不同出行场景中的风险与防护措施。'),('公路建设安全IP','ffebc3','身穿橙蓝工装，佩戴工具腰包和黄色安全帽，手持交通锥，讲解施工区布设和作业现场防护。'),('道路运输安全IP','ddf4ec','以方向盘和反光背心为标志，介绍出车检查、疲劳驾驶预防和行车风险。'),('水运港口安全IP','d7efff','佩戴船锚帽徽和救生衣，讲解临水作业、码头装卸和水上救生。')]):
 name=['交小安','建小安','道小安','港小安'][i]
 html+=f'<article style="--wash:#{c}"><button type="button" aria-label="放大{name}场景图"><img src="./safety/designs/{i}-1.webp?v=uniform" alt="{name} · {n}"></button><h3>{name}<span style="display:block;font-size:14px;color:#326095;margin-top:4px">{n}</span></h3><p>{t}</p><button class="more" type="button">三视图与文创设计 →</button></article>'
html+='''</div><dialog id="safety-view" aria-labelledby="safe-title"><form method="dialog"><strong id="safe-title"></strong><button>关闭</button></form><div class="tabs"><button>三视图</button><button>场景图</button><button>文创产品</button><button>原始形象</button></div><a target="_blank" rel="noopener" title="在新窗口查看大图"><img alt=""></a><p></p></dialog></section>
<script>(()=>{const d=document.querySelector('#safety-view'),pic=d.querySelector('img'),tabs=[...d.querySelectorAll('.tabs button')],products=['精装笔记本、珐琅徽章','交通锥笔筒、角色立牌','保温杯、钥匙扣','帆布袋、行李牌'],scene=['综合交通枢纽','公路施工现场','道路运输场站','港口码头'];let role=0;
function show(k){let n=d.querySelector('strong').textContent;tabs.forEach((b,j)=>b.setAttribute('aria-pressed',j===k));pic.src=k===3?'./safety/'+role+'.webp?v=uniform':'./safety/designs/'+role+'-'+k+'.webp?v=uniform';pic.alt=n+tabs[k].textContent;d.querySelector('a').href=pic.src;d.querySelector('p').textContent=['正视图　／　侧视图　／　背视图',scene[role],products[role]+'（设计效果图）',n][k]}
tabs.forEach((b,k)=>b.onclick=()=>show(k));document.querySelectorAll('.safety-list article').forEach((a,i)=>a.querySelectorAll('button').forEach((b,j)=>b.onclick=()=>{role=i;d.querySelector('strong').textContent=a.querySelector('img').alt;show(j?0:1);d.showModal()}));d.onclick=e=>{if(e.target===d)d.close()}})()</script>'''
p.write_text(s.replace('<section id="reading-shelf"',html+'<section id="reading-shelf"',1))

# Separate, script-free destinations for printed QR codes.
import json,re
from html import escape
def dataset(key):
 return json.loads(re.search('id="'+key+'"[^>]*>(.*?)</script>',s,re.S)[1])
def asset(path):
 return '../'+path.removeprefix('./') if path.startswith('./') else path
style="""*{box-sizing:border-box}body{margin:0;background:#f3f7fc;color:#102b4c;font:16px/1.6 system-ui,sans-serif}main{margin:auto;width:min(96%,980px);padding:0 9px 30px}header{padding:20px 0 12px;color:#31547a;font-weight:600}h1{font-size:clamp(25px,5vw,35px);margin:2px 0 14px;color:#0b356d}a{color:#1452ac;text-decoration:none}nav{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}nav a,article{background:white;border:1px solid #dce5f2;border-radius:15px;overflow:hidden}nav a{text-align:center;padding-bottom:9px;font-size:14px}nav b{font-size:18px;display:block}nav img{display:block;width:100%;height:clamp(126px,24vw,240px);object-fit:contain;background:linear-gradient(#deefff,#f6faff);margin-bottom:6px}article{margin:22px 0;padding:16px;scroll-margin-top:10px}article:target{border-color:#3274d8}h2{font-size:21px;margin:0}h2 small{display:block;color:#507294;font-size:15px}p{margin:8px 0 16px}figure{margin:0;text-align:center}figure img{display:block;width:100%;height:auto;max-height:60vh;object-fit:contain;border-radius:10px}figcaption{padding:6px 0 15px;color:#486486;font-size:14px}footer{display:flex;flex-wrap:wrap;gap:15px;justify-content:space-between}article>a,footer a{display:inline-block;padding:9px 12px;background:#eaf2ff;border-radius:9px;font-weight:600}.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:640px){nav{grid-template-columns:1fr 1fr}.pair{display:block}article{padding:12px}}"""
def page(slug,title,rows):
 dest=root/slug;dest.mkdir(exist_ok=True)
 cards=body=''
 for i,(name,category,desc,icon,images) in enumerate(rows):
  cards+=f'<a href="#role{i}"><img src="{icon}" alt=""><b>{name}</b>{category} ›</a>'
  body+=f'<article id="role{i}"><h2>{name}<small>{category}</small></h2><p>{escape(desc)}</p>'
  for j,(u,label) in enumerate(images):
   if j==1:body+='<div class="pair">'
   body+=f'<figure><a href="{u}"><img loading="lazy" src="{u}" alt="{name} · {label}"></a><figcaption>{label}</figcaption></figure>'
  if len(images)>1:body+='</div>'
  body+='<a href="#top">↑ 返回分类</a></article>'
 other='<a href="../ip/">出版社IP</a>' if slug=='safety' else '<a href="../safety/">交通安全IP</a>'
 (dest/'index.html').write_text(f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · 人民交通出版社</title><style>{style}</style><main id="top"><header>人民交通出版社</header><h1>{title}</h1><nav>{cards}</nav><p>点击角色查看介绍、三视图和文创设计，点击图片查看大图。</p>{body}<footer>{other}<a href="../">知识导览首页</a><a href="../report/">调研报告</a></footer></main></html>')
rows=[]
for i,(name,cat,desc) in enumerate(re.findall(r'<h3>([^<]+)<span[^>]*>([^<]+)</span></h3><p>([^<]+)</p>',html)):
 rows.append((name,cat,desc,f'{i}.webp?v=uniform',[(f'designs/{i}-{k}.webp?v=uniform',label) for k,label in [(1,'应用场景'),(0,'角色三视图'),(2,'文创设计')]]))
assert len(rows)==4
page('safety','交通安全IP · 小安家族',rows)
portraits=dataset('role-portraits');turn=dataset('turn-data')
rows=[]
for cat,name in [('出版社主IP','交小知')]+[(g['name'],g['roles'][0][1]) for g in dataset('catalog-data')]:
 info=portraits.get(name,{'src':'./role-designs/guide-page/guide-foreground.webp?v=bookroad','intro':'交小知为读者导览交通图书、课程与行业知识，串联五个专业领域的学习资源。'})
 rows.append((name,cat,info['intro'],asset(info['src']),[(asset(turn[name]['image']),'三视图与文创设计')]))
page('ip','出版社IP · 专业导览',rows)
legacy="""<script>if(location.hash==='#traffic-safety')location.replace('./safety/');else if(location.hash==='#identity')location.replace('./ip/')</script>"""
p.write_text(p.read_text().replace('<head>','<head>'+legacy,1).replace('href="#traffic-safety"','href="./safety/"',1))

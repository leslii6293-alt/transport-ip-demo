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

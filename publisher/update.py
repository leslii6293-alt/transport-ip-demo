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
</style><section id="traffic-safety"><div class="section-head"><h2>交通安全IP</h2><p>从施工现场到运输一线，认识四位交通安全讲解员。</p></div><div class="safety-list">"""
for i,(n,c,t) in enumerate([('交通安全主IP','d8eaff','蓝色安全帽上佩戴出版社社标，手持安全盾牌，讲解不同出行场景中的风险与防护措施。'),('公路建设安全IP','ffebc3','戴黄色安全帽，手持交通锥，讲解施工区布设和作业现场防护。'),('道路运输安全IP','ddf4ec','以方向盘和反光背心为标志，介绍出车检查、疲劳驾驶预防和行车风险。'),('水运港口安全IP','d7efff','佩戴船锚帽徽和救生衣，讲解临水作业、码头装卸和水上救生。')]):
 html+=f'<article style="--wash:#{c}"><button type="button" aria-label="放大{n}"><img src="./safety/{i}.webp{"?v=pressbadge" if i==0 else ""}" alt="{n}"></button><h3>{n}</h3><p>{t}</p></article>'
html+='''</div><dialog id="safety-view"><strong></strong><img alt=""><form method="dialog"><button>关闭</button></form></dialog></section><script>(()=>{const d=document.querySelector('#safety-view');document.querySelectorAll('.safety-list button').forEach(b=>b.onclick=()=>{const i=b.querySelector('img');d.querySelector('img').src=i.src;d.querySelector('strong').textContent=i.alt;d.showModal()});d.onclick=e=>{if(e.target===d)d.close()}})()</script>'''
p.write_text(s.replace('<section id="reading-shelf"',html+'<section id="reading-shelf"',1))

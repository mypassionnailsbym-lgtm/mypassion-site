"""Build the heat article using the existing blog template without rebuilding older articles."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
source = (ROOT/'scripts/build-blog.py').read_text()
namespace = {'__file__': str(ROOT/'scripts/build-blog.py')}
exec(source.split('for lang,d in LANGS.items():')[0], namespace)
data = {
'pl': ('dlaczego-paznokcie-pieka-w-lampie','Dlaczego żel piecze w lampie? Wyjaśniam, skąd bierze się ciepło podczas utwardzania, co wpływa na odczucia i jak zareagować na pieczenie.','Dłoń z pomalowanymi paznokciami wewnątrz włączonej lampy UV/LED','Ciepło podczas utwardzania żelu ma swoje wyjaśnienie. Dowiedz się, dlaczego czasem jest silniejsze i czemu nie trzeba znosić bólu.','Komfort podczas manicure','3 grudnia 2026'),
'fr': ('pourquoi-gel-chauffe-sous-lampe','Pourquoi le gel chauffe-t-il sous la lampe ? Comprenez la chaleur liée à la polymérisation et les gestes à adopter en cas de sensation de brûlure.','Main aux ongles vernis à l’intérieur d’une lampe UV/LED allumée','La chaleur pendant la polymérisation du gel s’explique. Découvrez pourquoi elle est parfois plus forte et pourquoi vous n’avez pas à supporter la douleur.','Confort pendant la manucure','3 décembre 2026'),
'en': ('why-gel-nails-burn-in-lamp','Why does gel feel hot in the nail lamp? Learn why curing releases heat, what affects the sensation and what to do if it starts to burn.','Hand with painted nails inside a switched-on UV/LED nail lamp','There is a reason gel feels warm as it cures. Learn why the heat can sometimes feel stronger and why you do not have to put up with pain.','Comfort during a manicure','3 December 2026'),
'nl': ('waarom-gel-brandt-in-nagellamp','Waarom voelt gel heet aan in de nagellamp? Lees hoe warmte ontstaat tijdens het uitharden en wat je doet bij een branderig gevoel.','Hand met gelakte nagels in een ingeschakelde UV/LED-nagellamp','Warmte tijdens het uitharden van gel is te verklaren. Ontdek waarom die soms sterker aanvoelt en waarom je geen pijn hoeft te verdragen.','Comfort tijdens een manicure','3 december 2026')}
for lang, values in data.items():
 d=namespace['LANGS'][lang]
 d.update(zip(('slug','desc','alt','excerpt','category','date'),values))
 d.update(content=f'heat/{lang}.md',iso_date='2026-12-03',width=1254,height=1254,photo_width=640)
namespace['IMAGE']='/images/blog-pieczenie-w-lampie.webp'
for lang,d in namespace['LANGS'].items():
 path=namespace['article_path'](lang)
 dest=ROOT/path.strip('/')/'index.html'
 dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text(namespace['page'](lang,True),encoding='utf-8')
 card=re.search(r'<article class="article-card">.*?</article>',namespace['page'](lang),re.S).group(0)
 guide=ROOT/d['path'].strip('/')/'index.html'
 text=guide.read_text()
 if f'href="{path}"' not in text:
  guide.write_text(text.replace('<article class="article-card">',card+'\n<article class="article-card">',1))
 sitemap=ROOT/'sitemap.xml'
 xml=sitemap.read_text()
 url=namespace['BASE']+path
 if '<loc>'+url+'</loc>' not in xml:
  sitemap.write_text(xml.replace('</urlset>',f'<url><loc>{url}</loc><lastmod>2026-12-03</lastmod></url>\n</urlset>'))
print('Built four heat articles and updated four guides and sitemap.')

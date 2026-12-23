# Builds every page of kristinajoy.com. To add or change a painting, edit the lists below and run: python3 tools/build.py
# The contact email is read from the SITE_EMAIL setting. Without it, pages offer text message and Instagram only.
import os,re,html
from urllib.parse import quote
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); I=W+'/images/'
BASE='https://www.kristinajoy.com'; MAIL=os.environ.get('SITE_EMAIL','').strip()
IG='https://www.instagram.com/kristinajoyartwork/'
def size(n):
    b=open(I+n+'.jpg','rb').read(); i=2
    while True:
        m,l=b[i+1],b[i+2]*256+b[i+3]
        if m in(0xC0,0xC1,0xC2): return b[i+7]*256+b[i+8],b[i+5]*256+b[i+6]
        i+=2+l
e=html.escape
# ---------- PAINTINGS ----------
AV,SO='Available','Sold'
FORSALE=[ # image, title, details, status, own page, price
 ('bird-be-still','Be Still','8 × 10 in. · oil on canvas panel · unframed',AV,'be-still','$145'),
 ('bird-soaring-swallow','Soaring Swallow','11 × 14 in. · oil on canvas panel · unframed',AV,'soaring-swallow','$175'),
 ('bird-great-blue-heron','Great Blue Heron','30 × 40 in. · oil on canvas · local pickup in Duluth',AV,None,None),
 ('sacred-mother-mary','Mother Mary','18 × 22 in. · oil on canvas panel',AV,'mother-mary',None),
 ('sacred-jesus-king-of-sorrows','Jesus King of Sorrows','8 × 10 in. · oil on canvas panel',AV,'jesus-king-of-sorrows',None),
 ('sacred-saint-joseph-and-infant-jesus','Saint Joseph and the Infant Jesus','30 × 40 in. · oil on canvas',AV,'saint-joseph-and-infant-jesus',None),
 ('sacred-our-lady-perpetual-help','Our Lady of Perpetual Help','36 × 48 in. · oil on canvas',AV,'our-lady-perpetual-help',None),
 ('sacred-immaculate-conception','The Immaculate Conception','24 × 48 in. · oil on canvas',AV,'immaculate-conception',None),
 ('sacred-saint-carlos-acutis','Saint Carlos Acutis','5 × 7 in. · oil on canvas',AV,'saint-carlos-acutis',None),
 ('sacred-agony-in-the-garden','Agony in the Garden','Oil on canvas',AV,None,None),
 ('sacred-saint-joseph-icon','Saint Joseph Icon','Original painting',AV,None,None),
 ('nature-apple-blossoms','Apple Blossoms (large)','Oil painting · ask me for the size',AV,None,None),
 ('nature-bloom','Bloom','Oil painting · ask me for the size',AV,None,None),
 ('nature-apple-blossoms-square','Apple Blossoms (square)','24 × 24 in. · oil painting',AV,None,None),
 ('nature-iris','Iris','40 × 30 in. · oil painting',AV,None,None)]
SALE=lambda k:[p for p in FORSALE if p[0].startswith(k)]
SACRED=[ # image, title, size, status, own page
 ('sacred-saint-michael','Saint Michael','36 × 48 in.',SO,'saint-michael'),('sacred-the-trinity','The Trinity','30 × 40 in.',SO,'the-trinity'),
 ('sacred-immaculate-conception','The Immaculate Conception','24 × 48 in.',AV,'immaculate-conception'),
 ('sacred-saint-joseph-and-infant-jesus','Saint Joseph and the Infant Jesus','30 × 40 in.',AV,'saint-joseph-and-infant-jesus'),
 ('sacred-our-lady-perpetual-help','Our Lady of Perpetual Help','36 × 48 in.',AV,'our-lady-perpetual-help'),
 ('sacred-mother-mary','Mother Mary','18 × 22 in.',AV,'mother-mary'),
 ('sacred-agony-in-the-garden','Agony in the Garden','',AV,None),
 ('sacred-lost-sheep','The Lost Sheep','22 × 28 in.',SO,'lost-sheep'),
 ('sacred-jesus-king-of-sorrows','Jesus King of Sorrows','8 × 10 in.',AV,'jesus-king-of-sorrows'),
 ('sacred-saint-raphael','Saint Raphael','11 × 14 in.',SO,'saint-raphael'),
 ('sacred-saint-carlos-acutis','Saint Carlos Acutis','5 × 7 in.',AV,'saint-carlos-acutis'),
 ('sacred-luisa-piccarreta','Servant of God Luisa Piccarreta','Painted with my mom, Mona Nelson. Free print!',SO,'luisa-piccarreta'),
 ('sacred-our-lady-green-veil','Our Lady','',None,None),('sacred-saint-joseph-icon','Saint Joseph Icon','',AV,None),
 ('sacred-crucifixion-icon','Crucifixion Icon','',None,None),('sacred-padre-pio','Saint Padre Pio','',None,None),
 ('sacred-child-in-prayer','Child in Prayer','',None,None),('sacred-priest','Portrait of a Priest','',None,None)]
NATURE=[
 ('Blossoms and Flowers',[('nature-apple-blossoms','Apple Blossoms (large)','',AV),('nature-bloom','Bloom','',AV),('nature-iris','Iris','40 × 30 in.',AV),
  ('nature-spring-comes-quietly','Spring Comes Quietly','30 × 30 in.',None),('nature-blossoms-2','Blossoms II','40 × 30 in.',None),('nature-apple-blossoms-square','Apple Blossoms (square)','24 × 24 in.',AV),
  ('nature-stronger-together','Stronger Together','24 × 30 in.',None),('nature-love-always','Love Always','24 × 30 in.',None),('nature-be-true','Be True','24 × 18 in.',None),
  ('nature-for-you','For You','',None),('nature-blue-poppy','Fairy Flower','',SO),('nature-midnight-lullaby','Midnight Lullaby','',SO)]),
 ('Lake, Sky and Forest',[('nature-the-deeps','The Deeps','40 × 30 in.',SO),('nature-forest-stream','Forest Stream','',None),('nature-clouds-over-the-lake','Clouds over the Lake','',None),
  ('nature-beach-morning','Beach Morning','',None),('nature-on-the-other-side','On the Other Side','',None),('nature-lake-superior','Lake Superior','',None),('nature-lake-superior-1','Lake Superior I','',None),
  ('nature-lake-superior-2','Lake Superior II','',None),('nature-lake-superior-3','Lake Superior III','',None),('nature-lake-superior-4','Lake Superior IV','',None)]),
 ('Fruit and Branches',[('nature-new-arrivals','New Arrivals','40 × 30 in.',None),('nature-crab-apples-2','Crab Apples II','40 × 30 in.',None),('nature-crab-apples-3','Crab Apples III','24 × 48 in.',SO),
  ('nature-when-you-least-expect-it','When You Least Expect It','40 × 30 in.',None),('nature-slice-of-heaven','Slice of Heaven','40 × 30 in.',None),('nature-peaches','Peaches','',None)]),
 ('Animals',[('nature-white-dog','White Dog','',None),('nature-koi','Koi','Detail',SO)])]
FIRST=['bluebird-on-branch','cardinal-with-spruce','goldfinch-on-coneflower','robin-with-dandelions','barn-swallow','chickadee-on-blue-sky','blue-jay-on-branch','oriole-on-trunk','hummingbird-with-flowers','owl','two-sparrows-together','cedar-waxwing-with-holly']
def mix(x): # mixes the species so the gallery is not ten chickadees in a row
    import hashlib; return hashlib.md5(x.encode()).hexdigest()
def birds():
    sale={f[0] for f in FORSALE}
    n=[f[5:-4] for f in os.listdir(I) if f.startswith('bird-') and not f.endswith('-s.jpg') and f[:-4] not in sale]
    n.sort(key=lambda x:(FIRST.index(x) if x in FIRST else 99,mix(x)))
    def t(x):
        s='Great Horned Owl' if x=='owl' else x.replace('-',' ').title()
        for w in('On','In','With','At'): s=s.replace(f' {w} ',f' {w.lower()} ')
        return s.replace('Close Up','Close-Up').replace('Black Eyed','Black-Eyed')
    return [('bird-'+x,t(x),'',None,None) for x in n]
# ---------- PAINTING STORIES ----------
def P(*a): return ''.join(f'<p>{x}</p>' for x in a)
STORY={ # close-up photos, where it is, story
 'saint-michael':([1,2,3,5],'Holy Family Catholic Church, Duluth, MN',P('My oil painting of Saint Michael was inspired by Guido Reni, who painted Saint Michael in 1635. The original painting is in Santa Maria della Concezione dei Cappuccini in Rome, Italy.')),
 'the-trinity':([2,3,6,7,4],'St. Bernard of Clairvaux, Madison, WI',P('My oil painting of The Trinity was inspired by the artist Andrei Rublev, who painted The Trinity in the 1400s. The original is from the Trinity Lavra in Sergiyev Posad, Russia.')),
 'mother-mary':([1,2],'Duluth, MN',P('An oil painting of Mother Mary. It is my own original work.','<em>His mother said to the servants, “Do whatever he tells you.”</em> John 2:5')),
 'jesus-king-of-sorrows':([],'Duluth, MN',''),
 'saint-joseph-and-infant-jesus':([2,4,5],'Temporarily at Saint Michael Catholic Church, Duluth, MN',P('My oil painting of Saint Joseph with Jesus was inspired by <em>Saint Joseph with the Infant Jesus</em> by <a href="https://en.wikipedia.org/wiki/Guido_Reni">Guido Reni</a>, c. 1635.')),
 'our-lady-perpetual-help':([1,2,3],'Duluth, MN',P('My oil painting of Our Lady of Perpetual Help was inspired by an icon painted sometime between 1325 and 1480. The original is in the Church of Saint Alphonsus Liguori in Rome, Italy.')),
 'immaculate-conception':([3,4,5,6,1],'Cathedral of Our Lady of the Rosary, Duluth, MN',P('My oil painting of The Immaculate Conception was inspired by Tiepolo, who painted The Immaculate Conception in the 1700s. It was one of seven altarpieces King Charles III of Spain commissioned from him in 1767 for the Church of Saint Pascual in Aranjuez.')),
 'saint-raphael':([3,4,6,0],'Madison, WI',P('<em>“I shall now tell you the whole truth and conceal nothing at all from you. I have already said to you, ‘A king’s secret should be kept secret, but one must declare the works of God with due honor.’”</em>','<em>“I am Raphael, one of the seven angels who stand and serve before the Glory of the Lord.”</em>','Tobit 12:11 and 15')),
 'lost-sheep':([1,2,3,4],'Stonington, CT',P('I painted this piece after a famous artwork called <em>The Lost Sheep</em> by British artist Alfred Usher Soord, first shown in 1898 at the Royal Academy. It illustrates the story of the Lost Sheep from the Bible (Matthew and Luke).')),
 'saint-carlos-acutis':([1,2,3,6],'Duluth, MN',P('This is an original oil painting of Saint Carlos Acutis, patron saint of the internet. He was canonized on September 7, 2025.','I painted the number “136” on his shirt because, while living on earth, Carlos documented 136 Eucharistic miracles, all recognized by the Catholic Church. Since he is the saint “connected” to the internet, I painted the Wi-Fi symbol on his shirt too. And the halo around his head is a symbol of his sainthood.')+'<h2>About Saint Carlos</h2>'+P('Carlos Acutis was born in London in 1991. He was an Italian teenager who died from leukemia at age 15. He had a deep Catholic faith, a love for the Eucharist and a passion for using technology to evangelize.','You can <a href="https://www.miracolieucaristici.org/galleria/en/galleria.html">view the 136 documented miracles in this online gallery</a>.')+'<h2>The miracles</h2>'+P('Two healing miracles were attributed to Carlos for his canonization.','One was a boy from Brazil named Mattheus, who suffered from a pancreatic condition. He was very underweight, eating was extremely difficult and he was not expected to live long. His mom prayed at a prayer service for Carlos’ intercession for her son. Later the boy said he was healed and began to eat solid food.','The second was a young woman from Florence named Valeria Valverde, who had a biking accident. Doctors were unsure she would survive. Her mother prayed for her at Carlos’ tomb in Assisi. Soon after, Valeria began to breathe on her own and the hemorrhage went away.'))}
# ---------- PAGE PIECES ----------
NAV=[('available','Available'),('birds','Birds'),('sacred-art','Sacred Art'),('nature','Nature'),('about','About'),('contact','Contact')]
PAGES=[]
def page(slug,title,desc,body,cur='',share='bird-bluebird-on-branch',index=True):
    nav=''.join(f'<a href="{s}.html"{" aria-current=page" if s==cur else ""}>{t}</a>' for s,t in NAV)
    url=BASE+'/'+('' if slug=='index' else slug)
    t='Kristina Joy | Oil Paintings of Birds, Sacred Art and Nature' if slug=='index' else f'{title} | Kristina Joy'
    mail=f'<a href="mailto:{MAIL}">{MAIL}</a> &nbsp; ' if MAIL else ''
    out=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/images/{share}.jpg"><meta property="og:type" content="website">
<link rel="icon" href="images/icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css"></head>
<body><a class="skip" href="#main">Skip to the paintings</a>
<header><a class="logo" href="./">Kristina Joy</a><button class="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav">{nav}</nav></header>
<main id="main">{body}</main>
<footer><p class="logo">Kristina Joy</p><p>Original oil paintings from Duluth, Minnesota</p><p>{mail}<a href="sms:+12183492771">Text (218) 349-2771</a></p>
<p><a href="{IG}">Instagram</a> &nbsp; <a href="crayon-drawings.html">Crayon drawings</a></p><p class="small">All artwork © Kristina Joy. Please ask before using any image.</p></footer>
<script src="site.js"></script></body></html>'''
    open(f'{W}/{slug}.html','w').write(out)
    if index: PAGES.append(url)
def img(n,alt,small=True,lazy=True,sizes='(max-width:700px) 50vw, 360px'):
    w,h=size(n); sw=round(w*720/max(w,h)) if max(w,h)>720 else w
    return f'<img src="images/{n}{"-s" if small else ""}.jpg" srcset="images/{n}-s.jpg {sw}w, images/{n}.jpg {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""}>'
def ask(t): return f'mailto:{MAIL}?subject={quote("Your painting: "+t)}' if MAIL else 'contact.html'
def card(p):
    n,t,d,s,pg=(tuple(p)+(None,))[:5]
    cap=f'<span class="t">{e(t)}</span>'+(f'<span class="d">{e(d)}</span>' if d else '')+(f'<span class="badge {s.lower()}">{s}</span>' if s else '')
    link=f'href="{pg}.html"' if pg else f'href="images/{n}.jpg" data-zoom data-ask="{e(ask(t))}"'
    return f'<a class="card" {link}>{img(n,t+", oil painting by Kristina Joy")}<span class="cap">{cap}</span></a>'
def grid(l): return '<div class="grid">'+''.join(card(p) for p in l)+'</div>'
def head(t,sub): return f'<div class="head"><h1>{t}</h1><p>{sub}</p></div>'
def salecard(p):
    n,t,d,s,pg,price=p
    im=img(n,t+', oil painting by Kristina Joy')
    im=f'<a href="{pg}.html">{im}</a>' if pg else f'<a href="images/{n}.jpg" data-zoom data-ask="{e(ask(t))}">{im}</a>'
    b=f'<a class="btn" href="{pg}.html">View and buy</a>' if price else (f'<a class="btn" href="{pg}.html">See this painting</a>' if pg else f'<a class="btn" href="{e(ask(t))}">Ask about this painting</a>')
    return f'<article class="sale">{im}<h3>{e(t)}</h3><p>{e(d)}</p><p class="price">{price or "Contact me for the price"}</p>{b}</article>'
sales=lambda l:'<div class="sales">'+''.join(salecard(p) for p in l)+'</div>'
def big(n,t): return f'<a class="big" href="images/{n}.jpg" data-zoom>{img(n,t+", oil painting by Kristina Joy",False,False,"(max-width:900px) 92vw, 620px")}</a>'
# ---------- PAGES ----------
B=birds()
verse='<blockquote class="verse"><p>Look at the birds of the air: they neither sow nor reap nor gather into barns, and yet your heavenly Father feeds them. Are you not of more value than they?</p><cite>Matthew 6:26</cite></blockquote>'
tile=lambda n,t,d,h:f'<a class="tile" href="{h}.html">{img(n,"",sizes="(max-width:800px) 90vw, 380px")}<strong>{t}</strong><span>{d}</span></a>'
page('index','Home','Original oil paintings of birds, sacred art and nature by Kristina Joy, a painter in Duluth, Minnesota.',
f'''<section class="hero"><div><h1>Original oil paintings of the birds God cares for</h1><p>I’m Kristina Joy, a painter in Duluth, Minnesota. I paint birds, sacred art and nature.</p><p class="row"><a class="btn" href="available.html">See available paintings</a><a class="btn line" href="birds.html">Browse the birds</a></p></div>{img('bird-bluebird-on-branch','Bluebird on a branch, oil painting by Kristina Joy',False,False,'(max-width:800px) 92vw, 480px')}</section>
<section><h2>Available now</h2>{sales(SALE("bird"))}<p class="more"><a href="available.html">See all available paintings</a></p></section>
<section><h2>Portfolio</h2><div class="tiles">{tile('bird-goldfinch-on-coneflower','Birds','Cardinals, chickadees, blue jays and friends','birds')}{tile('sacred-saint-joseph-and-infant-jesus','Sacred Art','Saints, icons and paintings for churches','sacred-art')}{tile('nature-iris','Nature','Blossoms, orchards and Lake Superior','nature')}</div></section>
{verse}
<section class="split">{img('me-easel','Kristina Joy beside her easel',sizes='(max-width:800px) 92vw, 460px')}<div><h2>Hi! I’m Kristina Joy</h2><p>For years my mom has had a tiny ceramic sparrow that sits in a tiny nest. She’s always said that bird reminds her that if God cares for the sparrow, He cares for her as well.</p><p>That little bird reminder has stayed with me. Birds are small and vulnerable, like us. Yet no matter what happens to them, God always has them in His hand.</p><p><a class="btn line" href="about.html">More about me</a></p></div></section>''')
page('available','Available Paintings','Original oil paintings available now from Duluth artist Kristina Joy: birds, sacred art and nature.',
 head('Available Paintings','Each one is an original oil painting, painted by hand in my Duluth studio. If you love one in the portfolio that isn’t listed here, just ask me about it. I accept PayPal and Venmo.')+f'<section><h2>Birds</h2>{sales(SALE("bird"))}</section><section><h2>Sacred Art</h2>{sales(SALE("sacred"))}</section><section><h2>Nature</h2>{sales(SALE("nature"))}</section><section class="note"><h2>Would you like something painted just for you?</h2><p>I accept commissions of all sizes. Tell me what you have in mind.</p><a class="btn" href="contact.html">Contact me</a></section>','available','bird-soaring-swallow')
page('birds','Bird Paintings','A gallery of original oil paintings of birds by Minnesota artist Kristina Joy: cardinals, chickadees, blue jays, robins, goldfinches and more.',
 head('Birds','Birds are my favorite subject. Many of these have already flown to new homes. Tap any painting to see it larger.')+f'<section><h2>Available now</h2>{sales(SALE("bird"))}</section><section><h2>Bird portfolio</h2>{grid(B)}</section>'+verse,'birds')
page('sacred-art','Sacred Art','Sacred art and Catholic icons in oil by Kristina Joy, including paintings in churches in Duluth, Minnesota and Madison, Wisconsin.',
 head('Sacred Art','My sacred paintings hang in churches in Duluth, Minnesota and Madison, Wisconsin. Tap a painting to see more.')+f'<section>{grid(SACRED)}</section>','sacred-art','sacred-saint-joseph-and-infant-jesus')
page('nature','Nature Paintings','Oil paintings of blossoms, orchards, Lake Superior and animals by Duluth artist Kristina Joy.',
 head('Nature','Blossoms, orchards, big skies and Lake Superior. Tap any painting to see it larger.')+''.join(f'<section><h2>{e(t)}</h2>{grid(l)}</section>' for t,l in NATURE)+'<section class="note"><h2>Is there one you’d love to have?</h2><p>Ask me if it’s still available.</p><a class="btn" href="contact.html">Contact me</a></section>','nature','nature-bloom')
def buy(slug,n,t,sz,price,url,room):
    page(slug,t,f'{t}, an original {sz} oil painting by Kristina Joy. {price}.',f'<div class="work">{big(n,t)}<div class="info"><h1>{t}</h1><p>Oil paint on canvas panel<br>{sz}<br>Unframed</p><p class="price">{price}</p><p>$10 shipping by USPS in the USA</p><p><a class="btn" href="{url}">Purchase with PayPal</a></p><p>Would you rather use Venmo? <a href="contact.html">Contact me</a> and I’ll help you.</p><p><a href="{ask(t)}">Ask me a question</a></p></div></div><section class="wide">{img(room,t+" shown framed in a room (example)",sizes="(max-width:900px) 92vw, 800px")}<p class="small">An example of how it could look framed. The painting is sold unframed.</p></section><p class="more"><a href="available.html">Back to available paintings</a></p>','available',n)
buy('be-still','bird-be-still','Be Still','8 × 10 in.','$145','https://www.paypal.com/ncp/payment/TK6CL5YQT3JGQ','room-be-still')
buy('soaring-swallow','bird-soaring-swallow','Soaring Swallow','11 × 14 in.','$175','https://www.paypal.com/ncp/payment/2ETDBPXC253FY','room-soaring-swallow')
for n,t,d,s,pg in SACRED:
    if pg not in STORY: continue
    xs,loc,txt=STORY[pg]
    b=f'<p><a class="btn" href="{ask(t)}">Ask about this painting</a></p>' if s==AV else ''
    ex='<section><h2>A closer look</h2><div class="grid">'+''.join(f'<a class="card" href="images/x-{pg}-{i}.jpg" data-zoom>{img(f"x-{pg}-{i}",t+", detail or studio photo")}</a>' for i in xs)+'</div></section>' if xs else ''
    med='Oil on canvas panel' if pg in('mother-mary','jesus-king-of-sorrows') else 'Oil on canvas'
    page(pg,t,f'{t}, an original oil painting by Kristina Joy. {d} {med}.',f'<div class="work">{big(n,t)}<div class="info"><h1>{t}</h1><p><span class="badge {s.lower()}">{s}</span></p><p>{med}<br>{d}<br>{loc}</p>{b}{"<p>I accept PayPal and Venmo.</p>" if s==AV else ""}{txt}</div></div>{ex}<p class="more"><a href="sacred-art.html">Back to Sacred Art</a></p>','sacred-art',n)
LC='https://www.littlechildreninthedivinewill.com'
page('luisa-piccarreta','Free Print of Luisa Piccarreta','Free art print of Servant of God Luisa Piccarreta, painted by Mona Nelson and Kristina Joy Nelson.',
f'''<div class="work">{big('sacred-luisa-piccarreta','Servant of God Luisa Piccarreta')}<div class="info"><h1>Free print of Servant of God Luisa Piccarreta</h1><p>Would you like a picture of Luisa to hang on your wall? You may download this painting for free and print it anywhere in the world.</p><p><a class="btn" href="files/Luisa-Piccarreta-Painting-by-Mona-and-Kristina-Joy-Nelson.jpg" download>Download the painting</a></p><p>You may use it for brochures, posters and anything else that promotes the Divine Will. It just cannot be sold.</p><p>Send the picture to any local printer. If they ask about copyright, show them this page: the artists give full permission to print and share this image.</p><p>The original painting is sold.</p></div></div>
<section class="split">{img('x-luisa-studio','Kristina Joy and Mona Nelson painting the portrait of Luisa',sizes='(max-width:800px) 92vw, 460px')}<div><h2>A work of love</h2><p>My mom, <a href="https://www.monanelson.com/">Mona Nelson</a>, and I painted this portrait together. Behind Luisa is the cosmos, a symbol of all the creation rounds she prayed to thank, praise, love and glorify God in all His Fiats of Creation.</p><p>She holds a pen so viewers remember that she painstakingly wrote all the volumes with only a 1st grade education. Part of a volume can be seen at the bottom of the painting. She gives a little smile as she communes with Jesus in the interior of her soul.</p></div></section>
<section class="text"><h2>Who is Luisa Piccarreta?</h2><p><a href="{LC}/who-is-luisa-piccarreta">Luisa</a> was an Italian lady who lived from 1865 to 1947. Jesus dictated to her 36 volumes that were compiled into the <a href="{LC}/book-of-heaven">Book of Heaven</a>. The volumes reveal how God’s Kingdom, His Divine Will, would come to reign here on earth. Luisa was a victim soul; she suffered greatly to help mitigate chastisements.</p><p>She also wrote the <a href="https://www.blancpublishing.com/store/p5/Passion.html">Hours of the Passion</a> and the <a href="{LC}/luisa-piccarreta-books">Virgin Mary in the Kingdom of the Divine Will</a>. One of her main confessors was <a href="https://en.wikipedia.org/wiki/Annibale_Maria_di_Francia">Saint Hannibale di Francia</a>. Saint Padre Pio knew of her and was a fan too!</p><p><a class="btn line" href="files/Divine-Will-Prayer-Card.png" download>Download the prayer card</a></p></section>''','sacred-art','sacred-luisa-piccarreta')
page('about','About','Kristina Joy is an oil painter in Duluth, Minnesota. Her work includes birds and sacred art in churches in Minnesota and Wisconsin.',
f'''<section class="split top">{img('me-studio','Kristina Joy painting in her Duluth studio',False,False,'(max-width:800px) 92vw, 460px')}<div><h1>Meet Kristina Joy</h1><p>Hello! I am a Minnesota oil painter whose work points back to one simple truth: God’s care reaches to everything He made, from the heavens to the smallest sparrow.</p><p>Working primarily in oils, I paint with a focus on color and the quiet personality of each subject. My work has grown in two directions, both from the same root.</p><h2>Birds</h2><p>Birds are my primary subject matter. These lovely paintings can be hung in kitchens, hallways, or bedrooms—anywhere ordinary life happens and where it’s essential to remember that you’re always held by the One who created you. The God who feeds the birds of the air cares for you, too.</p></div></section>
<section class="text"><h2>Sacred Art</h2><p>My sacred art paintings hang in Our Lady of the Rosary Cathedral (<a href="immaculate-conception.html">The Immaculate Conception</a>), Saint Michael’s Catholic Church (<a href="saint-joseph-and-infant-jesus.html">Saint Joseph and the Infant Jesus</a>), and Holy Family Catholic Church (<a href="saint-michael.html">Saint Michael</a>) in Duluth, Minnesota. I also have a painting of the famous <a href="the-trinity.html">Trinity</a> painting in Saint Bernard of Clairvaux in Madison, Wisconsin.</p>
<h2>Background</h2><p>I grew up in a creative home with a mom who is also a professional painter and a dad who can make just about anything (he’s framed many of my paintings!).</p><p>I trained at the Minneapolis College of Art and Design, then spent one year teaching art in Guadalajara, Mexico, before opening my own art studio in Duluth’s historic DeWitt-Seitz Marketplace.</p><p>Today, I share an art studio with my mom in Duluth, Minnesota, with a beautiful view of Lake Superior.</p><p><a href="crayon-drawings.html">See my crayon drawings</a></p>
<h2>Artist Statement</h2><p>Birds are joyful creatures to me. When I paint them, I’m not only trying to capture feathers or form, but the feeling they carry: movement, fragility, freedom, longing, and grace.</p><p>My work is rooted in observation and emotion. I’m drawn to the way a bird is both delicate and resilient at the same time. A tilted head, a pause on a branch, light catching the softness of a wing, or the quick escape from a predator. Through oil paint, I capture those moments and give them a lasting presence.</p><p>Nature has a way of speaking gently or strongly. Birds are part of nature’s gentle language. In a noisy and hurried world, I want my paintings to be a reminder of beauty, peace, and the sacredness woven into ordinary life.</p><p>Each painting is created with care, layering color, texture, and light to bring warmth and life to the canvas. My hope is that the viewer not only sees a bird, but feels a sense of connection, wonder, and calm that draws them closer to the One who made it.</p><p>Scripture says not one sparrow is forgotten before God. I hope my paintings help people remember that they aren’t forgotten either.</p><p><a class="btn" href="available.html">See available paintings</a></p></section>''','about','me-studio')
mailblock=f'<h2>Email</h2><p class="bigtext"><a href="mailto:{MAIL}">{MAIL}</a></p>' if MAIL else ''
page('contact','Contact','Contact Duluth oil painter Kristina Joy about a painting or a commission.',
f'''<section class="split top">{img('me-heron','Kristina Joy holding her Great Blue Heron painting',False,False,'(max-width:800px) 92vw, 460px')}<div><h1>Contact</h1><p>I’m always happy to hear from you. Ask me about a painting, a commission or anything else. I accept PayPal and Venmo.</p>{mailblock}<h2>Text</h2><p class="bigtext"><a href="sms:+12183492771">(218) 349-2771</a></p><h2>Find me online</h2><p><a href="{IG}">Instagram: @kristinajoyartwork</a></p></div></section>''','contact','me-heron')
yt=['-wm7U8xpRok','B0VfUCKtVv4','DHF7V_cA6Qg','fTah24Ns8V4','TTWI7T_g_rs']
page('crayon-drawings','Crayon Drawings','Crayola crayon drawings by Kristina Joy, who studied under master crayon artist Don Marco.',
 head('My Crayon Drawings','It takes a lot of practice and knowledge. I studied how to color with crayons for over a year before branching out on my own. My art teacher was Don Marco, the Master crayon artist. He has now passed away, but his memory forever lives on in the knowledge he passed on to me. And I am forever grateful.')+'<section><div class="grid">'+''.join(f'<a class="card" href="images/x-crayon-drawings-{i}.jpg" data-zoom>{img(f"x-crayon-drawings-{i}",a)}</a>' for i,a in [(2,'Tiger, crayon drawing'),(1,'Girl with butterflies, crayon drawing'),(8,'Peacock, crayon drawing'),(5,'Resting dog, crayon drawing'),(3,'White cat, crayon drawing'),(6,'Two boys on a farm, crayon drawing'),(7,'Citrus slices, crayon drawing'),(4,'Portrait of a man in black and white')])+'</div></section><section class="text"><h2>Try it yourself</h2><p>I recommend the 96 box. It has all the colors you’ll ever need. Layer the colors and you will find that whatever color you wish to make can be created!</p></section><section><h2>Watch and learn</h2><div class="vids">'+''.join(f'<iframe src="https://www.youtube-nocookie.com/embed/{v}" title="Crayon drawing video {i+1}" loading="lazy" allowfullscreen></iframe>' for i,v in enumerate(yt))+'</div></section>','','x-crayon-drawings-2')
# old Squarespace addresses keep working
for old,new in {'paintings-of-birds-for-sale':'birds','kristinajoy':'about','about-1':'about','portfolio':'birds','legal':'contact','resting-blue-jay':'available'}.items():
    open(f'{W}/{old}.html','w').write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Kristina Joy</title><link rel="canonical" href="{BASE}/{new}"><meta http-equiv="refresh" content="0;url={new}.html"><a href="{new}.html">This page has moved</a></html>')
page('404','Page not found','Page not found','<div class="head"><h1>This bird has flown</h1><p>That page isn’t here anymore. <a href="/">Go to the home page</a></p></div>',index=False)
s=open(W+'/404.html').read(); s=re.sub(r'(href|src)="(?!https?:|/|#|mailto:|sms:)(\./)?',r'\1="/',s); open(W+'/404.html','w').write(s)
open(W+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in PAGES)+'</urlset>')
open(W+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n'); open(W+'/.nojekyll','w').close()
print(len(PAGES),'pages;',len(B)+3,'birds;',len(SACRED),'sacred;',sum(len(l) for _,l in NATURE),'nature; contact email set:',bool(MAIL))

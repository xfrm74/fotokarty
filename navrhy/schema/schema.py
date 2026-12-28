K,G,R,B='#222','#d9d7d3','#c0283a','#fbfaf8'
def T(x,y,s,c=K,n=22,a='start'): return f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{a}">{s}</text>'
def frame(x,y,w,h):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="3"/>'
    for i in (1,2):
        s+=f'<path d="M{x+w*i/3} {y}v{h}M{x} {y+h*i/3}h{w}" stroke="#999" stroke-width="1" stroke-dasharray="6 6" fill="none"/>'
    return s
def af(x,y,d=18): return f'<rect x="{x-d}" y="{y-d}" width="{2*d}" height="{2*d}" fill="none" stroke="{R}" stroke-width="4"/>'
def page(name,title,body):
    open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" font-family="system-ui,sans-serif"><rect width="960" height="560" fill="{B}"/>{T(30,42,title,n=30)}{body}</svg>')

# 008: hlava = trojúhelníky a lichoběžník
s=T(30,82,'záběr',n=20)+frame(30,95,420,420)
s+=f'<g fill="{G}" stroke="{K}" stroke-width="3" stroke-linejoin="round"><path d="M150 180L135 110L205 165ZM330 180L345 110L275 165Z"/><path d="M150 175Q240 140 330 175L320 270L270 380Q240 400 210 380L160 270Z"/><path d="M170 340L130 515H350L310 340L270 385Q240 405 210 385Z"/></g>'
s+=f'<ellipse cx="240" cy="370" rx="28" ry="20" fill="{K}"/><circle cx="198" cy="235" r="9" fill="{K}"/><circle cx="282" cy="235" r="9" fill="{K}"/>'+af(198,235)
s+=f'<path d="M180 245L75 300" stroke="{R}" stroke-width="2"/>'+T(40,322,'AF na oko',R,20)+T(440,228,'oči na třetině',n=18,a='end')
# pohled z boku
s+=T(510,82,'z boku',n=20)+f'<path d="M500 440H930" stroke="{K}" stroke-width="3"/>'
s+=f'<rect x="530" y="330" width="56" height="38" fill="{K}"/><rect x="586" y="338" width="20" height="22" fill="{K}"/><path d="M558 368L540 440M558 368L576 440" stroke="{K}" stroke-width="3"/>'
s+=f'<circle cx="730" cy="349" r="30" fill="{G}" stroke="{K}" stroke-width="3"/><path d="M730 379V440" stroke="{K}" stroke-width="10"/>'
s+=f'<path d="M606 349H696" stroke="{R}" stroke-width="3" stroke-dasharray="9 7"/>'
s+=f'<path d="M905 200V440" stroke="{K}" stroke-width="8"/>'+T(905,188,'pozadí',n=20,a='middle')
s+=f'<path d="M730 470H905M730 460v20M905 460v20" stroke="{K}" stroke-width="2" fill="none"/>'+T(818,500,'aspoň 2 m',a='middle')
s+=T(650,335,'70–100 mm',R,20,'middle')+T(500,530,'foťák ve výšce očí · f/5,6–6,3 · 1/500')
page('008-schema.svg','008 Portrét psa zblízka',s)

# 011: postavy = kruh a obdélník se zaobleným vrškem
def man(x,y,h,col=G):
    r=h*.11; return f'<circle cx="{x}" cy="{y+r}" r="{r}" fill="{col}" stroke="{K}" stroke-width="3"/><path d="M{x-h*.17} {y+h}V{y+h*.38}Q{x-h*.17} {y+h*.25} {x} {y+h*.25}T{x+h*.17} {y+h*.38}V{y+h}Z" fill="{col}" stroke="{K}" stroke-width="3"/>'
s=T(30,82,'záběr',n=20)+frame(30,95,510,400)
s+=man(190,190,290)+man(370,180,300)+f'<g fill="{G}" stroke="{K}" stroke-width="3"><ellipse cx="270" cy="440" rx="75" ry="32"/><circle cx="345" cy="398" r="24"/><path d="M330 380L330 355L348 376ZM352 376L372 357L366 386ZM215 460V485M250 468V488M300 468V488M325 460V485"/></g>'
s+=af(190,222,24)+af(370,213,24)+T(40,525,'tváře na horní třetině, okraj po stranách',n=20)
s+=T(580,82,'shora',n=20)+f'<circle cx="910" cy="130" r="28" fill="none" stroke="{R}" stroke-width="4"/><path d="M884 150L820 200M820 200l6-20M820 200l21-2" stroke="{R}" stroke-width="4" fill="none"/>'+T(940,225,'slunce šikmo zezadu',R,20,'end')
s+=f'<g fill="{G}" stroke="{K}" stroke-width="3"><circle cx="700" cy="240" r="24"/><circle cx="780" cy="240" r="24"/><circle cx="740" cy="300" r="17"/></g>'
s+=f'<rect x="715" y="450" width="52" height="30" fill="{K}"/><rect x="729" y="432" width="24" height="18" fill="{K}"/><path d="M741 432L630 230M741 432L852 230" stroke="#999" stroke-width="2" stroke-dasharray="7 7" fill="none"/>'
s+=T(790,390,'4–6 m')+T(580,525,'35–50 mm · f/8 · 1/250')
page('011-schema.svg','011 Skupinová fotka venku',s)

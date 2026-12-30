# Builds the website (../index.html and ../icon-*.png) from page.html and logo.webp. Needs Pillow.
import base64,io,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..')
i=Image.open(H+'/logo.webp').convert('RGBA');i=i.crop(i.getchannel('A').getbbox());b=io.BytesIO();i.save(b,'PNG',optimize=True)
s=open(H+'/page.html').read()
def r(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b)
r('LOGODATA','data:image/png;base64,'+base64.b64encode(b.getvalue()).decode());r('LOGOW',str(i.width));r('LOGOH',str(i.height))
r('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="A fan-made Cluckin' Bell ordering app. Pretend orders only, no real food or payments.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="theme-color" content="#f8b911">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Cluckin' Bell">
<meta name="apple-mobile-web-app-status-bar-style" content="default">''')
r('</style></head>','header{padding-top:env(safe-area-inset-top)}#toast{top:calc(72px + env(safe-area-inset-top))}</style></head>')
r('}</script></body>',"if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});\n}</script></body>")
open(O+'/index.html','w').write(s)
for n,z,k in [('180',180,.74),('192',192,.74),('512',512,.74),('maskable-512',512,.58)]:
    c=Image.new('RGB',(z,z),'#f8b911');h=round(z*k);l=i.resize((round(i.width*h/i.height),h),Image.LANCZOS);c.paste(l,((z-l.width)//2,(z-h)//2),l);c.save(f'{O}/icon-{n}.png',optimize=True)

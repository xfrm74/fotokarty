from PIL import Image, ImageChops
R='/home/user/fotokarty/kresby/'
def save(im,name,pad=30):
    b=ImageChops.difference(im,Image.new('RGB',im.size,(249,247,244))).convert('L').point(lambda v:255 if v>6 else 0).getbbox()
    im=im.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(im.width,b[2]+pad),min(im.height,b[3]+pad)))
    im.save(R+name,quality=90); print(name,im.size)
ns={}; exec(open('kolie.py').read().split("F=lambda n")[0],ns); save(ns['D'],'008-scena.jpg')
ns={}; exec(open('scena.py').read().split("F=lambda n")[0],ns); save(ns['draw'](True),'011-scena.jpg')

from PIL import Image, ImageDraw, ImageFont
import sys
A='Anton-Regular.ttf'; G='Poppins-Bold.ttf'; W,H=1080,1350
logo=Image.open('logo_badge.png').convert('RGBA'); logo=logo.resize((120,int(120*logo.height/logo.width)))
def fit(im):
    im=im.convert('RGB'); r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1)); x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H)).convert('RGBA')
def shade(im,start=620):
    sh=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(sh)
    for y in range(H): d.line([(0,y),(W,y)],fill=(14,40,28,int(235*max(0,(y-start)/(H-start))**1.2)))
    return Image.alpha_composite(im,sh)
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    return out+[cur]
def chip(d,txt):
    f=ImageFont.truetype(G,34); d.rounded_rectangle((60,60,60+int(d.textlength(txt,font=f))+44,124),30,fill=(255,214,64)); d.text((82,66),txt,font=f,fill=(20,40,28))
def foot(im,d,n):
    im.alpha_composite(logo,(W-logo.width-36,36)); d.text((W-130,H-60),f'{n}/7',font=ImageFont.truetype(G,30),fill=(255,214,64))
def text_block(d,head,body,hsize=96):
    hf=ImageFont.truetype(A,hsize); bf=ImageFont.truetype(G,40); hl=wrap(d,head,hf,960); bl=wrap(d,body,bf,960)
    y=H-80-len(bl)*56-len(hl)*int(hsize*1.12)-20
    for l in hl: d.text((62,y+4),l,font=hf,fill=(0,0,0)); d.text((60,y),l,font=hf,fill=(255,255,255)); y+=int(hsize*1.12)
    y+=20
    for l in bl: d.text((60,y),l,font=bf,fill=(225,245,230)); y+=56
def photo(n,src,kick,head,body,dx=0):
    im=shade(fit(Image.open(src))); d=ImageDraw.Draw(im); chip(d,kick); text_block(d,head,body); foot(im,d,n); im.convert('RGB').save(f's{n}.jpg',quality=92)
def card(n,kick,head,rows,note):
    im=Image.new('RGBA',(W,H),(18,58,40,255)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=(18+int(10*y/H),58+int(20*y/H),40+int(8*y/H),255))
    chip(d,kick); hf=ImageFont.truetype(A,100); y=190
    for l in wrap(d,head,hf,960): d.text((60,y),l,font=hf,fill=(255,255,255)); y+=112
    y+=30; bigf=ImageFont.truetype(A,120); lf=ImageFont.truetype(G,40)
    for big,lab in rows:
        d.rounded_rectangle((60,y,1020,y+190),28,fill=(255,255,255,28),outline=(93,255,176),width=3)
        d.text((100,y+22),big,font=bigf,fill=(255,214,64)); 
        ly=y+40
        for l in wrap(d,lab,lf,520): d.text((470,ly),l,font=lf,fill=(235,250,240)); ly+=52
        y+=215
    nf=ImageFont.truetype(G,34)
    for l in wrap(d,note,nf,960): d.text((60,y+10),l,font=nf,fill=(190,230,205)); y+=46
    foot(im,d,n); im.convert('RGB').save(f's{n}.jpg',quality=92)
photo(1,'ram.png','BREEDING TIPS','IS YOUR RAM ACTUALLY WORKING?','5 joining checks that can save next lambing. Swipe →')
card(2,'HOW MANY EWES?','ONE RAM CAN COVER…',[('1:40','mature ram, common farm ratio (up to ~70 for active breeds)'),('1:25','ram lamb in his first season'),('2%','rams at joining, NSW DPI guide for a 5-week joining')],'Synchronised ewes need more rams per mob.')
photo(3,'teeth.png','BEFORE JOINING','CHECK THE 5 Ts','Teeth, toes, testicles, tossle (pizzle) and torso (condition). Do it 6–8 weeks out so you have time to replace a dud.')
photo(4,'ram.png','HARNESS & CRAYON','CHANGE COLOUR EVERY 14–17 DAYS','Ewes cycle about every 17 days. Start light (yellow) and go darker, so you can see who came back.')
card(5,'READ THE MARKS','WHAT THE COLOURS TELL YOU',[('FEW','ewes marked: low libido, too few rams, or ewes not cycling'),('2nd','colour on the same ewe: she didn\'t hold. Check the ram\'s fertility')],'Catching it now beats finding out at scanning.')
photo(6,'bull.png','CATTLE','1 BULL : 40 COWS','A sound, tested mature bull in a well-run herd (2.5%). Young bulls: about 1 to 25. Get a BBSE (bull fertility check) before every joining.')

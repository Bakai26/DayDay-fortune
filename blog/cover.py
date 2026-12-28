#!/usr/bin/env python3
"""Cover picture for a website article (1080x1350).
python3 blog/cover.py --slug small-flat --series 家居風水 --title "細單位|點睇風水？" --sub 五樣唔使裝修 --art home
Title: 1-2 lines split by |, at most 7 characters a line. Art: home move shop bazi date name gua plan calc luopan"""
import argparse,os,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))
def font(fam,style,size):
    f,i=subprocess.run(['fc-match','-f','%{file}|%{index}',f'{fam}:style={style}'],capture_output=True,text=True).stdout.split('|')
    return ImageFont.truetype(f,size,index=int(i)&0xffff)
p=argparse.ArgumentParser()
for k in('slug','series','title','sub','art'):p.add_argument('--'+k,required=True)
a=p.parse_args();W,T=1080,1350
g=Image.new('RGB',(2,2));g.putdata([(6,48,47),(15,84,88),(12,74,76),(31,106,128)]);im=g.resize((W,T),Image.BICUBIC)
glow=Image.new('RGB',(W//4,T//4));d=ImageDraw.Draw(glow);d.ellipse((130,30,300,200),fill=(60,120,140));d.ellipse((-60,250,110,400),fill=(20,90,70))
from PIL import ImageChops
im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(45)).resize((W,T),Image.BICUBIC))
d=ImageDraw.Draw(im);S='Noto Serif CJK HK';G=(243,210,148)
mid=lambda y,t,f,c:d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
mid(88,'楊師傅風水　'+a.series,font('Noto Sans CJK HK','Medium',36),G)
L=a.title.split('|');z=128
while max(d.textlength(t,font=font(S,'Black',z)) for t in L)>960:z-=4
y=165 if len(L)>1 else 240
for t in L:
    f=font(S,'Black',z);mid(y+5,t,f,(10,74,69));mid(y,t,f,(255,255,255));y+=int(z*1.2)
art=Image.open(f'{H}/art/{a.art}.webp').convert('RGBA').resize((700,700));im.paste(art,(190,480),art)
mid(1150,a.sub,font(S,'Bold',54),G);mid(1240,'masteryeungfengshui.pages.dev',font('Noto Sans CJK HK','Medium',32),(255,255,255))
os.makedirs(H+'/img',exist_ok=True);im.save(f'{H}/img/{a.slug}.jpg',quality=88);print(f'blog/img/{a.slug}.jpg')

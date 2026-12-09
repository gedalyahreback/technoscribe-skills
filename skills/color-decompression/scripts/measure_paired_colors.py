#!/usr/bin/env python3
"""Exploratory RGB errors for pre-existing aligned original/decoded image pairs. Requires Pillow + NumPy."""
import argparse,csv,sys,io
from PIL import Image,ImageCms
import numpy as np
p=argparse.ArgumentParser(description=__doc__);p.add_argument('original');p.add_argument('decoded');p.add_argument('--codec',required=True);p.add_argument('--setting',default='unknown');p.add_argument('--flat-threshold',type=float,default=2);a=p.parse_args()
def load(path):
 im=Image.open(path)
 if 'A' in im.getbands() or 'transparency' in im.info: raise ValueError('Handle alpha separately before analysis')
 icc=im.info.get('icc_profile'); im=im.convert('RGB')
 if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'),outputMode='RGB')
 else: print('Assuming sRGB: '+path,file=sys.stderr)
 return np.array(im,dtype=np.float32)
x,y=load(a.original),load(a.decoded)
if x.shape!=y.shape: raise ValueError('Pairs must be aligned and same size')
r,g,b=(x/255).transpose(2,0,1);mx=np.maximum.reduce([r,g,b]);mn=np.minimum.reduce([r,g,b]);d=mx-mn;l=(mx+mn)/2;safe=np.where(d>0,d,1);h=np.where(mx==r,(g-b)/safe,np.where(mx==g,(b-r)/safe+2,(r-g)/safe+4))*60%360
sat=np.divide(d,1-np.abs(2*l-1),out=np.zeros_like(d),where=(d>0)&(np.abs(2*l-1)<1));idx=((h+15)%360//30).astype(int);idx[sat<.10]=12
# Flatness check across a 5x5 neighborhood (source, not decoded).
flat=np.ones(x.shape[:2],bool);flat[:2]=flat[-2:]=False;flat[:,:2]=flat[:,-2:]=False
for dy in range(-2,3):
 for dx in range(-2,3):flat &= np.max(np.abs(x-np.roll(x,(dy,dx),(0,1))),axis=2)<=a.flat_threshold
names=['red','orange','yellow','yellow-green','green','spring-green','cyan','azure','blue','violet','magenta','rose','achromatic'];e=y-x
w=csv.writer(sys.stdout);w.writerow(['original','decoded','codec','setting','family','lightness','saturation','region','pixels','mean_dR','mean_dG','mean_dB','mae_R','mae_G','mae_B','p95_abs_R','p95_abs_G','p95_abs_B'])
for k,name in enumerate(names):
 for lo,hi,label in [(0,.25,'dark'),(.25,.75,'mid'),(.75,1.01,'light')]:
  for sl,sh,slabel in [(0,.1,'near-neutral'),(.1,.4,'muted'),(.4,1.01,'saturated')]:
   for mask,region in [(flat,'flat-interior'),(~flat,'nonflat-or-boundary')]:
    v=e[(idx==k)&(l>=lo)&(l<hi)&(sat>=sl)&(sat<sh)&mask]
    if len(v):w.writerow([a.original,a.decoded,a.codec,a.setting,name,label,slabel,region,len(v),*np.mean(v,axis=0),*np.mean(abs(v),axis=0),*np.percentile(abs(v),95,axis=0)])

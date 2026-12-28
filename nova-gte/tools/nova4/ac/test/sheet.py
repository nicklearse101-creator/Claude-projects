import sys
from PIL import Image
o,w,cols,*fs=sys.argv[1:]; w=int(w);cols=int(cols); ims=[Image.open('shots/%s.jpg'%f).convert('RGB') for f in fs]; ims=[i.resize((w,int(i.height*w/i.width)),Image.LANCZOS) for i in ims]; h=ims[0].height; W=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)))
for k,i in enumerate(ims): W.paste(i,(k%cols*w,k//cols*h))
W.save('shots/'+o+'.png'); print(W.size)

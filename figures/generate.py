"""Draw the two rank defects of the order-four witness on the interior rank grid."""
from itertools import product
from math import sin, cos, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def rank(board, point):
    i,j,k = point
    return sum(int(s) <= k for row in board[:i] for s in row[:j])

def frame(angle):
    image = Image.new('RGB',(720,360),'#f7f6ee')
    d=ImageDraw.Draw(image)
    navy='#14333d'
    text=lambda pos,label,size,color: d.text(pos,label,font=ImageFont.load_default(size=size),fill=color)
    text((25,28),'Two failures of rank dominance',27,navy)
    text((25,90),'Order 4  /  27 interior ranks',17,navy)
    text((25,137),'X falls below Y at (2, 2, 1)',17,'#a44723')
    text((25,168),'X falls below Z at (2, 2, 3)',17,'#096c71')
    text((25,236),'No coordinate fails both tests.',18,navy)
    text((25,270),'Taking the join first retains X.',18,navy)
    x=['1234','2413','3142','4321']
    y=['1234','4123','3412','2341']
    z=['1234','2341','3412','4123']
    def xyz(p):
        i,j,k=(c-2 for c in p)
        return (527+64*(i*cos(angle)-j*sin(angle)),192+24*(i*sin(angle)+j*cos(angle))-60*k)
    pts=list(product(range(1,4),repeat=3))
    for p in pts:
        for axis in range(3):
            v=list(p)
            v[axis]+=1
            if v[axis]<=3:d.line([xyz(p),xyz(v)],fill='#c8d2c9',width=1)
    for p in sorted(pts,key=lambda p:(rank(x,p)<rank(y,p) or rank(x,p)<rank(z,p))):
        u,v=xyz(p)
        color='#a44723' if rank(x,p)<rank(y,p) else '#096c71' if rank(x,p)<rank(z,p) else '#9dacaa'
        r=8 if color!='#9dacaa' else 3
        d.ellipse((u-r,v-r,u+r,v+r),fill=color)
    return image

if __name__=='__main__':
    frames=[frame(2*pi*i/48+.3) for i in range(48)]
    frames[0].save(Path(__file__).with_name('guide.gif'),save_all=True,append_images=frames[1:],duration=90,loop=0,disposal=2)

import os
import time
x=0
y=0
c='N'
incX=1
incY=1
w=25
h=10
air='.'
fps=0.2
def draw(x,y,c,w,h,air):
    pointerX=0
    pointerY=0
    while True:
        if pointerX!=w:
            if pointerX==x:
                if pointerY==y:
                    print(c,end='')
            if pointerX!=x:
                if pointerY!=y:
                    print(air,end='')
            pointerX+=1
        if pointerX==w:
            print()
            pointerX=0
            pointerY+=1
        if pointerY==h:
            break

    print(x)
    print(y)
def colls(x,y,c,w,h,air,incX,incY):
    while True:
        if x<0:
            incX=1
            break

        if x>w:
            incX=0
            break

        if y<0:
            incY=1
            break

        if y>h:
            incY=0
            break

        break

    while True:
        if incX==0:
            x+=1
            break

        if incX==1:
            x-=1
            break

        if incY==0:
            y+=1
            break

        if incY==1:
            y-=1
            break

while True:
    os.system('cls')

    colls(x,y,c,w,h,air,incX,incY)
    draw(x,y,c,w,h,air)
    time.sleep(fps)

import os
x=0
y=0
w=10
h=10
char='@'
air='.'
def uuii():
    ui=input()

    if ui=='w':
        return [x,y-1]
    if ui=='s':
        return [x,y+1]
    if ui=='a':
        return [x-1,y]
    if ui=='d':
        return [x+1,y]
def draw():
    pointerX=0
    pointerY=0
    while True:
        if pointerY>=h:
            break

        if pointerX>=w:
            print('')
            pointerX=0
            pointerY+=1
        if pointerX<w:
            if pointerX==x:
                if pointerY==y:
                    print(char,end='')
            if pointerX!=x:
                if pointerY!=y:
                    print(air,end='')
            pointerX+=1
while True:
    os.system('cls')

    draw()
    bruh=uuii()
    x=bruh[0]
    y=bruh[1]

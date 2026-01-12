#mind the sphaghetti

import time

bN = input('FILE ? ')
buffer = open(bN + '.txt', 'r')
toTurn = list(buffer.read())
buffer.close()

fileName = input('FILE NAME ? ')
file = open(str(fileName) + '.py', 'w')
file.write('')
file = open(str(fileName) + '.py', 'a')

word = ''
baseMode = -1
mode = baseMode
genMode = baseMode

# {<>}     -2 = comment
# {init}    0 = var making / var val changing
# {initf}   1 = func making
# {termout} 2 = print function                genMode = 1
# {if}      3 = if statements                 genMode = 0
# {else}    4 = bro doesnt know what else is
# {while}   5 = while
# {mri}     6 = random.randint
# {mra}     7 = random.choice
# {gk}      8 = keyboard.is_pressed
# {delay}   9 = time.sleep
# {include} 10 = import
# {ret}  11 =return

# >      = tab
# out    = break
# exit   = quit
# termin = input()
# termde = input()
# dllm   = time.sleep(0)
# cls = cls bruh
# omnipresence = print('NIKI IS YOUR KING')

for w in toTurn:
    # file.write(word + '\n')
    if w != ' ' and w != '|' and w != '\n':
        word += w
    else:
        if word == 'mri' or word == 'mra':
            file.write('import random\n')
        
        if word == 'cls':
            file.write('import time\n')

        if word == 'gk':
            file.write('import keyboard\n')

word = ''

for i in toTurn:
    if i != ' ' and i != '|' and i != '\n':
        word += i
    else:
        if word == '>>':
            file.write('    ')

        if word == 'out':
            file.write('break\n')

        if word == 'exit':
            file.write('quit()\n')

        if word == 'termin':
            file.write('input()\n')

        if word == 'termde':
            file.write('input()\n')

        if word == 'dllm':
            file.write('time.sleep(0)\n')

        if word == 'cls':
            file.write("os.system('cls')\n")

        if word == 'omnipresence':
            file.write("print('NIKI IS YOUR KING')\n")

        if word == '<>':
            mode = -2

        if word == 'init':
            mode = 0

        if word == 'initf':
            mode = 1

        if word == 'termout':
            mode = 2
            genMode = 1

        if word == 'if':
            mode = 3
            genMode = 0

        if word == 'else':
            mode = 4

        if word == 'while':
            mode = 5

        if word == 'mri':
            mode = 6

        if word == 'mra':
            mode = 7

        if word == 'gk':
            mode = 8

        if word == 'delay':
            mode = 9

        if word == 'include':
            mode = 10

        if word == 'ret':
            mode = 11

        if mode == -2:
            if word != '<>':
                file.write('#'+word)

        if mode == 0:
            if word != 'init' and word != 'termin' and word != 'termde':
                file.write(word)

        if mode == 1:
            if word == 'initf':
                file.write('def ')
            else:
                file.write(word + ':')
                # mode = baseMode

        if mode == 2:
            if word == 'termout':
                file.write('print(')
            else:
                file.write(word)
                # mode = baseMode

        if mode == 3:
            if word == 'if':
                file.write('if ')
            else:
                file.write(word)
                # mode = baseMode

        if mode == 4:
            if word == 'else':
                file.write('else:')

        if mode == 5:
            if word == 'while':
                file.write('while True:')
                # mode = baseMode

        if mode == 6:
            if word == 'mri':
                file.write('random.randint(')
            else:
                file.write(word + ')')
                # mode = baseMode

        if mode == 7:
            if word == 'mra':
                file.write('random.choice(')
            else:
                file.write(word + ')')
                # mode = baseMode

        if mode == 8:
            if word == 'gk':
                file.write('keyboard.is_pressed(')
            else:
                file.write(word + ')')
                # mode = baseMode

        if mode == 9:
            if word == 'delay':
                file.write('time.sleep(')
            else:
                file.write(word + ')')
                # mode = baseMode

        if mode == 10:
            if word == 'include':
                file.write('import ')
            else:
                file.write(word)
                # mode = baseMode

        if mode == 11:
            if word == 'ret':
                file.write('return ')
            else:
                file.write(word)
                # mode = baseMode

        word = ''
    if i == '|':
        if genMode == 0:
            file.write(':\n')
        elif genMode == 1:
            file.write(')\n')
        else:
            file.write('\n')
        word = ''
        mode = baseMode
        genMode = baseMode

file.close()
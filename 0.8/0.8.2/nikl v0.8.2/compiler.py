import time

debugMode = False

if debugMode == False:
    fileName = input('nikl v0.8.1 ')
    toTurn = list(open(fileName + '.txt', 'r').read())
else:
    fileName = 'e'
    toTurn = list(open(fileName + '.txt', 'r').read())
    time.sleep(2)

file = open(str(fileName) + '.py', 'w')
file.write('')
file = open(str(fileName) + '.py', 'a')

baseMode = -1
mode = baseMode
lingerMode = baseMode

moveOn = True
isCommand = False

mass = []
inPackages = [0, 0, 0, 0]
args = ['', '', '', '', '', '', '', '', '']

commands = [[None, '|', '\n'],
            [None, '>>', '    '],
            [None, 'out', 'break'],
            [None, 'exit', 'quit()'],
            [None, 'termin', 'input()'],
            [None, 'termde', 'input()'],
            [None, 'dllm', 'time.sleep(0)'],
            [None, 'cls', 'os.system("cls")'],
            [None, 'omnipresence', 'print("NIKI IS YOUR KING")'],
            [None, '<>', '#'],
            [None, 'init', ''],
            [None, 'termout', 'print('],
            [None, 'if', 'if '],
            [None, 'else', 'else:'],
            [None, 'while', 'while True:'],
            [2, 'mri'],
            [3, 'mra'],
            [4, 'gk'],
            [5, 'delay'],
            [6, 'include'],
            [7, 'ret'],
            [8, 'tostring'],
            [9, 'tointeger'],
            [10, 'toarray'],
            [11, 'uppercase'],
            [12, 'lowercase'],
            [13, 'agl'],
            [14, 'aaae'],
            [15, 'ac'],
            [16, 'agi'],
            [17, 'fopen'],
            [18, 'fclose'],
            [19, 'fclear'],
            [20, 'fwrite']]

def printf(t):
    file.write(t)

for i in toTurn:
    if i == '\n':
        toTurn.remove(i)

word = ''

for i in toTurn:
    if i != ' ' and i != '|':
        word += i

    if i == ' ':
        mass.append(word)
        word = ''

    if i == '|':
        mass.append(word)
        mass.append('|')
        word = ''

for i in mass:
    if i == 'mri' or i == 'mra':
        inPackages[0] = 1
    
    if i == 'gk':
        inPackages[1] = 1

    if i == 'delay':
        inPackages[2] = 1

    if i == 'cls':
        inPackages[3] = 1

if inPackages[0] == 1:
    printf('import random\n')

if inPackages[1] == 1:
    printf('import keyboard\n')

if inPackages[2] == 1:
    printf('import delay\n')

if inPackages[3] == 1:
    printf('import os\n')

for i in mass:
    for j in commands:
        if j[0] == None:
            if i == j[1]:
                printf(j[2])
        else:
            if i == j[1] and moveOn == True:
                isCommand = True
                moveOn = False
                mode = j[0]
                lingerMode = j[0]
    if isCommand == False:
        for j in commands:
            if j[0] == None and j[1] != i:
                print(j[1])
                print(i)
                print(j[1] != i)
                printf(i)
                break
    else:
        if mode == 2 and i != 'mri':
            printf('random.randint(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 3 and i != 'mra':
            printf('random.choice(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 4 and i != 'gk':
            printf('keyboard.is_pressed(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 5 and i != 'delay':
            printf('time.sleep(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 6 and i != 'include':
            printf('import ' + i)
            moveOn = True
            mode = baseMode

        if mode == 7 and i != 'ret':
            printf('return ' + i)
            moveOn = True
            mode = baseMode

        if mode == 8 and i != 'tostring':
            printf('str(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 9 and i != 'tointeger':
            printf('int(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 10 and i != 'toarray':
            printf('list(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 11 and i != 'uppercase':
            printf(i + ' = ' + i + '.upper()')
            moveOn = True
            mode = baseMode

        if mode == 12 and i != 'lowercase':
            printf(i + ' = ' + i + '.lower()')
            moveOn = True
            mode = baseMode

        if mode == 13 and i != 'agl':
            printf('len(' + i + ')')
            moveOn = True
            mode = baseMode

        if mode == 14 and i != 'aaae':
            if args[0] == '':
                args[0] = i

            else:
                args[1] = i
            
            if args[0] != '' and args[1] != '':
                printf(args[0] + '.append(' + args[1] + ')')
                moveOn = True
                mode = baseMode

        if mode == 15 and i != 'ac':
            printf(i + '.clear()')
            moveOn = True
            mode = baseMode

        if mode == 16 and i != 'agi':
            if args[0] == '':
                args[0] = i

            else:
                args[1] = i
            
            if args[0] != '' and args[1] != '':
                printf(args[0] + '.index(' + args[1] + ')')
                moveOn = True
                mode = baseMode

        if mode == 17 and i != 'fopen':
            printf('open(' + i + ', "rt")')
            moveOn = True
            mode = baseMode

        if mode == 18 and i != 'fclose':
            printf(i + '.close()')
            moveOn = True
            mode = baseMode

        if mode == 19 and i != 'fclear':
            printf('open(' + i + ',  "wt")\n')
            printf(i + '.write("")')
            moveOn = True
            mode = baseMode

        if mode == 20 and i != 'fwrite':
            if args[0] == '':
                args[0] = i

            else:
                args[1] = i
            
            if args[0] != '' and args[1] != '':
                printf(args[0] + '.write(' + args[1] + ')')
                moveOn = True
                mode = baseMode

        if lingerMode == 0 and i != 'termout':
            printf(')')
            lingerMode = baseMode

        if lingerMode == 1 and i != 'if':
            printf(':')     
            lingerMode = baseMode   
print(mass)

file.close()
input()
quit()
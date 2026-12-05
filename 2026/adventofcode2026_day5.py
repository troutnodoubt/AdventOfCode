fname='input_day5.txt'
# fname='example_day5.txt'

import re
from itertools import product

with open(fname) as fp: data = fp.read().splitlines()

def buttonPress(currentNumber, button):
    if re.search(r"\[\d*\]",button):
        tmp=int(str(currentNumber)+button[1:-1])
    elif re.search(r"\[\*\d*\]",button):
        tmp=currentNumber*int(button[2:-1])
    elif re.search(r"\[/\d*\]",button):
        tmp=currentNumber//int(button[2:-1])
    elif re.search(r"\[\d->\d\]",button):
        tmp=str(currentNumber)
        a=button.split("->")[0][1:]
        b=button.split("->")[1][:-1]
        tmp=(int(re.sub(a,b,tmp)))
    elif re.search(r"\[oct\]",button):
        tmp=(int(oct(currentNumber)[2:]))
    elif re.search(r"\[bksp\]",button):
        if len(str(currentNumber))>1:
            tmp=(int(str(currentNumber)[:-1]))
        else:
            tmp=0
    if tmp<=9999:
        return tmp
    else:
        return currentNumber

buttons=data[0].split(' ')
numbers=dict()
numbers[0]=['']

for i in range(1,4):
    perms=list(product(buttons,repeat=i))
    for perm in perms:
        n=0
        for button in perm:
            n=buttonPress(n,button)
        if n in numbers.keys():
            numbers[n].append(perm)
        else:
            numbers[n]=[perm]

print('Part 1',sum(list(numbers.keys())))

numbers=[0]       
while True:
    start=len(numbers)
    for number in numbers:
        for button in buttons:
            cand=buttonPress(number,button)
            if cand not in numbers:
                numbers.append(cand)
    end=len(numbers)
    if start==end:
        break

print('Part 2',sum(numbers))

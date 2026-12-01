fname='input_day1.txt'
# fname='example_day1.txt'

with open(fname) as fp: data = fp.read().splitlines()

ids=dict()

for n in data:
    if n in ids.keys():
        ids[n]+=1
    else:
        ids[n]=1

max3=[0,0,0]
idx3=[0,0,0]

for n in ids.keys():
    if ids[n] > max3[0]:
        max3[2]=max3[1]
        max3[1]=max3[0]
        max3[0]=ids[n]        
        idx3[2]=idx3[1]
        idx3[1]=idx3[0]
        idx3[0]=n
    elif ids[n] > max3[1]:
        max3[2]=max3[1]
        max3[1]=ids[n]        
        idx3[2]=idx3[1]
        idx3[1]=n
    elif ids[n] > max3[2]:
        max3[2]=ids[n]
        idx3[2]=n

print('Part 1',int(idx3[0])*int(idx3[1])*int(idx3[2]))

min3=[999999999,9999999999,99999999999]
idx3=[0,0,0]

for n in ids.keys():
    if ids[n] < min3[0]:
        min3[2]=min3[1]
        min3[1]=min3[0]
        min3[0]=ids[n]        
        idx3[2]=idx3[1]
        idx3[1]=idx3[0]
        idx3[0]=n
    elif ids[n] < min3[1]:
        min3[2]=min3[1]
        min3[1]=ids[n]        
        idx3[2]=idx3[1]
        idx3[1]=n
    elif ids[n] < min3[2]:
        min3[2]=ids[n]
        idx3[2]=n

print('Part 2',int(idx3[0])*int(idx3[1])*int(idx3[2]))

fname='input_day2.txt'
# fname='example_day2.txt'

with open(fname) as fp: data = fp.read().splitlines()

def calcDistance(instructions):
    current='r'
    total=0
    waypoints=list('roygbv')

    for instruction in instructions:
        distance=(waypoints.index(instruction)-waypoints.index(current))%len(waypoints)
        if distance==0: distance=len(waypoints)
        current=instruction
        total+=distance
    return total

print('Part 1',calcDistance(data[0]))

counts={'r':0,'o':0,'y':0,'g':0,'b':0,'v':0}

for instruction in data[0]:
    counts[instruction]+=1

newdata=list('r'*counts['r']+'v'*counts['v']+'b'*counts['b']+'g'*counts['g']+'y'*counts['y']+'o'*counts['o'])
print('Part 2',calcDistance(newdata))

fname='input_day3.txt'
# fname='example_day3.txt'

with open(fname) as fp: data = fp.read().splitlines()

squares=list()
maxsize=len(data)
trees=list()

for i,row in enumerate(data):
    for j,c in enumerate(row):
        maxsquare=min(maxsize-j,maxsize-i)
        if c=='#':
            trees.append((i,j))
            for n in range(1,maxsquare):
                if data[i][j+n]=='#' and data[i+n][j]=='#' and data[i+n][j+n]=='#':
                    squares.append(((i,j),(i,j+n),(i+n,j),(i+n,j+n)))

print('Part 1',len(set(squares)))    

squares=list()
for i,tree in enumerate(trees):
    for cand in trees[i+1:]:
        vector=[cand[0]-tree[0],cand[1]-tree[1]]
        c1=(tree[0]+vector[0],tree[1]+vector[1])
        vector=[vector[1],-1*vector[0]]
        c2=(c1[0]+vector[0],c1[1]+vector[1])
        vector=[vector[1],-1*vector[0]]
        c3=(c2[0]+vector[0],c2[1]+vector[1])

        issquare=c1 in trees and c2 in trees and c3 in trees

        if issquare:
            temp=[tree,c1,c2,c3]
            temp.sort()
            temp=tuple(temp)
            squares.append(temp)
        
print('Part 2',len(set(squares)))

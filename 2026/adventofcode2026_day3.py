fname='input_day3.txt'
# fname='example_day3.txt'

with open(fname) as fp: data = fp.read().splitlines()

squares=list()
maxsize=len(data)

for i,row in enumerate(data):
    for j,c in enumerate(row):
        maxsquare=min(maxsize-j,maxsize-i)
        if c=='#':
            for n in range(1,maxsquare):
                if data[i][j+n]=='#' and data[i+n][j]=='#' and data[i+n][j+n]=='#':
                    squares.append(((i,j),(i,j+n),(i+n,j),(i+n,j+n)))

# print(squares)
print('Part 1',len(set(squares)))       

# part 2, need to find max vector that can fit, and then vectors orthogonal to that

squares=list()
maxsize=len(data)

for i,row in enumerate(data):
    for j,c in enumerate(row):
        maxcomponent=min(maxsize-j,maxsize-i)
        mincomponent=min(i,j)
        if c=='#':
            for n in range(1,maxsquare):
                if data[i][j+n]=='#' and data[i+n][j]=='#' and data[i+n][j+n]=='#':
                    squares.append(((i,j),(i,j+n),(i+n,j),(i+n,j+n)))
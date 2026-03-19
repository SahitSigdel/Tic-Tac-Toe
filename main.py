
def sum(a, b, c):
    return a+b+c   

def printBoard(xState, zState):
    Zero = 'X' if xState[0]  else ('O' if zState[0]  else 0)
    One = 'X' if xState[1]  else ('O' if zState[1]  else 1)
    Two = 'X' if xState[2]  else ('O' if zState[2]  else 2)
    Three = 'X' if xState[3]  else ('O' if zState[3]  else 3)
    four = 'X' if xState[4]  else ('O' if zState[4]  else 4)
    five = 'X' if xState[5]  else ('O' if zState[5]  else 5)
    six = 'X' if xState[6]  else ('O' if zState[6]  else 6)
    seven = 'X' if xState[7]  else ('O' if zState[7]  else 7)
    eight = 'X' if xState[8]  else ('O' if zState[8]  else 8)
    print(f"{Zero} | {One} | {Two} ")
    print(f"--|---|---")
    print(f"{Three} | {four} | {five} ")
    print(f"--|---|---")
    print(f"{six} | {seven} | {eight} ")
def checkWin(xState, zState):
    Xwins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for win in Xwins:
        if(sum(xState[win[0]], xState[win[1]], xState[win[2]])==3):
            print("X wins")
            return 1
        if(sum(zState[win[0]], zState[win[1]], zState[win[2]])==3):
            print("O wins")
            return 0
    return -1
    if(sum(i)==3):
        return 1
if __name__ == "__main__":
    xState=[0,0,0,0,0,0,0,0,0]
    zState=[0,0,0,0,0,0,0,0,0]
    turn = 1# 1 for X and ) for 0
    print
    while (True):
        printBoard(xState,zState)
        if(turn == 1):
            print("X's Turn")
            value = int(input("Enter the value: "))
            xState[value] = 1
        else:
            print("O's Turn")
            value = int(input("Enter the value: "))
            zState[value] = 1
        cwin=checkWin(xState,zState)
        if(cwin!= -1):
            break
        turn = 1 - turn
import numpy as np
import random

def print_board(b):
  for row in b:
    print(''.join('💣' if cell==-1 else str(cell) for cell in row))

height=int(input("height of board:"))
width=int(input("width of board:"))
num_mines=int(input("Number of mines:"))
if num_mines<(width*height):
  board= np.zeros((height,width),dtype=int)
  mine_pos=set()
  while len(mine_pos)<num_mines:
    r=random.randint(0,height-1)
    c=random.randint(0,width-1)
    if (r,c) not in mine_pos:
      mine_pos.add((r,c))
      board[r][c]= -1  #indicates a mine
  for r,c in mine_pos:
    for dr in [-1,0,1]:
      for dc in [-1,0,1]:
        nr,nc=r+dr,c+dc
        if(0<=nr<height and 0<=nc<width and board[nr][nc]!=-1):
          board[nr][nc]+=1
  print_board(board)
else:
  print("Mines cant be more than grid")

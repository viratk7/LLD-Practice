"""
Functional Requirements
- a shared board that displays current state 3x3 grid with X and O
- players take turns
- game end after a valid arrangemnt of Xs or Os and announces the winner
- Avoiding placing XO in already occupied block

Non Functional Requirements
- Performance
- Correctness

Entities
- Board: 3x3 grid, empty cell is . o/w X or O
- Player: a project object that can interact with the board iff its their turn
"""

class Board:
    def __init__(self):
        self.board=[['.']*3 for _ in range(3)]
        self.turn=0
        self.game_complete=False
        self.winner=None

    def set_winner(self,temp):
        if set(temp)!={'.'} and len(set(temp))==1:
            self.game_complete=True
            self.winner=self.turn
        
    def validate(self):
        # check rows
        for i in range(3):
            temp=self.board[i]
            self.set_winner(temp)
                
        # check columns
        for i in range(3):
            temp=[self.board[0][i],self.board[1][i],self.board[2][i]]
            self.set_winner(temp)
            
        # check diagonals
        temp=[self.board[0][0],self.board[1][1],self.board[2][2]]
        self.set_winner(temp)
            
        temp=[self.board[0][2],self.board[1][1],self.board[2][0]]
        self.set_winner(temp)
            
        num_empty=0
        for i in range(3):
            for j in range(3):
                if self.board[i][j]=='.':
                    num_empty+=1
        if num_empty==0:
            self.game_complete=True  

    def move(self,player_turn,x,y):
        if not self.game_complete and player_turn==self.turn and self.board[x][y]=='.':
            if self.turn==0:
                self.board[x][y]='X' 
            else:
                self.board[x][y]='O'
            self.validate()
            self.turn=(self.turn+1)%2

    def state(self):
        if self.game_complete:
            if self.winner==None:
                return "DRAW"
            else:
                return f"Player {self.winner +1} Won!"
        else:
            return f"Player {self.turn +1}'s turn!"

class Player:
    def __init__(self,turn):
        self.turn= turn   # allocated 0 or 1 randomly to both players

    def move(self,board,x,y):
        if 0<=x<3 and 0<=y<3 and isinstance(x,int) and isinstance(y,int):
            board.move(self.turn,x,y)

    def state(self,board):
        return board.state()

board=Board()
player1=Player(0)
player2=Player(1)

player1.move(board,0,0)
player2.move(board,1,0)
player1.move(board,0,1)
player2.move(board,2,2)
player1.move(board,0,2)
print(board.board)
print(player1.state(board),player2.state(board))
    

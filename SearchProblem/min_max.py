from enum import Enum

class Player(Enum):
    X = "X"
    O = "O"

    def opponent(self) -> Player:
        return Player.O if self is Player.X else Player.X

WIN_LINES = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8), 
    (0,4,8), (2,4,6)
]
# 0 | 1 | 2
# --+---+--
# 3 | 4 | 5
# --+---+--
# 6 | 7 | 8

class TicTacToe:
    def __init__(self,state: list[list[Player | None]] | None = None):
        if state is None:
            self.state = [[None]*3 for _ in range(3)]
        else:
            self.state = state
        self.num_explored = 0

    @staticmethod
    def cell_at(state: list[list[Player | None]], index: int) -> Player | None:
        row, col = divmod(index, 3)
        return state[row][col]

    def terminal(self, state: list[list[Player | None]] | None = None) -> bool:
        board = self.state if state is None else state

        for line in WIN_LINES:
            a, b, c = (self.cell_at(board, i) for i in line)
            if a is not None and a == b == c:
                return True

        # return all(cell is not None for row in board for cell in row)
        for row in board:
            for cell in row:
                if cell is None:
                    return False   # found an empty cell — not a full board
        return True  # no empty cells found — a full board

    def actions(self,state = None):
        board = self.state if state is None else state
        
        if self.terminal(board):
            return []

        moves = []
        for i,row in enumerate(board):
            for j,cell in enumerate(row):
                if cell is None:
                    moves.append((i,j))
        return moves

    def result(self,state = None,action = None,player = None):
            board = self.state if state is None else state
            # Deep copy” here means: don’t share inner lists with the original.
            new_board = [row[:] for row in board]
            (row,col) = action
            new_board[row][col] = player
            return TicTacToe(new_board)
    
    def utility(self,state = None):
        board = self.state if state is None else state
        if self.terminal(board):
            for line in WIN_LINES:
                a, b, c = (self.cell_at(board, i) for i in line)
                if a is not None and a == b == c:
                    return 1 if a == Player.X else -1
            return 0
        else: raise ValueError("Game is not over yet")

    def player(self,state = None):
        board = self.state if state is None else state
        return Player.X if sum(row.count(None) for row in board) % 2 == 1 else Player.O

    def max_value(self,state = None):
        board = self.state if state is None else state

        if self.terminal(board):
            return self.utility(board)
        
        v = float('-inf')

        for action in self.actions(board):
            child = self.result(board, action, self.player(board)).state
            v = max(v, self.min_value(child))
        
        return v

    def min_value(self,state = None):
        board = self.state if state is None else state

        if self.terminal(board):
            return self.utility(board)
        
        v = float('inf')
        
        for action in self.actions(board):
            child = self.result(board, action, self.player(board)).state
            v = min(v, self.max_value(child))
        return v

    def move_priority(self, action: tuple[int, int]) -> int:
        """Lower is better when minimax values are tied."""
        if action == (1, 1):
            return 0  # center
        if action in {(0, 0), (0, 2), (2, 0), (2, 2)}:
            return 1  # corners
        return 2  # edges

    def minmax(self, state=None):
        """Return the optimal move for whoever is to play."""
        return self.best_move(state)

    def best_move(self,state = None):
        board = self.state if state is None else state
        
        current = self.player(board)
        best_action = None
        if current == Player.X:  # MAX's turn
            best_value = float('-inf')
            for action in self.actions(board):
                child = self.result(board, action, current).state
                v = self.min_value(child)
                if v > best_value or (
                    v == best_value
                    and (
                        best_action is None
                        or self.move_priority(action) < self.move_priority(best_action)
                    )
                ):
                    best_value = v
                    best_action = action
        else:  # MIN's turn
            best_value = float('inf')
            for action in self.actions(board):
                child = self.result(board, action, current).state
                v = self.max_value(child)
                if v < best_value or (
                    v == best_value
                    and (
                        best_action is None
                        or self.move_priority(action) > self.move_priority(best_action)
                    )
                ):
                    best_value = v
                    best_action = action
        return best_action

    def display(self, state=None) -> None:
        board = self.state if state is None else state

        def symbol(cell: Player | None) -> str:
            return cell.value if cell else "."

        for i, row in enumerate(board):
            print(" | ".join(symbol(cell) for cell in row))
            if i < 2:
                print("--+---+--")

    def outcome(self, state=None) -> str:
        board = self.state if state is None else state
        if not self.terminal(board):
            raise ValueError("Game is not over yet")

        value = self.utility(board)
        if value == 1:
            return "X wins"
        if value == -1:
            return "O wins"
        return "Draw"

    def play(self, verbose: bool = True) -> "TicTacToe":
        """Run a full game; both players choose moves with minimax."""
        game = TicTacToe([row[:] for row in self.state])

        if verbose:
            print("Starting board:")
            game.display()

        while not game.terminal():
            current = game.player()
            action = game.minmax()
            game = game.result(game.state, action, current)

            if verbose:
                print(f"\n{current.value} plays {action}")
                game.display()

        if verbose:
            print(f"\nGame over: {game.outcome()}")

        return game


if __name__ == "__main__":
    TicTacToe().play()
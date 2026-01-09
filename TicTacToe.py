class Demo:
    board = [[' ' for _ in range(3)] for _ in range(3)]

    def __init__(self):
        self.init_board()

    @staticmethod
    def init_board():
        for i in range(3):
            for j in range(3):
                Demo.board[i][j] = ' '

    @staticmethod
    def disp_board():
        print("------------")
        for i in range(3):
            print("|", end="")
            for j in range(3):
                print(f"{Demo.board[i][j]} | ", end="")
            print()
            print("------------")

    @staticmethod
    def place_char(row, col, ch):
        if 0 <= row <= 2 and 0 <= col <= 2:
            Demo.board[row][col] = ch
        else:
            print("Invalid position....")

    @staticmethod
    def check_col_win():
        for i in range(3):
            if Demo.board[0][i] != ' ' and \
               Demo.board[0][i] == Demo.board[1][i] == Demo.board[2][i]:
                return True
        return False

    @staticmethod
    def check_row_win():
        for i in range(3):
            if Demo.board[i][0] != ' ' and \
               Demo.board[i][0] == Demo.board[i][1] == Demo.board[i][2]:
                return True
        return False

    @staticmethod
    def check_diagonal_win():
        return (
            Demo.board[0][0] != ' ' and
            Demo.board[0][0] == Demo.board[1][1] == Demo.board[2][2]
        ) or (
            Demo.board[0][2] != ' ' and
            Demo.board[0][2] == Demo.board[1][1] == Demo.board[2][0]
        )

    @staticmethod
    def is_board_full():
        for i in range(3):
            for j in range(3):
                if Demo.board[i][j] == ' ':
                    return False
        return True


class NameOfPlayer:
    def __init__(self, name, ch, demo):
        self.name = name
        self.ch = ch
        self.demo = demo

    def make_move(self):
        while True:
            try:
                print(f"{self.name}, enter your move (row and column between 0 and 2):")
                row = int(input())
                col = int(input())

                if row < 0 or row > 2 or col < 0 or col > 2:
                    print("Invalid input. Row and column must be between 0 and 2.")
                elif not self.is_valid_move(row, col):
                    print("Cell already taken. Try again.")
                else:
                    break
            except ValueError:
                print("Invalid input. Please enter numbers only.")

        Demo.place_char(row, col, self.ch)

    def is_valid_move(self, row, col):
        return Demo.board[row][col] == ' '


class TicTacGame:
    @staticmethod
    def main():
        d = Demo()
        p1 = NameOfPlayer("Vandana", 'X', d)
        p2 = NameOfPlayer("Bhavana", 'O', d)

        current_player = p1

        while True:
            print(f"{current_player.name}'s turn")
            current_player.make_move()
            Demo.disp_board()

            if (Demo.check_col_win() or
                Demo.check_row_win() or
                Demo.check_diagonal_win()):
                print(f"{current_player.name} has won!")
                break
            elif Demo.is_board_full():
                print("It's a draw!")
                break

            current_player = p2 if current_player == p1 else p1


if __name__ == "__main__":
    TicTacGame.main()
#
# hw9pr3.py
#
# Name: Your Name Here
#

# TTT-class
# game-play AND visualization!

import graphics as gw

class TTT:
    """A class representing a Tic-Tac-Toe game.
    Contains methods for game-play and data representation.
    """

    def __init__(self, strData):
        """Constructor for TTT class.
        Takes a string representation of the board and initializes data members.
        
        Args:
            strData (str): String representation of the board, using 'X', 'O', and ' '
        """
        # Initialize data_string with up to the first 9 characters of strData
        self.data_string = ''
        N = len(strData)
        for k in range(9):
            if k >= N:
                break
            else:
                self.data_string = self.data_string + strData[k]
        # Create board representation from data_string
        self.board = TTT.boardFromDataString(self.data_string)

    @staticmethod
    def boardFromDataString(dataString):
        """Static method that converts a string representation to a 2D board array.
        
        Args:
            dataString (str): String representation of the board
            
        Returns:
            list: 2D list representation of the board
        """
        tttBoard = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
        N = len(dataString)
        for k in range(N):
            r = k // 3  # Calculate row
            c = k % 3   # Calculate column
            tttBoard[r][c] = dataString[k]
        return tttBoard

    def __repr__(self):
        """Returns a string representation of the board with formatting.
        
        Returns:
            str: The formatted board for printing
        """
        s = ''
        for k in range(30):
            r = k // 6
            c = k % 6
            if (r % 2 == 0) and (c % 2 == 1):
                if c < 5:
                    s = s + '|'  # Vertical dividers
                else:
                    s = s + '\n'  # End of line
            elif (r % 2 == 1) and (c % 2 == 1):
                if c < 5:
                    s = s + '+'  # Intersection points
                else:
                    s = s + '\n'  # End of line
            elif (r % 2 == 1) and (c % 2 == 0):
                s = s + '-'  # Horizontal dividers
            else:
                s = s + self.board[r//2][c//2]  # Game pieces (X, O, or space)
        return s
    
    @staticmethod
    def dataStringFromBoard(board):
        """Converts a 2D board array back to a string representation.
        
        Args:
            board (list): 2D list representing the game board
            
        Returns:
            str: String representation of the board
        """
        dataString = ''
        for row in board:
            for element in row:
                dataString += element
        return dataString
    
    def addMove(self, row, col, ox):
        """Adds a move to the board at the specified position.
        
        Args:
            row (int): Row index (0-2)
            col (int): Column index (0-2)
            ox (str): The player's symbol ('X' or 'O')
        """
        # Update the 2D board
        self.board[row][col] = ox
        
        # Update the data_string to be consistent with the board
        self.data_string = TTT.dataStringFromBoard(self.board)
    
    def checkMove(self, row, col):
        """Checks if a move is legal (on the board and spot is open).
        
        Args:
            row (int): Row index
            col (int): Column index
            
        Returns:
            bool: True if move is legal, False otherwise
        """
        # Check if position is on the board
        if not self._isOnBoard(row, col):
            return False
        
        # Check if the spot is open
        return self.board[row][col] == ' '
    
    def _isOnBoard(self, row, col):
        """Helper method to check if a position is on the board.
        
        Args:
            row (int): Row index
            col (int): Column index
            
        Returns:
            bool: True if position is on the board, False otherwise
        """
        return 0 <= row < 3 and 0 <= col < 3
    
    def deleteMove(self, row, col):
        """Removes a move from the board at the specified position.
        
        Args:
            row (int): Row index (0-2)
            col (int): Column index (0-2)
        """
        # Check if position is on the board
        if not self._isOnBoard(row, col):
            return
        
        # Replace with space and update data_string
        self.board[row][col] = ' '
        self.data_string = TTT.dataStringFromBoard(self.board)
    
    def clearBoard(self):
        """Clears the board of all moves."""
        # Reset board to all spaces
        for row in range(3):
            for col in range(3):
                self.board[row][col] = ' '
        
        # Update data_string
        self.data_string = TTT.dataStringFromBoard(self.board)
    
    def winsFor(self, ox):
        """Checks if a player has won the game.
        
        Args:
            ox (str): The player's symbol ('X' or 'O')
            
        Returns:
            bool: True if player has won, False otherwise
        """
        # Check rows
        for row in range(3):
            if self.board[row][0] == ox and self.board[row][1] == ox and self.board[row][2] == ox:
                return True
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == ox and self.board[1][col] == ox and self.board[2][col] == ox:
                return True
        
        # Check diagonals
        if self.board[0][0] == ox and self.board[1][1] == ox and self.board[2][2] == ox:
            return True
        
        if self.board[0][2] == ox and self.board[1][1] == ox and self.board[2][0] == ox:
            return True
        
        return False

# Visualization Functions

def makeBoardGraphics(title, board_scale):
    """Creates a GraphWin object with a tic-tac-toe board.
    
    Args:
        title (str): Title for the window
        board_scale (float): Scale factor for window size
        
    Returns:
        GraphWin: Window object with the drawn game board
    """
    # Base dimensions
    width = 500 * board_scale
    height = 400 * board_scale
    
    # Create window
    win = gw.GraphWin(title, width, height)
    win.setBackground("white")
    
    # Calculate board dimensions
    board_size = min(width * 0.8, height * 0.8)
    margin_x = (width - board_size) / 2
    margin_y = (height - board_size) / 2
    
    # Draw vertical lines
    line1 = gw.Line(gw.Point(margin_x + board_size/3, margin_y), 
                    gw.Point(margin_x + board_size/3, margin_y + board_size))
    line1.draw(win)
    
    line2 = gw.Line(gw.Point(margin_x + 2*board_size/3, margin_y), 
                    gw.Point(margin_x + 2*board_size/3, margin_y + board_size))
    line2.draw(win)
    
    # Draw horizontal lines
    line3 = gw.Line(gw.Point(margin_x, margin_y + board_size/3), 
                    gw.Point(margin_x + board_size, margin_y + board_size/3))
    line3.draw(win)
    
    line4 = gw.Line(gw.Point(margin_x, margin_y + 2*board_size/3), 
                    gw.Point(margin_x + board_size, margin_y + 2*board_size/3))
    line4.draw(win)
    
    return win

def getMoveFromMouse(tttWin):
    """Gets a board position from a mouse click.
    
    Args:
        tttWin (GraphWin): Game window
        
    Returns:
        tuple: (row, col) of the clicked position
    """
    # Calculate board dimensions
    width = tttWin.getWidth()
    height = tttWin.getHeight()
    board_size = min(width * 0.8, height * 0.8)
    margin_x = (width - board_size) / 2
    margin_y = (height - board_size) / 2
    cell_size = board_size / 3
    
    while True:
        # Wait for a click
        click = tttWin.getMouse()
        x, y = click.getX(), click.getY()
        
        # Check if click is on the board
        if (margin_x <= x <= margin_x + board_size and 
            margin_y <= y <= margin_y + board_size):
            
            # Calculate row and col
            col = int((x - margin_x) // cell_size)
            row = int((y - margin_y) // cell_size)
            
            return (row, col)

def initTextArray(tSize):
    """Initializes an array of Text objects for the game board.
    
    Args:
        tSize (int): Font size for the text
        
    Returns:
        list: 2D array of Text objects
    """
    outArray = [[None, None, None], [None, None, None], [None, None, None]]
    
    # Calculate positions for text objects
    width, height = 500, 400  # Base window size
    board_size = min(width * 0.8, height * 0.8)
    margin_x = (width - board_size) / 2
    margin_y = (height - board_size) / 2
    cell_size = board_size / 3
    
    for row in range(3):
        for col in range(3):
            # Calculate center of cell
            center_x = margin_x + col * cell_size + cell_size / 2
            center_y = margin_y + row * cell_size + cell_size / 2
            
            # Create text object
            text = gw.Text(gw.Point(center_x, center_y), " ")
            text.setSize(tSize)
            
            outArray[row][col] = text
    
    return outArray

def drawTextArray(tArray, tttWin):
    """Draws the text array on the game window.
    
    Args:
        tArray (list): 2D array of Text objects
        tttWin (GraphWin): Game window
    """
    for row in tArray:
        for text in row:
            text.draw(tttWin)

def updateTextArray(tArray, tttObj):
    """Updates the text array to match the game board.
    
    Args:
        tArray (list): 2D array of Text objects
        tttObj (TTT): TTT object with the game state
    """
    for row in range(3):
        for col in range(3):
            tArray[row][col].setText(tttObj.board[row][col])

def undrawTextArray(tArray):
    """Undraws the text array from the window.
    
    Args:
        tArray (list): 2D array of Text objects
    """
    for row in tArray:
        for text in row:
            text.undraw()

def clearTextArray(tArray):
    """Clears the text in the text array.
    
    Args:
        tArray (list): 2D array of Text objects
    """
    for row in tArray:
        for text in row:
            text.setText(" ")

def makeGameMessage(message):
    """Creates a Text object with a game message.
    
    Args:
        message (str): Message to display
        
    Returns:
        Text: Text object with the message
    """
    # Create text object at the bottom of the window
    msg = gw.Text(gw.Point(250, 350), message)
    msg.setSize(14)
    msg.setStyle("bold")
    
    return msg

def makeDualButton():
    """Creates a dual button (Yes/No) for game restart.
    
    Returns:
        list: List of objects that make up the button
    """
    bList = []
    
    # Create button rectangle
    rect = gw.Rectangle(gw.Point(150, 300), gw.Point(350, 330))
    rect.setFill("light gray")
    bList.append(rect)
    
    # Create dividing line
    line = gw.Line(gw.Point(250, 300), gw.Point(250, 330))
    bList.append(line)
    
    # Create Yes and No text
    yes_text = gw.Text(gw.Point(200, 315), "(Y)es")
    no_text = gw.Text(gw.Point(300, 315), "(N)o")
    
    bList.append(yes_text)
    bList.append(no_text)
    
    return bList

def drawButton(bList, tttWin):
    """Draws the button on the game window.
    
    Args:
        bList (list): List of button objects
        tttWin (GraphWin): Game window
    """
    for item in bList:
        item.draw(tttWin)

def undrawButton(bList):
    """Undraws the button from the window.
    
    Args:
        bList (list): List of button objects
    """
    for item in bList:
        item.undraw()

def pressButton(tttWin):
    """Handles button press events.
    
    Args:
        tttWin (GraphWin): Game window
        
    Returns:
        str: "yes", "no", or None based on button press
    """
    # Wait for a click
    click = tttWin.getMouse()
    x, y = click.getX(), click.getY()
    
    # Check if click is on the button
    if 150 <= x <= 350 and 300 <= y <= 330:
        if x < 250:
            return "yes"
        else:
            return "no"
    
    return None

def main():
    """Main function to run the Tic-Tac-Toe game."""
    # Create game window and initialize game
    tttWin = makeBoardGraphics("Tic-Tac-Toe!", 1.0)
    tttObj = TTT(" " * 9)  # Empty board
    tArray = initTextArray(36)
    drawTextArray(tArray, tttWin)
    
    play_again = True
    current_player = 'X'  # X always goes first
    
    while play_again:
        # Game loop
        game_over = False
        moves_made = 0
        
        while not game_over:
            # Get move from current player
            row, col = getMoveFromMouse(tttWin)
            
            # Check if move is valid
            if tttObj.checkMove(row, col):
                # Make the move
                tttObj.addMove(row, col, current_player)
                updateTextArray(tArray, tttObj)
                moves_made += 1
                
                # Check for win
                if tttObj.winsFor(current_player):
                    msg = makeGameMessage(f"Player {current_player} wins! Play again?")
                    msg.draw(tttWin)
                    game_over = True
                # Check for tie
                elif moves_made == 9:
                    msg = makeGameMessage("It's a tie! Play again?")
                    msg.draw(tttWin)
                    game_over = True
                else:
                    # Switch players
                    current_player = 'O' if current_player == 'X' else 'X'
        
        # Game ended, show button
        bList = makeDualButton()
        drawButton(bList, tttWin)
        
        # Wait for player's decision
        choice = None
        while choice not in ["yes", "no"]:
            choice = pressButton(tttWin)
        
        # Handle decision
        if choice == "yes":
            # Reset game
            tttObj.clearBoard()
            updateTextArray(tArray, tttObj)
            msg.undraw()
            undrawButton(bList)
            current_player = 'X'  # X always goes first
        else:
            # End game
            play_again = False
            tttWin.close()

# Run the game if this script is executed directly
if __name__ == "__main__":
    main()
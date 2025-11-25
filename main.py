import sys,random
from PySide6.QtWidgets import QMainWindow,QApplication,QLineEdit,QFileDialog
from PySide6.QtWidgets import QFrame
from functools import partial
from PySide6.QtCore import Qt
from ui_mainwindow import Ui_MainWindow
from sudoku import Sudoku

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0F9DB8;
            }
            QMenuBar {
                background-color: #0000FF;
                color: white;
            }
            QMenuBar::item {
                background: transparent;
                padding: 5px 15px;
                color: white;
            }
            QMenuBar::item:selected {
                background-color: #17B8D8;
                color: white;
            }
            QMenuBar::item:pressed {
                background-color: #0C7F91;
            }
            QMenu {
                background-color: #0000FF;
                color: white;
                border: 1px solid white;
            }
            QMenu::item {
                padding: 6px 25px;
                background: transparent;
                color: white;
            }
            QMenu::item:selected {
                background-color: #17B8D8;
            }
            QMenu::item:pressed {
                background-color: #0C7F91;
            }
        """)
        self.user_sudoku = [[QLineEdit() for i in range(9)] for j in range(9)]
        self.ui.actionNew_Game.triggered.connect(self.new_game)
        self.ui.actionOpen_Game.triggered.connect(self.open_game)
        self.user_sudoku_edit = [[None for i in range(9)] for j in range(9)]
        row = 0
        for i in range(13):
            if i==0 or i==4 or i==8 or i==12:
                h_line = QFrame()
                h_line.setFrameShape(QFrame.Shape.HLine)
                h_line.setFrameShadow(QFrame.Shadow.Sunken)
                h_line.setStyleSheet("background-color:red")
                self.ui.gridLayout.addWidget(h_line,i,0,1,9*2)
            else:
                for j in range(9):
                    if j % 3 == 0:
                        v_line = QFrame()
                        v_line.setFrameShape(QFrame.Shape.VLine)
                        v_line.setFrameShadow(QFrame.Shadow.Sunken)
                        v_line.setStyleSheet("background-color:red")
                        self.ui.gridLayout.addWidget(v_line,i,j*2)
                    if i==1 or i==2 or i==3:
                        row = i-1
                    elif i==5 or i==6 or i==7:
                        row = i-2
                    elif i==9 or i==10 or i==11:
                        row = i-3
                    le = QLineEdit()
                    name = f"{row}{j}"
                    le.setObjectName(name)
                    le.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.ui.gridLayout.addWidget(le,i,j*2+1)
                    le.textChanged.connect(partial(self.check,row,j))
                    self.user_sudoku_edit[row][j] = le
                row += 1
        self.new_game()
    
    def generate_this_game_to_textFile(self):
        file = open("game-2.txt",mode="w")
        for i in range(9):
            for j in range(9):
                number = str(self.user_sudoku.board[i][j])
                file.write(number + " ")
            file.write("\n")
        file.close()

    def open_game(self):
        file_path = QFileDialog.getOpenFileName()[0]
        if file_path:
            text_file = open(file_path,mode="r")
            layout = self.ui.gridLayout
            count = 0
            for line in text_file.readlines():
                numbers = line.split(" ")
                for number in numbers:
                    if number.strip() != "":
                        line_edits = [
                            layout.itemAt(i).widget()
                            for i in range(layout.count())
                            if isinstance(layout.itemAt(i).widget(), QLineEdit)
                        ]
                        widget = line_edits[count]
                        if number != "None":
                            widget.setText(number)
                            widget.setReadOnly(True)
                            widget.setStyleSheet("background-color:#0000FF;")
                        else:
                            widget.setText("")
                            widget.setReadOnly(False)
                            widget.setStyleSheet("background-color:#000000;")
                        count += 1

    def new_game(self):
        self.user_sudoku = Sudoku(3,seed=random.randint(1,1000)).difficulty(0.3)
        for i in range(9):
            for j in range(9):
                name = f"{i}{j}"
                layout = self.ui.gridLayout
                for k in range(layout.count()):
                    item = layout.itemAt(k)
                    widget = item.widget()
                    if widget.objectName() == name:
                        if str(self.user_sudoku.board[i][j]) != "None":
                            widget.setText(str(self.user_sudoku.board[i][j]))
                            widget.setReadOnly(True)
                            self.user_sudoku_edit[i][j].setReadOnly(True)
                            widget.setStyleSheet("background-color:#0000FF;")
                        else:
                            widget.setText("")
                            widget.setReadOnly(False)
                            self.user_sudoku_edit[i][j].setReadOnly(False)
                            widget.setStyleSheet("background-color:#000000;")   

    def check(self,row,column,text):
        if text == "":
            self.user_sudoku.board[row][column] = "None"
        name = f"{row}{column}"
        layout = self.ui.gridLayout
        for k in range(layout.count()):
            item = layout.itemAt(k)
            widget = item.widget()
            if widget.objectName() == name:
                widget.setStyleSheet("background-color:#000000;")
        if text not in ["1","2","3","4","5","6","7","8","9"]:
            self.user_sudoku_edit[row][column].setText("")
        else:
            if str(self.user_sudoku.board[row][column]) == "None":
                #Repeat in rows
                for i in range(9):
                    if int(text) in self.user_sudoku.board[row]:
                        name = f"{row}{column}"
                        layout = self.ui.gridLayout
                        for k in range(layout.count()):
                            item = layout.itemAt(k)
                            widget = item.widget()
                            if widget.objectName() == name:
                                widget.setStyleSheet("background-color:#FF0000;")
                        return
                #Repeat in columns
                for j in range(9):
                    col = [self.user_sudoku.board[r][column] for r in range(9)]
                    if int(text) in col:
                        name = f"{row}{column}"
                        layout = self.ui.gridLayout
                        for k in range(layout.count()):
                            item = layout.itemAt(k)
                            widget = item.widget()
                            if widget.objectName() == name:
                                widget.setStyleSheet("background-color:#FF0000;")
                        return
                #Repeat in boards 3*3
                for i in range(9):
                    for j in range(9):
                        if i>=0 and i<=2 and j>=0 and j<=2\
                            and 0<=row<=2 and 0<=column<=2:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=0 and i<=2 and j>=3 and j<=5\
                            and 0<=row<=2 and 3<=column<=5:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=0 and i<=2 and j>=6 and j<=8\
                            and 0<=row<=2 and 6<=column<=8:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=3 and i<=5 and j>=0 and j<=2\
                            and 3<=row<=5 and 0<=column<=2:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=3 and i<=5 and j>=3 and j<=5\
                            and 3<=row<=5 and 3<=column<=5:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=3 and i<=5 and j>=6 and j<=8\
                            and 3<=row<=5 and 6<=column<=8:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=6 and i<=8 and j>=0 and j<=2\
                            and 6<=row<=8 and 0<=column<=2:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=6 and i<=8 and j>=3 and j<=5\
                            and 6<=row<=8 and 3<=column<=5:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                        elif i>=6 and i<=8 and j>=6 and j<=8\
                            and 6<=row<=8 and 6<=column<=8:
                            if text == str(self.user_sudoku.board[i][j]):
                                name = f"{row}{column}"
                                layout = self.ui.gridLayout
                                for k in range(layout.count()):
                                    item = layout.itemAt(k)
                                    widget = item.widget()
                                    if widget.objectName() == name:
                                        widget.setStyleSheet("background-color:#FF0000;")
                                return
                self.user_sudoku.board[row][column] = int(text)

app = QApplication(sys.argv)
main = Main()
main.show()
app.exec()
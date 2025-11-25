# 🧩 Sudoku Game

A Python + PySide6 Project


![Sudoku Screenshot 1](screenshot/image-1.png)  
![Sudoku Screenshot 2](screenshot/image-2.png)
![Sudoku Screenshot 3](screenshot/image-3.png)



The Sudoku Game is a fully interactive puzzle application built using Python (v3.12+) and PySide6 (Qt for Python).
This project generates a 9×9 Sudoku board, validates user input in real-time, handles file loading/saving, and creates a clean, modern UI with custom styles.

## ✨ Features

- 🔢 Dynamic 9×9 Sudoku Grid created entirely with code
- 
- 🎨 Custom Stylesheet for QMainWindow, MenuBar, Menu, and Cells
- 
- 🧠 Real-time Validation of:
- 
- Row duplicates
- 
- Column duplicates
- 
- 3×3 box duplicates
- 
- 🧩 Automatic Puzzle Generation using the Sudoku library
- 
- 🔒 Original puzzle numbers are read-only
- 
- ✏️ User input cells with instant visual feedback
- 
- 📂 Load Sudoku from text file (.txt)
- 
- 💾 Export Current Puzzle to text file
- 
- 🔄 Start a new game randomly

---

## 🧠 How The Game Works
### 🟦 1. Grid Generation

The 9×9 board is created programmatically using nested loops.
PySide6 widgets used:

QLineEdit for input cells

QFrame (HLine / VLine) for the red borders between 3×3 regions

Each input widget is named using coordinates:

"00", "01", ..., "88"


This makes cell lookup extremely easy.

### 🧠 2. Puzzle Generation

A random Sudoku is created at start:

self.user_sudoku = Sudoku(3, seed=random.randint(1, 1000)).difficulty(0.3)


Difficulty 0.3 means roughly 30% of cells remain editable.

### 🔎 3. Validation System

Whenever a user types in a cell:

Row duplicates are checked

Column duplicates are checked

The corresponding 3×3 box is checked

Invalid cells are highlighted red

Valid input is accepted and saved

This logic is inside the check() method.

### 📂 4. Load & Save System
Save the current generated puzzle:
generate_this_game_to_textFile()


A .txt file like this is created:

5 3 None None 7 ...
6 None None 1 9 ...
...

Load a saved puzzle:

Reads the .txt file

Fills all cells

Fixed numbers get blue background

Editable cells get black background

---

## 🎨 UI Styling

The main stylesheet:

QMainWindow background → #0F9DB8

Menubar background → Blue

Menu hover and pressed states

Blue cells → fixed puzzle numbers

Black cells → editable

Red → invalid user input

This gives the game a polished, modern look.

## ▶️ How to Run

Install dependencies:

pip install PySide6
pip install sudoku


Run:

python main.py

## 🚀 Future Improvements

- Auto-solver (Backtracking)
- 
- Difficulty selector
- 
- Timer & Scoreboard
- 
- Better algorithm for 3×3 box detection
- 
- Mobile / Tablet layout
- 
- Dark/Light theme

## 👨‍💻 Author

Created with ❤️ by Sajjad Saljoghi
A Python & Qt enthusiast passionate about AI and clean UI design.
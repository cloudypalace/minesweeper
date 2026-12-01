from cell import Cell
from board import Board
import os
import tkinter as tk
from tkinter import messagebox

mine_judgment = True
rows =10
cols = 10
mines =10
buttons = list()

board:Board

def reveal(i:int, j:int, root):
    result = board.reveal(i, j)
    refresh_ui()
    game_end(result)

def flag(i:int, j:int, event):    # event 是 bind 传进来的
    board.toggle_flag(i, j)
    refresh_ui()

def quick_reveal(i:int,j:int,event):
    result = board.quick_reveal(i,j)
    refresh_ui()
    game_end(result)

def refresh_ui():
    for i in range(rows):
        for j in range(cols):
            cell = board.My_Borad[i][j]
            btn = buttons[i][j]
            if cell.is_revealed:
                if cell.is_mine:
                    btn.config(text="💣", relief="sunken",bg="#BC1313")
                elif cell.adjacent_mines > 0:
                    btn.config(text=str(cell.adjacent_mines), relief="sunken",bg="#D7DFE7")
                else:
                    btn.config(text="", relief="sunken",bg="#D7DFE7")
            elif cell.is_flagged:
                btn.config(text="🚩", relief="raised",bg="#767C83")
            else:
                btn.config(text="",relief="raised",bg="#767C83")


def game_end(result):

    if mine_judgment and not result:
        str = "游戏结束,你输了！"
        good_game(root,str)

    win = board.check_win()

    if win:
        if mine_judgment == True:
            str = "游戏结束,你赢了！"
        else:
            str = "游戏结束"
        good_game(root,str)

def good_game(root,str):

    def go_on():
        global mine_judgment
        mine_judgment = False
        modal.destroy()

    def go_end():
        modal.destroy()
        root.destroy()

    def new_game():
        init()
        refresh_ui()
        modal.destroy()

    
    modal = tk.Toplevel(root)
    modal.grab_set()

    label = tk.Label(modal,text=str)
    label.pack(pady=(20,10))

    btn1 = tk.Button(modal,text="再来一局",command=new_game)
    btn2 = tk.Button(modal,text="继续",command=go_on)
    btn3 = tk.Button(modal,text="结束",command=go_end)
    btn1.pack()
    btn2.pack()
    btn3.pack()

    root.wait_window(modal)

def init():
    global buttons,board,rows,cols,mines,mine_judgment

    mine_judgment = True

    board = Board(rows,cols,mines)

    buttons = [[None]*cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            btn = tk.Button(root, text="", width=2, height=1, command=lambda i=i, j=j: reveal(i, j, root),bg="#767C83")
            btn.grid(row=i, column=j)
            btn.bind("<Button-3>", lambda event, i=i, j=j: flag(i, j, event))
            btn.bind('<Double-Button-1>',lambda event, i=i, j=j:quick_reveal(i,j,event))
            buttons[i][j] = btn
    
    menubar = tk.Menu(root)
    root.config(menu=menubar)

    file_menu = tk.Menu(menubar,tearoff=0)
    menubar.add_cascade(label="文件",menu=file_menu)

    file_menu.add_command(label="设置",command=config)
    file_menu.add_separator()
    file_menu.add_command(label="退出")


def config():
    def difficulties(diff:int):
        global cols,rows,mines
        match diff:
            case 1:
                cols,rows,mines = 10,10,10
            case 2:
                cols,rows,mines = 16,16,40
            case 3:
                cols,rows,mines = 30,16,99

        for w in root.winfo_children():
            w.destroy()

        init()
        refresh_ui()
        
    modal = tk.Toplevel(root)
    modal.grab_set()

    but1 = tk.Button(modal,text="简单",command=lambda:difficulties(1))
    but2 = tk.Button(modal,text="一般",command=lambda:difficulties(2))
    but3 = tk.Button(modal,text="困难",command=lambda:difficulties(3))

    but1.pack()
    but2.pack()
    but3.pack()


root = tk.Tk()
root.title("扫雷")

init()
refresh_ui()

root.mainloop()
from dataclasses import dataclass
from cell import Cell
from board import Board
import os
import tkinter as tk
from tkinter import messagebox,Frame,Label


@dataclass
class Appstate:

    buttons = list()

    mine_judgment = True

    rows =10
    cols = 10
    mines =10
    board = Board(rows,cols,mines)

    leaft_mines:int = 10

    def config_diff(self,rows,cols,mines):
        self.rows = rows
        self.cols = cols
        self.cols = mines
        self.board = Board(rows,cols,mines)


app_state = Appstate()


def reveal(i:int, j:int, root):
    result = app_state.board.reveal(i, j)
    refresh_ui(root)
    game_end(result)

def flag(i:int, j:int, event):    # event 是 bind 传进来的
    app_state.board.toggle_flag(i, j)
    app_state.leaft_mines -= 1
    refresh_ui(root)

def quick_reveal(i:int,j:int,event):
    result = app_state.board.quick_reveal(i,j)
    refresh_ui(root)
    game_end(result)

def refresh_ui(root):
    for i in range(app_state.rows):
        for j in range(app_state.cols):
            cell = app_state.board.My_Borad[i][j]
            btn = app_state.buttons[i][j]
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

    if app_state.mine_judgment and not result:
        str = "游戏结束,你输了！"
        good_game(root,str)

    win = app_state.board.check_win()

    if win:
        if app_state.mine_judgment == True:
            str = "游戏结束,你赢了！"
        else:
            str = "游戏结束"
        good_game(root,str)

def good_game(root,str):

    def go_on():
        app_state.mine_judgment = False
        modal.destroy()

    def go_end():
        modal.destroy()
        root.destroy()

    def new_game():
        init(root)
        refresh_ui(root)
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

def init(root):
    global app_state

    app_state.mine_judgment = True

    head = Frame(root)
    body = Frame(root)

    app_state.label_leftmine = Label(head,text=app_state.leaft_mines,fg="#ff3b30",bg="#111")
    app_state.label_leftmine.pack()
    head.pack()


    app_state.buttons = [[None]*app_state.cols for _ in range(app_state.rows)]
    for i in range(app_state.rows):
        for j in range(app_state.cols):
            btn = tk.Button(body, text="", width=2, height=1, command=lambda i=i, j=j: reveal(i, j, root),bg="#767C83")
            btn.grid(row=i, column=j)
            btn.bind("<Button-3>", lambda event, i=i, j=j: flag(i, j, event))
            btn.bind('<Double-Button-1>',lambda event, i=i, j=j:quick_reveal(i,j,event))
            app_state.buttons[i][j] = btn

    body.pack()
    
    menubar = tk.Menu(root)
    root.config(menu=menubar)

    file_menu = tk.Menu(menubar,tearoff=0)
    menubar.add_cascade(label="文件",menu=file_menu)

    file_menu.add_command(label="设置",command=config)
    file_menu.add_separator()
    file_menu.add_command(label="退出")


def config():
    def difficulties(diff:int):
        global app_state
        match diff:
            case 1:
                app_state.config_diff(10,10,10)
            case 2:
                app_state.config_diff(16,16,40)
            case 3:
                app_state.config_diff(30,16,99)

        for w in root.winfo_children():
            w.destroy()

        init(root)
        refresh_ui(root)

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

init(root)
refresh_ui(root)

root.mainloop()
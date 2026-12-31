from ast import pattern
from itertools import count
from shutil import move
import tkinter as tk
import traceback
import chess
import re
import builtins
from pathlib import Path
from collections import Counter
import math
import random
import time
import threading
import copy
import numpy as np



difficulty = 1000

MOBILITY_WEIGHTS = {
    "P": 1,
    "N": 4,
    "B": 3,
    "R": 2,
    "Q": 1,
    "K": 0,
}









window =tk.Tk()
chessboard = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive\Pictures\Screenshots 1\the chessboard.png")
 # this is the image for the chessboard my user will play on



piece_assets = Path(__file__).resolve().parent / "chess_pieces"



PIECE_VALUES = {
    "pawn": 82,
    "knight": 337,
    "bishop": 365,
    "rook": 477,
    "queen": 1025,
    "king": 10000,
}



()

class ApplicationState:
    def __init__(self, window, router):
        self.window = window
        self.router = router

class PvPMode(ApplicationState):
    def run(self, b):
        move_next_page(b)

class AiMode(ApplicationState):
    def run(self, b):
        move_next_page(b)

class BattleMode(ApplicationState):
    def run(self, b):
        move_next_page(b)

class GameEngineRouter:
    def __init__(self, window):
        self.window = window
        self.state_map = {
            "Player v Player": PvPMode,
            "Player v AI":     AiMode,
            "BattleMode":    BattleMode,
            
        }

    def route_state(self, choice_string):
        if choice_string in self.state_map:
            TargetClass = self.state_map[choice_string]
            active_state = TargetClass(self.window, self)
            active_state.run(choice_string)


print_count = 0
original_print = builtins.print

move_count = 0
move_history = []
last_printed = None

def print_move(notation, pattern):
    global move_count, last_printed
    if re.fullmatch(pattern, notation):
       
        move_count += 1
        last_printed = f"{notation} {move_count}"
        original_print(notation)
        move_history.append(last_printed)

blueknight = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_knight.png")
bluerook = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_rook.png")
bluebishop = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_bishop.png")
bluequeen = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_queen.png")
blueking = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_king.png")
bluepawn = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\blue_pawn.png")


whiterook = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\WHITEROOK.png")
whitebishop = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\white_bishop.png")
whitequeen = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\white_queen.png")
whiteking = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\white_king.png")
whitepawn = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\white_pawn.png")
whiteknight = tk.PhotoImage(file=r"C:\Users\oriol\OneDrive - Christ's Hospital School\__pycache__\chess images\white_knight.png")
# these are all my piece images

window.configure(bg="#324A66")
window.title("Chess Live")
xcoords = {
        "a": 433, 
        "b": 498,
        "c": 563,
        "d": 628,
        "e": 693,
        "f": 758,
        "g": 823,
        "h": 888
} 
    
ycoords = {
        "8": 121,
        "7":188,
        "6": 255,
        "5": 322,
        "4": 389,
        "3": 456,
        "2": 523,
        "1": 590,
} 







# when a piece moves it updates the matrix above using matrix operations. 





Title = tk.Label(window, text="Welcome to Chess Live", font=("Consolas", 48, "bold"), fg="black", bg="#324A66")
Title.pack(pady=0)  



Intro = tk.Label(window, text="Pick your mode", font=("Courier New", 24, "bold"), fg="black", bg="#324A66")
Intro.pack(pady = 20)

buttons = ("Player v Player", "Player v AI", "BattleMode") # dynamic OOP, used to create menu options  - A level feature
class Modes:
    def __init__(self, text, router_instance):
        self.text = text
        self.router = router_instance
    def button(self):
        for button in self.text:
            btn = tk.Button(window, text=button, font=("Courier New", 24, "bold"), bg="#324A66", command=lambda b=button: self.router.route_state(b))
            btn.pack(pady=20)

# These buttons allow the user to pick which mode in my game they want to play
# it also uses dynamic OOP allwoing me to add more buttons quickly in a list

  #button list used for dynamic OOP
pieces = ("bluerook")
def move_next_page(b):
    b = str(b).strip()
    newpage = tk.Toplevel(window, bg="#324A66", width=1000, height=1000)
    
    label = tk.Label(newpage, text= b, font=("Courier New", 58, "bold"), fg="black", bg="#324A66")
    label.pack()


    newpage.title(b)
  

 
    if b == "Player v Player":

       
        
        chessboard_label = tk.Label(newpage, image=chessboard)
        chessboard_label.image = chessboard
        chessboard_label.pack()

        # these are my different pieces being binded to functions allowing them all to be draggable aswell as snap into positions on the chess board.

        king_label = tk.Label(newpage, image=blueking, bg="#324A66")
        newpage.blue_king = king_label

        king_label.place(x=693, y=121)  # e8

        king_label.bind("<ButtonPress-1>", start_dragblueking)
        king_label.bind("<B1-Motion>", dragblueking)
        king_label.bind("<ButtonRelease-1>", move_to_rankblueking)
        
        rook_label = tk.Label(newpage, image=bluerook, bg="#324A66")      
        rook_label.place(x=433, y=121)
    
        rook_label.bind("<ButtonPress-1>", start_dragbluerook)
        rook_label.bind("<B1-Motion>", dragbluerook)
        rook_label.bind("<ButtonRelease-1>", move_to_rankbluerook)

        knight_label = tk.Label(newpage, image=blueknight, bg="#324A66")      
        knight_label.place(x=498, y=121)
            
        knight_label.bind("<ButtonPress-1>", start_dragblueknight)
        knight_label.bind("<B1-Motion>", dragblueknight)
        knight_label.bind("<ButtonRelease-1>", move_to_rankblueknight)

        bluebishop_label = tk.Label(newpage, image=bluebishop, bg="#324A66")      
        bluebishop_label.place(x=563, y=121)
                    
        bluebishop_label.bind("<ButtonPress-1>", start_dragbluebishop)
        bluebishop_label.bind("<B1-Motion>", drag_bluebishop)
        bluebishop_label.bind("<ButtonRelease-1>", move_to_rank_bluebishop)

        queen_label = tk.Label(newpage, image=bluequeen, bg="#324A66")
        queen_label.place(x=628, y=121)
        queen_label.bind("<ButtonPress-1>", start_dragbluequeen)
        queen_label.bind("<B1-Motion>", dragbluequeen)
        queen_label.bind("<ButtonRelease-1>", move_to_rank_bluequeen)

        
        bishop2_label = tk.Label(newpage, image=bluebishop, bg="#324A66")
        bishop2_label.place(x=758, y=121)

        bishop2_label.bind("<ButtonPress-1>", start_dragbluebishop)
        bishop2_label.bind("<B1-Motion>", drag_bluebishop)
        bishop2_label.bind("<ButtonRelease-1>", move_to_rank_bluebishop)

        knight2_label = tk.Label(newpage, image=blueknight, bg="#324A66")
        knight2_label.place(x=823, y=121)  # g8
        knight2_label.bind("<ButtonPress-1>", start_dragblueknight)
        knight2_label.bind("<B1-Motion>", dragblueknight)
        knight2_label.bind("<ButtonRelease-1>", move_to_rankblueknight)

        rook2_label = tk.Label(newpage, image=bluerook, bg="#324A66")
        rook2_label.place(x=888, y=121)  # h8
        rook2_label.bind("<ButtonPress-1>", start_dragbluerook)
        rook2_label.bind("<B1-Motion>", dragbluerook)
        rook2_label.bind("<ButtonRelease-1>", move_to_rankbluerook)

        whiterook_label = tk.Label(newpage, image=whiterook, bg="#324A66")      
        whiterook_label.place(x=433, y=590)
            
        whiterook_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook_label.bind("<B1-Motion>", dragwhiterook)
        whiterook_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
        
        whiteknight_label = tk.Label(newpage, image=whiteknight, bg="#324A66")      
        whiteknight_label.place(x=498, y=590)
                    
        whiteknight_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
        
        whitebishop_label = tk.Label(newpage, image=whitebishop, bg="#324A66")      
        whitebishop_label.place(x=563, y=590)
                            
        whitebishop_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
        
        whitequeen_label = tk.Label(newpage, image=whitequeen, bg="#324A66")
        whitequeen_label.place(x=628, y=590)
        whitequeen_label.bind("<ButtonPress-1>", start_dragwhitequeen)
        whitequeen_label.bind("<B1-Motion>", dragwhitequeen)
        whitequeen_label.bind("<ButtonRelease-1>", move_to_rankwhitequeen)
        
        whitebishop2_label = tk.Label(newpage, image=whitebishop, bg="#324A66")
        whitebishop2_label.place(x=758, y=590)
        
        whitebishop2_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop2_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop2_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
        
        whiteknight2_label = tk.Label(newpage, image=whiteknight, bg="#324A66")
        whiteknight2_label.place(x=823, y=590)  
        whiteknight2_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight2_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight2_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
        
        whiterook2_label = tk.Label(newpage, image=whiterook, bg="#324A66")
        whiterook2_label.place(x=888, y=590)  # h8
        whiterook2_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook2_label.bind("<B1-Motion>", dragwhiterook)
        whiterook2_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
        
        whiteking_label = tk.Label(newpage, image=whiteking, bg="#324A66")
        newpage.white_king = whiteking_label
        whiteking_label.place(x=693, y=590)  # e8
 
        whiteking_label.bind("<ButtonPress-1>", start_dragwhiteking)
        whiteking_label.bind("<B1-Motion>", dragwhiteking)
        whiteking_label.bind("<ButtonRelease-1>", move_to_rankwhiteking)       


        whitepawn_labels = {}

        for file_name, x in xcoords.items():
            whitepawn_label = tk.Label(newpage, image=whitepawn, bg="#324A66")
            whitepawn_label.place(x=x, y=ycoords["2"])

            whitepawn_label.bind("<ButtonPress-1>", start_dragwhitepawn)
            whitepawn_label.bind("<B1-Motion>", dragwhitepawn)
            whitepawn_label.bind("<ButtonRelease-1>", move_to_rankwhitepawn)


            whitepawn_labels[file_name] = whitepawn_label
            
        newpage.white_pawns = tuple(whitepawn_labels.values())
             

        newpage.white_pieces = newpage.white_pawns + (
                        whiterook_label,
                        whiteknight_label,
                        whitebishop_label,
                        whitequeen_label,
                        whiteking_label,
                        whitebishop2_label,
                        whiteknight2_label,
                        whiterook2_label,
                                        )
        pawn_labels = {}
            
        for file_name, x in xcoords.items(): # this loop places a pawn on on each file
                    pawn_label = tk.Label(newpage, image=bluepawn, bg="#324A66")
                    pawn_label.place(x=x, y=ycoords["7"])
        
                    pawn_label.bind("<ButtonPress-1>", start_dragbluepawn)
                    pawn_label.bind("<B1-Motion>", dragbluepawn)
                    pawn_label.bind("<ButtonRelease-1>", move_to_rankbluepawn)
        
                    pawn_labels[file_name] = pawn_label
                    bluepieces = (king_label,  rook_label,   knight_label,     bluebishop_label,       queen_label, bishop2_label, knight2_label, rook2_label,  pawn_label,)
                
                
        newpage.white_pieces = tuple(whitepawn_labels.values()) + (
            whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
            whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label,
        )

        newpage.bluepawns = tuple(pawn_labels.values())
        newpage.blue_pieces = tuple(pawn_labels.values()) + (
            rook_label, knight_label, bluebishop_label, queen_label,
            king_label, bishop2_label, knight2_label, rook2_label,
        )
        newpage.piece_values = {}
        piece_groups = (
            ("pawn", newpage.white_pawns, newpage.bluepawns),
            ("rook", (whiterook_label, whiterook2_label), (rook_label, rook2_label)),
            ("knight", (whiteknight_label, whiteknight2_label), (knight_label, knight2_label)),
            ("bishop", (whitebishop_label, whitebishop2_label), (bluebishop_label, bishop2_label)),
            ("queen", (whitequeen_label,), (queen_label,)),
            ("king", (whiteking_label,), (king_label,)),
        )
        for piece_type, white_labels, black_labels in piece_groups:
            for piece_label in white_labels:
                newpage.piece_values[piece_label] = PIECE_VALUES[piece_type]
            for piece_label in black_labels:
                newpage.piece_values[piece_label] = -PIECE_VALUES[piece_type]

        newpage.board = [
            [rook_label, knight_label, bluebishop_label, queen_label,
             king_label, bishop2_label, knight2_label, rook2_label],
            [pawn_labels[file_name] for file_name in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [whitepawn_labels[file_name] for file_name in "abcdefgh"],
            [whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
             whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label],


        ]

        piece_counts = Counter(
                        piece for row in newpage.board for piece in row if piece != None
                    )
    whiterook_label2 = tk.Label(newpage, image=whiterook, bg="#324A66")
         
    whiterook_label2.bind("<ButtonPress-1>", start_dragwhiterook)
    whiterook_label2.bind("<B1-Motion>", dragwhiterook)
    whiterook_label2.bind("<ButtonRelease-1>", move_to_rankwhiterook) 

    whiteknight_label2 = tk.Label(newpage, image=whiteknight, bg="#324A66")
    
    whiteknight_label2.bind("<ButtonPress-1>", start_dragwhiteknight)
    whiteknight_label2.bind("<B1-Motion>", dragwhiteknight)
    whiteknight_label2.bind("<ButtonRelease-1>", move_to_rank_whiteknight)  
    
    whitebishop_label2 = tk.Label(newpage, image=whitebishop, bg="#324A66")
    
    whitebishop_label2.bind("<ButtonPress-1>", start_dragwhitebishop)
    whitebishop_label2.bind("<B1-Motion>", drag_whitebishop)
    whitebishop_label2.bind("<ButtonRelease-1>", move_to_rank_whitebishop)

    whitequeen_label2 = tk.Label(newpage, image=whitequeen, bg="#324A66")
    
    whitequeen_label2.bind("<ButtonPress-1>", start_dragwhitequeen)
    whitequeen_label2.bind("<B1-Motion>", dragwhitequeen)
    whitequeen_label2.bind("<ButtonRelease-1>", move_to_rankwhitequeen)

       
    if b == "Player v AI":
                # these are my different pieces being binded to functions allowing them all to be draggable aswell as snap into positions on the chess board.
        chessboard_label = tk.Label(newpage, image=chessboard)
        chessboard_label.image = chessboard
        chessboard_label.pack()
        

        
    
        
       
               
        king_label = tk.Label(newpage, image=blueking, bg="#324A66")
        newpage.blue_king = king_label
        king_label.place(x=693, y=121)  # e8
        
       
                
        rook_label = tk.Label(newpage, image=bluerook, bg="#324A66")      
        rook_label.place(x=433, y=121)
            
        
        
        knight_label = tk.Label(newpage, image=blueknight, bg="#324A66")      
        knight_label.place(x=498, y=121)
                
       
        
        bluebishop_label = tk.Label(newpage, image=bluebishop, bg="#324A66")      
        bluebishop_label.place(x=563, y=121)
                            
        
        
        queen_label = tk.Label(newpage, image=bluequeen, bg="#324A66")
        queen_label.place(x=628, y=121)
        
        
        bishop2_label = tk.Label(newpage, image=bluebishop, bg="#324A66")
        bishop2_label.place(x=758, y=121)
        
        
        knight2_label = tk.Label(newpage, image=blueknight, bg="#324A66")
        knight2_label.place(x=823, y=121)  # g8
       
        
        rook2_label = tk.Label(newpage, image=bluerook, bg="#324A66")
        rook2_label.place(x=888, y=121)  # h8
        
        
        whiterook_label = tk.Label(newpage, image=whiterook, bg="#324A66")      
        whiterook_label.place(x=433, y=590)
                    
        whiterook_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook_label.bind("<B1-Motion>", dragwhiterook)
        whiterook_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
                
        whiteknight_label = tk.Label(newpage, image=whiteknight, bg="#324A66")      
        whiteknight_label.place(x=498, y=590)
                        
        whiteknight_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
                
        whitebishop_label = tk.Label(newpage, image=whitebishop, bg="#324A66")      
        whitebishop_label.place(x=563, y=590)
                                    
        whitebishop_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
                
        whitequeen_label = tk.Label(newpage, image=whitequeen, bg="#324A66")
        whitequeen_label.place(x=628, y=590)
        whitequeen_label.bind("<ButtonPress-1>", start_dragwhitequeen)
        whitequeen_label.bind("<B1-Motion>", dragwhitequeen)
        whitequeen_label.bind("<ButtonRelease-1>", move_to_rankwhitequeen)
                
        whitebishop2_label = tk.Label(newpage, image=whitebishop, bg="#324A66")
        whitebishop2_label.place(x=758, y=590)
                
        whitebishop2_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop2_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop2_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
                
        whiteknight2_label = tk.Label(newpage, image=whiteknight, bg="#324A66")
        whiteknight2_label.place(x=823, y=590)  
        whiteknight2_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight2_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight2_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
                
        whiterook2_label = tk.Label(newpage, image=whiterook, bg="#324A66")
        whiterook2_label.place(x=888, y=590)  # h8
        whiterook2_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook2_label.bind("<B1-Motion>", dragwhiterook)
        whiterook2_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
                
        whiteking_label = tk.Label(newpage, image=whiteking, bg="#324A66")
        newpage.white_king = whiteking_label
        whiteking_label.place(x=693, y=590)  # e8
         
        whiteking_label.bind("<ButtonPress-1>", start_dragwhiteking)
        whiteking_label.bind("<B1-Motion>", dragwhiteking)
        whiteking_label.bind("<ButtonRelease-1>", move_to_rankwhiteking)       
        
        
        whitepawn_labels = {}
        
        for file_name, x in xcoords.items():
                    whitepawn_label = tk.Label(newpage, image=whitepawn, bg="#324A66")
                    whitepawn_label.place(x=x, y=ycoords["2"])
        
                    whitepawn_label.bind("<ButtonPress-1>", start_dragwhitepawn)
                    whitepawn_label.bind("<B1-Motion>", dragwhitepawn)
                    whitepawn_label.bind("<ButtonRelease-1>", move_to_rankwhitepawn)
        
                    whitepawn_labels[file_name] = whitepawn_label

        newpage.white_pawns = tuple(whitepawn_labels.values())
                    
                    
        newpage.white_pieces = newpage.white_pawns + (
                                whiterook_label,
                                whiteknight_label,
                                whitebishop_label,
                                whitequeen_label,
                                whiteking_label,
                                whitebishop2_label,
                                whiteknight2_label,
                                whiterook2_label,
                )
                   
                
        pawn_labels = {}
                    
        for file_name, x in xcoords.items(): # this loop places a pawn on on each file
                            pawn_label = tk.Label(newpage, image=bluepawn, bg="#324A66")
                            pawn_label.place(x=x, y=ycoords["7"])
                
                        
                
                            pawn_labels[file_name] = pawn_label

        whitepawn_label = {}
        newpage.white_pieces = tuple(whitepawn_labels.values()) + (
            whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
            whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label,
        )
        newpage.bluepawns = tuple(pawn_labels.values())
        newpage.blue_pieces = tuple(pawn_labels.values()) + (
            rook_label, knight_label, bluebishop_label, queen_label,
            king_label, bishop2_label, knight2_label, rook2_label,
        )
        newpage.piece_values = {}
        piece_groups = (
            ("pawn", newpage.white_pawns, newpage.bluepawns),
            ("rook", (whiterook_label, whiterook2_label), (rook_label, rook2_label)),
            ("knight", (whiteknight_label, whiteknight2_label), (knight_label, knight2_label)),
            ("bishop", (whitebishop_label, whitebishop2_label), (bluebishop_label, bishop2_label)),
            ("queen", (whitequeen_label,), (queen_label,)),
            ("king", (whiteking_label,), (king_label,)),
        )
        for piece_type, white_labels, black_labels in piece_groups:
            for piece_label in white_labels:
                newpage.piece_values[piece_label] = PIECE_VALUES[piece_type]
            for piece_label in black_labels:
                newpage.piece_values[piece_label] = -PIECE_VALUES[piece_type]
             
        
        newpage.piece_data = {
            **{piece: ("P",  PIECE_VALUES["pawn"]) for piece in newpage.white_pawns},
            **{piece: ("p", -PIECE_VALUES["pawn"]) for piece in newpage.bluepawns},

                whiterook_label:   ("R",  PIECE_VALUES["rook"]),
                whiterook2_label:  ("R",  PIECE_VALUES["rook"]),
                rook_label:        ("r", -PIECE_VALUES["rook"]),
                rook2_label:       ("r", -PIECE_VALUES["rook"]),

                whiteknight_label:  ("N",  PIECE_VALUES["knight"]),
                whiteknight2_label: ("N",  PIECE_VALUES["knight"]),
                knight_label:       ("n", -PIECE_VALUES["knight"]),
                knight2_label:      ("n", -PIECE_VALUES["knight"]),

                whitebishop_label:  ("B",  PIECE_VALUES["bishop"]),
                whitebishop2_label: ("B",  PIECE_VALUES["bishop"]),
                bluebishop_label:   ("b", -PIECE_VALUES["bishop"]),
                bishop2_label:      ("b", -PIECE_VALUES["bishop"]),

                whitequeen_label: ("Q",  PIECE_VALUES["queen"]),
                queen_label:      ("q", -PIECE_VALUES["queen"]),
                whiteking_label:  ("K",  PIECE_VALUES["king"]),
                king_label:       ("k", -PIECE_VALUES["king"]),
            }

        # the blue pieces get the same drag / snap bindings as Player v Player
        # (remove this block once the AI is the one playing blue)
      
     
        newpage.board = [
            [rook_label, knight_label, bluebishop_label, queen_label,
             king_label, bishop2_label, knight2_label, rook2_label],
            [pawn_labels[file_name] for file_name in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [whitepawn_labels[file_name] for file_name in "abcdefgh"],
            [whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
             whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label],

        ]
        counts = Counter(piece for row in newpage.board for piece in row if piece != None)
    # check / checkmate / stalemate setup is shared by Player v Player and Player v AI
    if b == "BattleMode":
                # these are my different pieces being binded to functions allowing them all to be draggable aswell as snap into positions on the chess board.
        chessboard_label = tk.Label(newpage, image=chessboard)
        chessboard_label.image = chessboard
        chessboard_label.pack()
        

        
    
        
       
               
        king_label = tk.Label(newpage, image=blueking, bg="#324A66")
        newpage.blue_king = king_label
        king_label.place(x=693, y=121)  # e8
        
       
                
        rook_label = tk.Label(newpage, image=bluerook, bg="#324A66")      
        rook_label.place(x=433, y=121)
            
        
        
        knight_label = tk.Label(newpage, image=blueknight, bg="#324A66")      
        knight_label.place(x=498, y=121)
                
       
        
        bluebishop_label = tk.Label(newpage, image=bluebishop, bg="#324A66")      
        bluebishop_label.place(x=563, y=121)
                            
        
        
        queen_label = tk.Label(newpage, image=bluequeen, bg="#324A66")
        queen_label.place(x=628, y=121)
        
        
        bishop2_label = tk.Label(newpage, image=bluebishop, bg="#324A66")
        bishop2_label.place(x=758, y=121)
        
        
        knight2_label = tk.Label(newpage, image=blueknight, bg="#324A66")
        knight2_label.place(x=823, y=121)  # g8
       
        
        rook2_label = tk.Label(newpage, image=bluerook, bg="#324A66")
        rook2_label.place(x=888, y=121)  # h8
        
        
        whiterook_label = tk.Label(newpage, image=whiterook, bg="#324A66")      
        whiterook_label.place(x=433, y=590)
                    
        whiterook_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook_label.bind("<B1-Motion>", dragwhiterook)
        whiterook_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
                
        whiteknight_label = tk.Label(newpage, image=whiteknight, bg="#324A66")      
        whiteknight_label.place(x=498, y=590)
                        
        whiteknight_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
                
        whitebishop_label = tk.Label(newpage, image=whitebishop, bg="#324A66")      
        whitebishop_label.place(x=563, y=590)
                                    
        whitebishop_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
                
        whitequeen_label = tk.Label(newpage, image=whitequeen, bg="#324A66")
        whitequeen_label.place(x=628, y=590)
        whitequeen_label.bind("<ButtonPress-1>", start_dragwhitequeen)
        whitequeen_label.bind("<B1-Motion>", dragwhitequeen)
        whitequeen_label.bind("<ButtonRelease-1>", move_to_rankwhitequeen)
                
        whitebishop2_label = tk.Label(newpage, image=whitebishop, bg="#324A66")
        whitebishop2_label.place(x=758, y=590)
                
        whitebishop2_label.bind("<ButtonPress-1>", start_dragwhitebishop)
        whitebishop2_label.bind("<B1-Motion>", drag_whitebishop)
        whitebishop2_label.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
                
        whiteknight2_label = tk.Label(newpage, image=whiteknight, bg="#324A66")
        whiteknight2_label.place(x=823, y=590)  
        whiteknight2_label.bind("<ButtonPress-1>", start_dragwhiteknight)
        whiteknight2_label.bind("<B1-Motion>", dragwhiteknight)
        whiteknight2_label.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
                
        whiterook2_label = tk.Label(newpage, image=whiterook, bg="#324A66")
        whiterook2_label.place(x=888, y=590)  # h8
        whiterook2_label.bind("<ButtonPress-1>", start_dragwhiterook)
        whiterook2_label.bind("<B1-Motion>", dragwhiterook)
        whiterook2_label.bind("<ButtonRelease-1>", move_to_rankwhiterook)
                
        whiteking_label = tk.Label(newpage, image=whiteking, bg="#324A66")
        newpage.white_king = whiteking_label
        whiteking_label.place(x=693, y=590)  # e8
         
        whiteking_label.bind("<ButtonPress-1>", start_dragwhiteking)
        whiteking_label.bind("<B1-Motion>", dragwhiteking)
        whiteking_label.bind("<ButtonRelease-1>", move_to_rankwhiteking)       
        
        
        whitepawn_labels = {}
        
        for file_name, x in xcoords.items():
                    whitepawn_label = tk.Label(newpage, image=whitepawn, bg="#324A66")
                    whitepawn_label.place(x=x, y=ycoords["2"])
        
                    whitepawn_label.bind("<ButtonPress-1>", start_dragwhitepawn)
                    whitepawn_label.bind("<B1-Motion>", dragwhitepawn)
                    whitepawn_label.bind("<ButtonRelease-1>", move_to_rankwhitepawn)
        
                    whitepawn_labels[file_name] = whitepawn_label

        newpage.white_pawns = tuple(whitepawn_labels.values())
                    
                    
        newpage.white_pieces = newpage.white_pawns + (
                                whiterook_label,
                                whiteknight_label,
                                whitebishop_label,
                                whitequeen_label,
                                whiteking_label,
                                whitebishop2_label,
                                whiteknight2_label,
                                whiterook2_label,
                )
                   
                
        pawn_labels = {}
                    
        for file_name, x in xcoords.items(): # this loop places a pawn on on each file
                            pawn_label = tk.Label(newpage, image=bluepawn, bg="#324A66")
                            pawn_label.place(x=x, y=ycoords["7"])
                
                        
                
                            pawn_labels[file_name] = pawn_label

        whitepawn_label = {}
        newpage.white_pieces = tuple(whitepawn_labels.values()) + (
            whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
            whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label,
        )
        newpage.bluepawns = tuple(pawn_labels.values())
        newpage.blue_pieces = tuple(pawn_labels.values()) + (
            rook_label, knight_label, bluebishop_label, queen_label,
            king_label, bishop2_label, knight2_label, rook2_label,
        )
        newpage.piece_values = {}
        piece_groups = (
            ("pawn", newpage.white_pawns, newpage.bluepawns),
            ("rook", (whiterook_label, whiterook2_label), (rook_label, rook2_label)),
            ("knight", (whiteknight_label, whiteknight2_label), (knight_label, knight2_label)),
            ("bishop", (whitebishop_label, whitebishop2_label), (bluebishop_label, bishop2_label)),
            ("queen", (whitequeen_label,), (queen_label,)),
            ("king", (whiteking_label,), (king_label,)),
        )
        for piece_type, white_labels, black_labels in piece_groups:
            for piece_label in white_labels:
                newpage.piece_values[piece_label] = PIECE_VALUES[piece_type]
            for piece_label in black_labels:
                newpage.piece_values[piece_label] = -PIECE_VALUES[piece_type]
             
        
        newpage.piece_data = {
            **{piece: ("P",  PIECE_VALUES["pawn"]) for piece in newpage.white_pawns},
            **{piece: ("p", -PIECE_VALUES["pawn"]) for piece in newpage.bluepawns},

                whiterook_label:   ("R",  PIECE_VALUES["rook"]),
                whiterook2_label:  ("R",  PIECE_VALUES["rook"]),
                rook_label:        ("r", -PIECE_VALUES["rook"]),
                rook2_label:       ("r", -PIECE_VALUES["rook"]),

                whiteknight_label:  ("N",  PIECE_VALUES["knight"]),
                whiteknight2_label: ("N",  PIECE_VALUES["knight"]),
                knight_label:       ("n", -PIECE_VALUES["knight"]),
                knight2_label:      ("n", -PIECE_VALUES["knight"]),

                whitebishop_label:  ("B",  PIECE_VALUES["bishop"]),
                whitebishop2_label: ("B",  PIECE_VALUES["bishop"]),
                bluebishop_label:   ("b", -PIECE_VALUES["bishop"]),
                bishop2_label:      ("b", -PIECE_VALUES["bishop"]),

                whitequeen_label: ("Q",  PIECE_VALUES["queen"]),
                queen_label:      ("q", -PIECE_VALUES["queen"]),
                whiteking_label:  ("K",  PIECE_VALUES["king"]),
                king_label:       ("k", -PIECE_VALUES["king"]),
            }

        # the blue pieces get the same drag / snap bindings as Player v Player
        # (remove this block once the AI is the one playing blue)
      
     
        newpage.board = [
            [rook_label, knight_label, bluebishop_label, queen_label,
             king_label, bishop2_label, knight2_label, rook2_label],
            [pawn_labels[file_name] for file_name in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [whitepawn_labels[file_name] for file_name in "abcdefgh"],
            [whiterook_label, whiteknight_label, whitebishop_label, whitequeen_label,
             whiteking_label, whitebishop2_label, whiteknight2_label, whiterook2_label],

        ]
    if b in ("Player v Player", "Player v AI", "BattleMode"):
        newpage.checklabel = tk.Label(newpage, text="           CHECK!", font=("Consolas", 48, "bold"), fg="black", bg="#324A66")     
        checklabel = newpage.checklabel
        pass  
        def update_overlay_custom (board, grouped_rules):
            
              rows = 8
              cols = 8
              global overlay
              overlay =  [[None for _ in range(cols)] for _ in range(rows)]
              newpage.overlay = overlay
              newpage.blue_in_check = False
              newpage.white_in_check = False
              checklabel.place_forget()
              for r in range(rows):
                for c in range(cols):
                        piece = board[r][c]
        
                        if piece  is None:
                              continue
                        for piece_group, (marker, mode) in grouped_rules.items():
                            if piece in piece_group:
                                target_king = king_label if marker == 'X' else whiteking_label
                                rookdirections = []
                                if mode in ('both', 'row'):
                                    rookdirections.extend(((0, 1), (0, -1)))
                                if mode in ('both', 'col'):
                                    rookdirections.extend(((-1, 0), (1, 0)))
                                for dr, dc in rookdirections:
                                    nr, nc = r + dr, c + dc
                                    while 0 <= nr < rows and 0 <= nc < cols:
                                        overlay[nr][nc] = marker
                                        if board[nr][nc] is target_king:
                                            if marker == 'X':
                                                newpage.blue_in_check = True
                                            else:
                                                newpage.white_in_check = True
                                            checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)
                                            break
                                        if board[nr][nc] is not None:
                                            break
        
                                        nr += dr
                                        nc += dc
                                    newpage.board_item = board[r][c]
                                if mode == "knight":
                                    if piece is None:
                                        continue
        
                                    knightdirections = []
                                    knightdirections.extend(((1, 2), (-1, 2)))
                                    knightdirections.extend(((-2, 1), (-2, -1)))
                                    knightdirections.extend(((2, 1), (2, -1)))
                                    knightdirections.extend(((-1, -2), (1, -2)))
        
                                    for dr, dc in knightdirections:
                                        nr = r + dr
                                        nc = c + dc
                                        if 0 <= nr < rows and 0 <= nc < cols:
                                            overlay[nr][nc] = marker
                                            if board[nr][nc] is target_king:
                                                if marker == 'X':
                                                    newpage.blue_in_check = True
                                                else:
                                                    newpage.white_in_check = True
                                                checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)
        
                                            if board[nr][nc] is not None:
                                                nr = r + dr
                                                nc = c + dc
                                                newpage.board_item = board[r][c]
        
                                if mode == "bishop":
                                                    bishopdirections = []
                                                    bishopdirections.extend(((1, 1), (1, -1)))
                                                    bishopdirections.extend(((-1, 1), (-1, -1)))
        
                                                    for dr, dc in bishopdirections:
                                                        nr, nc = r + dr, c + dc
                                                        while 0 <= nr < rows and 0 <= nc < cols:
                                                            overlay[nr][nc] = marker
                                                            if board[nr][nc] is target_king:
                                                                if marker == 'X':
                                                                    newpage.blue_in_check = True
                                                                else:
                                                                    newpage.white_in_check = True
                                                                checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)
                                                                break
                                                            if board[nr][nc] is not None:
                                                                break
        
                                                            nr += dr
                                                            nc += dc
                                                        newpage.board_item = board[r][c]     
                                if mode == "queen":
                                                    queendirections = []
                                                    queendirections = (
                                                    (1, 1), (1, -1), (-1, 1), (-1, -1),
                                                    (0, 1), (0, -1), (-1, 0), (1, 0),
                                                    )
                                                    for dr, dc in queendirections:
                                                        nr, nc = r + dr, c + dc
                                                        while 0 <= nr < rows and 0 <= nc < cols:
                                                            overlay[nr][nc] = marker
                                                            if board[nr][nc] is target_king:
                                                                if marker == 'X':
                                                                    newpage.blue_in_check = True
                                                                else:
                                                                    newpage.white_in_check = True
                                                                checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)
                                                                break

                                                            if board[nr][nc] is not None:
                                                                break
                                
                                                            nr += dr
                                                            nc += dc
                                                            newpage.board_item = board[r][c]

                                if mode == "king":
                                    kingdirections = (
                                        (1, 1), (1, -1), (-1, 1), (-1, -1),
                                        (0, 1), (0, -1), (-1, 0), (1, 0),
                                    )
                                    for dr, dc in kingdirections:
                                        nr, nc = r + dr, c + dc
                                        if 0 <= nr < rows and 0 <= nc < cols:
                                            overlay[nr][nc] = marker
                                            if board[nr][nc] is target_king:
                                                if marker == 'X':
                                                    newpage.blue_in_check = True
                                                else:
                                                    newpage.white_in_check = True
                                                checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)
                                if mode == "pawn":
                                    pawndirections = ((-1, -1), (-1, 1)) if marker == 'X' else ((1, -1), (1, 1))
                                    for dr, dc in pawndirections:
                                        nr, nc = r + dr, c + dc
                                        if 0 <= nr < rows and 0 <= nc < cols:
                                            overlay[nr][nc] = marker
                                            if board[nr][nc] is target_king:
                                                if marker == 'X':
                                                    newpage.blue_in_check = True
                                                else:
                                                    newpage.white_in_check = True
                                                checklabel.place(x=(1000 - 1300) // 2, y=10, width=1300)

        grouped_rules = {
        (whiterook2_label, whiterook_label, whiterook_label2): ('X', 'both'),
        (whiteknight2_label, whiteknight_label, whiteknight_label2): ('X', 'knight'),
        (whitebishop2_label, whitebishop_label, whitebishop_label2 ): ('X', 'bishop'),
        (whitequeen_label, whitequeen_label2): ('X', 'queen'),
        (whiteking_label,):  ('X', 'king'),
        tuple(whitepawn_labels.values()): ('X', 'pawn'),
        (rook_label, rook2_label): ('O', 'both'),
        (knight_label, knight2_label): ('O', 'knight'),
        (bluebishop_label, bishop2_label): ('O', 'bishop'),
        (queen_label,): ('O', 'queen'),
        (king_label,): ('O', 'king'),
        tuple(pawn_labels.values()): ('O', 'pawn')
        }
        newpage.grouped_rules = grouped_rules
        newpage.update_overlay_blocked = update_overlay_custom
        update_overlay_custom(newpage.board, grouped_rules)    # builds the starting overlay
        newpage.after(250, lambda: poll_game_end(newpage)) 
            # watches for checkmate / stalemate
        if b in ("Player v AI", "BattleMode"):
            newpage.ai_thinking = False
            newpage.ai_started_for_move = None
            newpage.after(200, lambda: poll_ai_turn(newpage))


def checkmobility(board,white_moves, black_moves, overlay):
 
    unsafe_for_white = set()
    unsafe_for_black = set()
    rows = 8
    cols = 8
    # Squares attacked by black ('O')
    for r in range(rows):
        for c in range(cols):
            if overlay[r][c] == 'O':
                unsafe_for_white.add((r, c))

    # Squares attacked by white ('X')
    for r in range(rows):
        for c in range(cols):
            if overlay[r][c] == 'X':
                unsafe_for_black.add((r, c))

    # Calculate safe white mobility
    whitescore = sum(
        MOBILITY_WEIGHTS[board[fr][fc]]
        for (fr, fc), (tr, tc) in white_moves
        if (tr, tc) not in unsafe_for_white
    )

    
    blackscore = sum(
        MOBILITY_WEIGHTS[board[fr][fc].upper()]
        for (fr, fc), (tr, tc) in black_moves
        if (tr, tc) not in unsafe_for_black
    )
    return whitescore - blackscore
    
  
    





   
    





PIECE_TYPE_VALUES = {                     
    chess.PAWN: PIECE_VALUES["pawn"],
    chess.KNIGHT: PIECE_VALUES["knight"],
    chess.BISHOP: PIECE_VALUES["bishop"],
    chess.ROOK: PIECE_VALUES["rook"],
    chess.QUEEN: PIECE_VALUES["queen"],
    chess.KING: PIECE_VALUES["king"],
}
MATE_SCORE = 100000



def capture_gain(board, move):
    
    if not board.is_capture(move):
        return 0
    if board.is_en_passant(move):
        victim_value = PIECE_VALUES["pawn"]
    else:
        victim_value = PIECE_TYPE_VALUES[board.piece_at(move.to_square).piece_type]
    attacker_value = PIECE_TYPE_VALUES[board.piece_at(move.from_square).piece_type]
    board.push(move)
    recapture = board.is_attacked_by(board.turn, move.to_square)   # board.turn is now the victim's side
    board.pop()
    return victim_value - (attacker_value if recapture else 0)


def side_moves(board, colour):
   
    probe = board.copy(stack=False)
    probe.turn = colour
    probe.ep_square = None
    return probe, list(probe.pseudo_legal_moves)


def best_capture_gain(probe, moves):
    best = 0
    for move in moves:
        if probe.is_capture(move):
            best = max(best, capture_gain(probe, move))
    return best


def move_net_value(board, move):

    won = 0
    if board.is_en_passant(move):
        won = PIECE_VALUES["pawn"]
    elif board.is_capture(move):
        won = PIECE_TYPE_VALUES[board.piece_at(move.to_square).piece_type]
    if move.promotion:
        won += PIECE_TYPE_VALUES[move.promotion] - PIECE_VALUES["pawn"]

    board.push(move)
    if board.is_checkmate():
        board.pop()
        return MATE_SCORE
    risk = 0
    for reply in list(board.legal_moves):
        risk = max(risk, capture_gain(board, reply))
        board.push(reply)
        mated = board.is_checkmate()
        board.pop()
        if mated:
            risk = MATE_SCORE
            break
    board.pop()
    return won - risk


def pick_safe_move(board, candidates, visits):
    
    scored = {m: move_net_value(board, m) for m in candidates}
    best_net = max(scored.values())
    safest = [m for m in scored if scored[m] == best_net]
    return max(safest, key=lambda m: (visits.get(m, 0), random.random()))



def checkmobility(board, white_moves, black_moves):
   
    whitescore = sum(
        MOBILITY_WEIGHTS[board.piece_at(m.from_square).symbol().upper()]
        for m in white_moves
        if not board.is_attacked_by(chess.BLACK, m.to_square)
    )
    blackscore = sum(
        MOBILITY_WEIGHTS[board.piece_at(m.from_square).symbol().upper()]
        for m in black_moves
        if not board.is_attacked_by(chess.WHITE, m.to_square)
    )
    return whitescore - blackscore


def evaluate_board(board):
    
    if board.is_checkmate():
        return -1.0 if board.turn == chess.WHITE else 1.0

    if board.is_stalemate() or board.is_insufficient_material():
        return 0.0

    if move_count < 64:
         piece_values = {
            chess.PAWN: 0.82,
            chess.KNIGHT: 3.37,
            chess.BISHOP: 3.65,
            chess.ROOK: 4.77,
            chess.QUEEN: 10.25,
            chess.KING: 0
        }
    else:
          piece_values = {
            chess.PAWN: 0.94,
            chess.KNIGHT: 2.81,
            chess.BISHOP: 2.97,
            chess.ROOK: 5.12,
            chess.QUEEN: 9.36,
            chess.KING: 0
        }
        
    
    def knight_pst(square):
     if move_count <= 64: 
        if square == chess.A8: return -1.67
        if square == chess.B8: return -0.89
        if square == chess.C8: return -0.34
        if square == chess.D8: return -0.49
        if square == chess.E8: return 0.61
        if square == chess.F8: return -0.97
        if square == chess.G8: return -0.15
        if square == chess.H8: return -1.07

        if square == chess.A7: return -0.73
        if square == chess.B7: return -0.41
        if square == chess.C7: return 0.72
        if square == chess.D7: return 0.36
        if square == chess.E7: return 0.23
        if square == chess.F7: return 0.62
        if square == chess.G7: return 0.07
        if square == chess.H7: return -0.17
    
        if square == chess.A6: return -0.47
        if square == chess.B6: return 0.60
        if square == chess.C6: return 0.37
        if square == chess.D6: return 0.65
        if square == chess.E6: return 0.84
        if square == chess.F6: return 1.29
        if square == chess.G6: return 0.73
        if square == chess.H6: return 0.44

        if square == chess.A5: return -0.09
        if square == chess.B5: return 0.17
        if square == chess.C5: return 0.19
        if square == chess.D5: return 0.53
        if square == chess.E5: return 0.37
        if square == chess.F5: return 0.69
        if square == chess.G5: return 0.18
        if square == chess.H5: return 0.22

        if square == chess.A4: return -0.13
        if square == chess.B4: return 0.04
        if square == chess.C4: return 0.16
        if square == chess.D4: return 0.13
        if square == chess.E4: return 0.28
        if square == chess.F4: return 0.19
        if square == chess.G4: return 0.21
        if square == chess.H4: return -0.08

        if square == chess.A3: return -0.23
        if square == chess.B3: return -0.09
        if square == chess.C3: return 0.12
        if square == chess.D3: return 0.10
        if square == chess.E3: return 0.19
        if square == chess.F3: return 0.17
        if square == chess.G3: return 0.25
        if square == chess.H3: return -0.16

        if square == chess.A2: return -0.29
        if square == chess.B2: return -0.53
        if square == chess.C2: return -0.12
        if square == chess.D2: return -0.03
        if square == chess.E2: return -0.01
        if square == chess.F2: return 0.18
        if square == chess.G2: return -0.14
        if square == chess.H2: return -0.19

        if square == chess.A1: return -1.05
        if square == chess.B1: return -0.21
        if square == chess.C1: return -0.58
        if square == chess.D1: return -0.33
        if square == chess.E1: return -0.17
        if square == chess.F1: return -0.28
        if square == chess.G1: return -0.19
        if square == chess.H1: return -0.23 
     if move_count > 64:
        if square == chess.A8: return -0.58
        if square == chess.B8: return -0.38
        if square == chess.C8: return -0.13
        if square == chess.D8: return -0.28
        if square == chess.E8: return -0.31
        if square == chess.F8: return -0.27
        if square == chess.G8: return -0.63
        if square == chess.H8: return -0.99

        if square == chess.A7: return -0.25
        if square == chess.B7: return -0.08
        if square == chess.C7: return -0.25
        if square == chess.D7: return -0.02
        if square == chess.E7: return -0.09
        if square == chess.F7: return -0.25
        if square == chess.G7: return -0.24
        if square == chess.H7: return -0.52

        if square == chess.A6: return -0.24
        if square == chess.B6: return -0.20
        if square == chess.C6: return 0.10
        if square == chess.D6: return 0.09
        if square == chess.E6: return -0.01
        if square == chess.F6: return -0.09
        if square == chess.G6: return -0.19
        if square == chess.H6: return -0.41

        if square == chess.A5: return -0.17
        if square == chess.B5: return 0.03
        if square == chess.C5: return 0.22
        if square == chess.D5: return 0.22
        if square == chess.E5: return 0.22
        if square == chess.F5: return 0.11
        if square == chess.G5: return 0.08
        if square == chess.H5: return -0.18

        if square == chess.A4: return -0.18
        if square == chess.B4: return -0.06
        if square == chess.C4: return 0.16
        if square == chess.D4: return 0.25
        if square == chess.E4: return 0.16
        if square == chess.F4: return 0.17
        if square == chess.G4: return 0.04
        if square == chess.H4: return -0.18

        if square == chess.A3: return -0.23
        if square == chess.B3: return -0.03
        if square == chess.C3: return -0.01
        if square == chess.D3: return 0.15
        if square == chess.E3: return 0.10
        if square == chess.F3: return -0.03
        if square == chess.G3: return -0.20
        if square == chess.H3: return -0.22

        if square == chess.A2: return -0.42
        if square == chess.B2: return -0.20
        if square == chess.C2: return -0.10
        if square == chess.D2: return -0.05
        if square == chess.E2: return -0.02
        if square == chess.F2: return -0.20
        if square == chess.G2: return -0.23
        if square == chess.H2: return -0.44

        if square == chess.A1: return -0.29
        if square == chess.B1: return -0.51
        if square == chess.C1: return -0.23
        if square == chess.D1: return -0.15
        if square == chess.E1: return -0.22
        if square == chess.F1: return -0.18
        if square == chess.G1: return -0.50
        if square == chess.H1: return -0.64 
       
    def king_pst(square):
     if move_count <= 64:
        if square == chess.A8: return -0.65
        if square == chess.B8: return 0.23
        if square == chess.C8: return 0.16
        if square == chess.D8: return -0.15
        if square == chess.E8: return -0.56
        if square == chess.F8: return -0.34
        if square == chess.G8: return 0.02
        if square == chess.H8: return 0.13

        if square == chess.A7: return 0.29
        if square == chess.B7: return -0.01
        if square == chess.C7: return -0.20
        if square == chess.D7: return -0.07
        if square == chess.E7: return -0.08
        if square == chess.F7: return -0.04
        if square == chess.G7: return -0.38
        if square == chess.H7: return -0.29

        if square == chess.A6: return -0.09
        if square == chess.B6: return 0.24
        if square == chess.C6: return 0.02
        if square == chess.D6: return -0.16
        if square == chess.E6: return -0.20
        if square == chess.F6: return 0.06
        if square == chess.G6: return 0.22
        if square == chess.H6: return -0.22

        if square == chess.A5: return -0.17
        if square == chess.B5: return -0.20
        if square == chess.C5: return -0.12
        if square == chess.D5: return -0.27
        if square == chess.E5: return -0.30
        if square == chess.F5: return -0.25
        if square == chess.G5: return -0.14
        if square == chess.H5: return -0.36

        if square == chess.A4: return -0.49
        if square == chess.B4: return -0.01
        if square == chess.C4: return -0.27
        if square == chess.D4: return -0.39
        if square == chess.E4: return -0.46
        if square == chess.F4: return -0.44
        if square == chess.G4: return -0.33
        if square == chess.H4: return -0.51

        if square == chess.A3: return -0.14
        if square == chess.B3: return -0.14
        if square == chess.C3: return -0.22
        if square == chess.D3: return -0.46
        if square == chess.E3: return -0.44
        if square == chess.F3: return -0.30
        if square == chess.G3: return -0.15
        if square == chess.H3: return -0.27

        if square == chess.A2: return 0.01
        if square == chess.B2: return 0.07
        if square == chess.C2: return -0.08
        if square == chess.D2: return -0.64
        if square == chess.E2: return -0.43
        if square == chess.F2: return -0.16
        if square == chess.G2: return 0.09
        if square == chess.H2: return 0.08

        if square == chess.A1: return -0.15
        if square == chess.B1: return 0.36
        if square == chess.C1: return 0.12
        if square == chess.D1: return -0.54
        if square == chess.E1: return 0.08
        if square == chess.F1: return -0.28
        if square == chess.G1: return 0.24
        if square == chess.H1: return 0.14

     if move_count > 64:
        if square == chess.A8: return -0.74
        if square == chess.B8: return -0.35
        if square == chess.C8: return -0.18
        if square == chess.D8: return -0.18
        if square == chess.E8: return -0.11
        if square == chess.F8: return 0.15
        if square == chess.G8: return 0.04
        if square == chess.H8: return -0.17

        if square == chess.A7: return -0.12
        if square == chess.B7: return 0.17
        if square == chess.C7: return 0.14
        if square == chess.D7: return 0.17
        if square == chess.E7: return 0.17
        if square == chess.F7: return 0.38
        if square == chess.G7: return 0.23
        if square == chess.H7: return 0.11

        if square == chess.A6: return 0.10
        if square == chess.B6: return 0.17
        if square == chess.C6: return 0.23
        if square == chess.D6: return 0.15
        if square == chess.E6: return 0.20
        if square == chess.F6: return 0.45
        if square == chess.G6: return 0.44
        if square == chess.H6: return 0.13

        if square == chess.A5: return -0.08
        if square == chess.B5: return 0.22
        if square == chess.C5: return 0.24
        if square == chess.D5: return 0.27
        if square == chess.E5: return 0.26
        if square == chess.F5: return 0.33
        if square == chess.G5: return 0.26
        if square == chess.H5: return 0.03

        if square == chess.A4: return -0.18
        if square == chess.B4: return -0.04
        if square == chess.C4: return 0.21
        if square == chess.D4: return 0.24
        if square == chess.E4: return 0.27
        if square == chess.F4: return 0.23
        if square == chess.G4: return 0.09
        if square == chess.H4: return -0.11

        if square == chess.A3: return -0.19
        if square == chess.B3: return -0.03
        if square == chess.C3: return 0.11
        if square == chess.D3: return 0.21
        if square == chess.E3: return 0.23
        if square == chess.F3: return 0.16
        if square == chess.G3: return 0.07
        if square == chess.H3: return -0.09

        if square == chess.A2: return -0.27
        if square == chess.B2: return -0.11
        if square == chess.C2: return 0.04
        if square == chess.D2: return 0.13
        if square == chess.E2: return 0.14
        if square == chess.F2: return 0.04
        if square == chess.G2: return -0.05
        if square == chess.H2: return -0.17

        if square == chess.A1: return -0.53
        if square == chess.B1: return -0.34
        if square == chess.C1: return -0.21
        if square == chess.D1: return -0.11
        if square == chess.E1: return -0.28
        if square == chess.F1: return -0.14
        if square == chess.G1: return -0.24
        if square == chess.H1: return -0.43

    material = 0
    pstknight = 0
    pstking = 0
    for piece_type, value in piece_values.items():
        
            if piece_type is (chess.KNIGHT):
                 for square in board.pieces(chess.KNIGHT, chess.WHITE):
                     pstknight += knight_pst(square)
                 for square in board.pieces(chess.KNIGHT, chess.BLACK):
                      pstknight -= knight_pst(chess.square_mirror(square))
    for piece_type, value in piece_values.items():
            
                if piece_type is (chess.KING):
                     for square in board.pieces(chess.KNIGHT, chess.WHITE):
                         pstking += king_pst(square)
                     for square in board.pieces(chess.KNIGHT, chess.BLACK):
                          pstking -= king_pst(chess.square_mirror(square))
      
         
    for piece_type, value in piece_values.items():
        material += (len(board.pieces(piece_type, chess.WHITE)) * value) + pstknight + pstking
        material -= (len(board.pieces(piece_type, chess.BLACK)) * value) + pstknight + pstking

   

    
    king_safety = 0
    if move_count < 35:
      for square in board.pieces(chess.KING, chess.BLACK):
        king_safety += 0.8 if square in (chess.A7, chess.B7,chess.C7, chess.D7,chess.E7, chess.F7,chess.G7,chess.H7) else 0
   
    king_attack = 0
    if move_count > 70:
            for square in board.pieces(chess.ROOK, chess.WHITE):
                king_attack += 0.8 if square in (chess.A7, chess.B7,chess.C7, chess.D7,chess.E7, chess.F7,chess.G7,chess.H7) else 0
              
            for square in board.pieces(chess.ROOK, chess.BLACK):
                king_attack -= 0.8 if square in (chess.A2, chess.B2,chess.C2, chess.D2,chess.E2, chess.F2,chess.G2,chess.H2) else 0
    

    centre_control = 0
    centre_squares = [chess.D4, chess.D5, chess.E4, chess.E5]
    for square in centre_squares:
        centre_control += len(board.attackers(chess.WHITE, square)) - len(board.attackers(chess.BLACK, square))
        occupant = board.piece_at(square)
        if occupant is not None and occupant.piece_type == chess.PAWN:
            centre_control += 1 if occupant.color == chess.WHITE else -1

    # safe mobility, and pieces that can be won for free (hanging / badly defended pieces)
    white_probe, white_move_list = side_moves(board, chess.WHITE)
    black_probe, black_move_list = side_moves(board, chess.BLACK)
    safetyscore = checkmobility(board, white_move_list, black_move_list)
    white_threat = best_capture_gain(white_probe, white_move_list) / PIECE_VALUES["pawn"]
    black_threat = best_capture_gain(black_probe, black_move_list) / PIECE_VALUES["pawn"]
    if board.turn == chess.WHITE:        # the side to move can cash in its threat immediately
        movesafety = white_threat - 0.5 * black_threat
    else:
        movesafety = 0.5 * white_threat - black_threat
    score = 0
    score += material + king_safety + centre_control * 0.1 + safetyscore * 0.03 + movesafety + king_attack 
    
    return math.tanh(score/ 4.0)
   

   
     

     

class MCTSNode:
    def __init__(self, board, parent=None, move=None):
        
        self.board = board
        self.parent = parent
        self.move = move
        self.children = []
        
        self.untried_moves = [m for m in board.legal_moves if m.promotion in (None, chess.QUEEN)]
        self.visits = 0
        self.value = 0.0

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def best_child(self, exploration_weight=1.41):
        # Child values are stored from the child player's perspective.
        choices = []
        for child in self.children:
            exploit = -child.value / child.visits
            explore = exploration_weight * math.sqrt(math.log(self.visits) / child.visits)
            choices.append(exploit + explore)
        return self.children[choices.index(max(choices))]
def mcts_search1(event=None):  
    global difficulty
    
    

    choice = difficultyentry.get()
    choice = choice.strip().lower()
    if  choice == "easy":
        difficulty = 100
        difficultyentry.destroy()
        difficultylevel.destroy()
       
        
    elif  choice == "medium":
        difficulty = 1000
        difficultyentry.destroy()
        difficultylevel.destroy()
        
        
    elif  choice == "hard":
        difficulty = 10000
        difficultyentry.destroy()
        difficultylevel.destroy()
        
    
    else:
        difficulty = 100
        

       

difficultychoice = tk.StringVar()

difficultyentry = tk.Entry(window, textvariable=difficultychoice,  width = 70)
difficulty
difficultyentry.place(x=880, y=320)

difficultylevel = tk.Label(window, text = "Choose your difficulty: Easy, Medium or Hard", bg = "#324A66")
difficultylevel.place(x=880, y =300)



def mcts_search(root_board, iterations=None):
    global difficulty
    
    
    if iterations == None:
        iterations = difficulty
    root = MCTSNode(root_board)
    if not root.untried_moves:
        return None

    for _ in range(iterations):
        node = root

        # A. SELECTION: Traverse down the tree using UCT
        while node.is_fully_expanded() and node.children:
            node = node.best_child()

        # B. EXPANSION: Add a new child node for an untried move
        if node.untried_moves and not node.board.is_game_over():
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)
            next_board = node.board.copy()
            next_board.push(move)

            child_node = MCTSNode(next_board, parent=node, move=move)
            node.children.append(child_node)
            node = child_node

        # C. EVALUATION (from the point of view of the side to move at `node`)
        reward = evaluate_board(node.board)
        if node.board.turn == chess.BLACK:
            reward = -reward

        # D. BACKPROPAGATION: Update stats back up to the root
        while node is not None:
            node.visits += 1
            node.value += reward
            reward = -reward  # Flip perspective at each ply
            node = node.parent

    # Final choice: among the moves that don't hang anything (and mate/win material if possible),
    # take the one MCTS visited most.
    visits = {child.move: child.visits for child in root.children}
    candidates = [m for m in root_board.legal_moves if m.promotion in (None, chess.QUEEN)]
    return pick_safe_move(root_board, candidates, visits)


enterbutton = tk.Button(window, text="Enter", command=mcts_search1).place(x=880, y=350)

def run_ai_search(board_window, position, move_number):
    try:
        best_move = mcts_search(position, iterations=difficulty)
        
        if best_move is None:   # an empty search must never leave the AI stuck
            legal = [m for m in position.legal_moves if m.promotion in (None, chess.QUEEN)]
            best_move = random.choice(legal) if legal else None
        board_window.after(0, finish_ai_move, board_window, best_move, move_number)
    except Exception as exc:
        traceback.print_exc()
        legal = [m for m in position.legal_moves if m.promotion in (None, chess.QUEEN)]
        if legal:
            board_window.after(0, finish_ai_move, board_window, random.choice(legal), move_number)
        else:
            board_window.after(0, ai_search_failed, board_window, move_number, str(exc))
         



def board_for_mcts(board_window):
   
    board = chess.Board(None)
    for row in range(8):
        for col in range(8):
            identity = piece_identity(board_window.board[row][col])
            if identity is None:
                continue
            colour, kind = identity
            piece = chess.Piece.from_symbol(kind if colour == "w" else kind.lower())
            board.set_piece_at(chess.square(col, 7 - row), piece)

    board.turn = chess.BLACK
    rights = 0
    if can_castle(board_window, "w", 6):
        rights |= chess.BB_H1
    if can_castle(board_window, "w", 2):
        rights |= chess.BB_A1
    if can_castle(board_window, "b", 6):
        rights |= chess.BB_H8
    if can_castle(board_window, "b", 2):
        rights |= chess.BB_A8
    board.castling_rights = rights

    snap, ep_square = snapshot_board(board_window)
    if ep_square is not None:
        row, col = ep_square
        board.ep_square = chess.square(col, 7 - row)
    return board


def poll_ai_turn(board_window):
    
    try:
        if not board_window.winfo_exists() or getattr(board_window, "game_over", False):
            return
        if move_count % 2 == 1 and not getattr(board_window, "ai_thinking", False):
            if getattr(board_window, "ai_started_for_move", None) != move_count:
                board_window.ai_started_for_move = move_count
                board_window.ai_thinking = True
                position = board_for_mcts(board_window)
                worker = threading.Thread(
                    target=run_ai_search,
                    args=(board_window, position, move_count),
                    daemon=True,
                )
                worker.start()
        board_window.after(200, lambda: poll_ai_turn(board_window))
    except tk.TclError:
        return




def ai_search_failed(board_window, move_number, message):
    if not getattr(board_window, "game_over", False):
        board_window.ai_thinking = False
        board_window.ai_started_for_move = None
        print("AI search failed:", message)


def finish_ai_move(board_window, move, move_number):
    
    if not getattr(board_window, "winfo_exists", lambda: False)():
        return
    if move_count != move_number or move is None:
        board_window.ai_thinking = False
        return

    row_from, col_from = 7 - chess.square_rank(move.from_square), chess.square_file(move.from_square)
    row_to, col_to = 7 - chess.square_rank(move.to_square), chess.square_file(move.to_square)
    piece_widget = board_window.board[row_from][col_from]
    if piece_widget is None:
        board_window.ai_thinking = False
        board_window.ai_started_for_move = None
        return

    captured = board_window.board[row_to][col_to]
    if piece_identity(piece_widget) == ("b", "P") and col_from != col_to and captured is None:
        captured = board_window.board[row_from][col_to]  # en passant
        board_window.board[row_from][col_to] = None
    if captured is not None:
        captured.destroy()

    board_window.board[row_from][col_from] = None
    board_window.board[row_to][col_to] = piece_widget

    # Move the rook alongside a castling king.
    if piece_identity(piece_widget) == ("b", "K") and row_from == row_to == 0 and abs(col_to - col_from) == 2:
        rook_from, rook_to = (7, 5) if col_to == 6 else (0, 3)
        rook_widget = board_window.board[0][rook_from]
        board_window.board[0][rook_from] = None
        board_window.board[0][rook_to] = rook_widget
        rook_widget.place(x=xcoords["abcdefgh"[rook_to]], y=ycoords["8"])

    # Promote a black pawn to a queen, matching the MCTS default promotion.
    if move.promotion is not None:
        promoted_kind = chess.piece_symbol(move.promotion).upper()
        promoted_image = {"Q": bluequeen, "R": bluerook, "B": bluebishop, "N": blueknight}[promoted_kind]
        piece_widget.configure(image=promoted_image)
        piece_widget.image = promoted_image
        update_promoted_piece_rules(board_window, piece_widget)

    piece_widget.place(x=xcoords["abcdefgh"[col_to]], y=ycoords[str(8 - row_to)])

    # Advance the original turn counter and record moved kings/rooks for castling rights.
    move_count_increment_for_ai(move, move_number)
    try:
        board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
    finally:
        board_window.ai_thinking = False
        board_window.after(100, lambda: poll_ai_turn(board_window))


def update_promoted_piece_rules(board_window, widget):
    
    updated = {}
    pawn_group = None
    queen_group = None
    for group, rule in board_window.grouped_rules.items():
        marker, kind = rule
        if widget in group and kind == "pawn":
            pawn_group = group
        elif marker == "O" and kind == "queen":
            queen_group = group
        else:
            updated[group] = rule

    if pawn_group is not None:
        remaining_pawns = tuple(piece for piece in pawn_group if piece is not widget)
        if remaining_pawns:
            updated[remaining_pawns] = ("O", "pawn")
        updated[tuple((queen_group or ()) + (widget,))] = ("O", "queen")
    else:
        for group, rule in board_window.grouped_rules.items():
            updated.setdefault(group, rule)
    board_window.grouped_rules = updated


def move_count_increment_for_ai(move, expected_move_count):
    global move_count
    if move_count != expected_move_count:
        return
    uci = move.uci()
    origin, destination = uci[:2], uci[2:4]
    if origin == "e8":
        notation = "bK" + destination
    elif origin == "a8":
        notation = "b1R" + destination
    elif origin == "h8":
        notation = "b2R" + destination
    else:
        notation = uci
    move_count += 1
    move_history.append(f"{notation} {move_count}")
    original_print(notation)








def start_dragbluerook(event): # function allows pieces to be dragged
        board_window = event.widget.master
        
        if move_count % 2 == 0:

            return
    
        rook = event.widget
        rook.drag_start_position = (rook.winfo_x(), rook.winfo_y())
        rook.drag_x = event.x
        rook.drag_y = event.y

    


def dragbluerook(event):
    board_window = event.widget.master
    if move_count % 2 == 0:
             return
    
    for item in board_window.board[0]:
        if item in board_window.white_pawns:
            return
        
       
    widget = event.widget
    parent = widget.master
    x =event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y
   

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590
    x = max(left, min(x, right)) 
    y = max(top, min (y, bottom))
            # this limits the pieces to the corners of the board
    widget.place(x=x, y=y)

xcoords = {
        "a": 433,
        "b": 498,
        "c": 563,
        "d": 628,
        "e": 693,
        "f": 758,
        "g": 823,
        "h": 888
} 
    
ycoords = {
        "8": 121,
        "7":188,
        "6": 255,
        "5": 322,
        "4": 389,
        "3": 456,
        "2": 523,
        "1": 590,
} 

def start_dragwhiterook(event): # function allows pieces to be dragged
    if move_count % 2 == 1:
         return
    rook = event.widget
    rook.drag_start_position = (rook.winfo_x(), rook.winfo_y())

    rook.drag_x = event.x
    rook.drag_y = event.y

    


def dragwhiterook(event):
    if move_count % 2 == 1:
                             return
    board_window = event.widget.master
    for item in board_window.board[7]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master
    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y
   

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y
 
    left = 417
    top = 121
    right = 909
    bottom = 590
    x = max(left, min(x, right)) 
    y = max(top, min (y, bottom))  # this limits the pieces to the corners of the board
    widget.place(x=x, y=y)

xcoords = {
        "a": 433,
        "b": 498,
        "c": 563,
        "d": 628,
        "e": 693,
        "f": 758,
        "g": 823,
        "h": 888
} 
    
ycoords = {
        "8": 121,
        "7":188,
        "6": 255,
        "5": 322,
        "4": 389,
        "3": 456,
        "2": 523,
        "1": 590,
} 
def move_to_rankbluerook(event):# this function allows the piece to move to a specifc square after the user lets go
    widget = event.widget  
    rook = event.widget 
    board_window = event.widget.master
  # coordinate mapping
    x = widget.winfo_x()
    y = widget.winfo_y()    

    file, nearest_x = min(xcoords.items(), 
                    key=lambda item: abs(item[1] - x) # this takes the absolute value of the distance between a piece and a file. 
    )                                                 # item[] contains all the file coordinates.
                    
    rank, nearest_y = min(ycoords.items(),             # this does the same for ranks
                    key=lambda item: abs(item[1] - y)
    )
    start_position = getattr(widget, "drag_start_position", None)  # this gets the starting position of the piece before it was dragged.    
    
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y) # this gets the final position of the piece after being dragged.
    if start_position is None or start_position == destination: # this comapres the start and end position, if they are the same a move is not registered.
        return                          
    


    validnotation = r"^(?:O-O(?:-O)?|(?:[wb][12][KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    
    
    initalrookmatrixcolumn = (start_position[0]- 433 ) // 65 
    initalrookmatrixrow = (start_position[1] - 121) // 67
    finalrookmatrixcolumn =  (nearest_x - 433) // 65  
    finalrookmatrixrow = (nearest_y -121) // 67
    if  initalrookmatrixrow == 0 and  initalrookmatrixcolumn == 7:
            notationused = "b2R" + file + rank
    elif  initalrookmatrixrow == 0 and  initalrookmatrixcolumn == 0:
            notationused = "b1R" + file + rank
    
    else:
             notationused = "R" + file + rank 
    def update_overlay_blocked(x, y):
       if board_window.blue_in_check:
                board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = widget
                board_window.board[finalrookmatrixrow][finalrookmatrixcolumn] = target                   
                widget.place(x = start_position[0], y = start_position[1])
                print_move(notationused, validnotation)   
       else:
            print_move(notationused, validnotation)

    
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 1:
        board_window = event.widget.master
        target = board_window.board[finalrookmatrixrow][finalrookmatrixcolumn]
        spacesbetween = []
        horizontalspacesbetween = []
        if initalrookmatrixcolumn == finalrookmatrixcolumn:
            for row in board_window.board[(initalrookmatrixrow) + 1 :(finalrookmatrixrow)  ]:
                spacesbetween.append(row[finalrookmatrixcolumn])
                
           

             
            for row in (board_window.board[(finalrookmatrixrow):(initalrookmatrixrow)]):
                    spacesbetween.append(row[finalrookmatrixcolumn])
            
        if initalrookmatrixrow == finalrookmatrixrow:            
           if  (initalrookmatrixcolumn) < (finalrookmatrixcolumn):
              for column in board_window.board[initalrookmatrixrow][initalrookmatrixcolumn + 1:finalrookmatrixcolumn]:
                 horizontalspacesbetween.append(column)
           elif (finalrookmatrixcolumn) < (initalrookmatrixcolumn):
                for column in board_window.board[initalrookmatrixrow][finalrookmatrixcolumn + 1:initalrookmatrixcolumn]:
                    horizontalspacesbetween.append(column)
        
           else:
                    print_move(notationused, validnotation)
                    
         
       
              
                      
        if target in board_window.white_pieces and (board_window.board[initalrookmatrixrow] == board_window.board[finalrookmatrixrow] or board_window.board[initalrookmatrixcolumn] ==  board_window.board[finalrookmatrixcolumn]) and all(item in [None] for item in spacesbetween) and all(item in [None] for item in horizontalspacesbetween):
           
                target.destroy() 

                board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = None
                board_window.board[finalrookmatrixrow][finalrookmatrixcolumn] = widget
                
               
                
                board_window.update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                      
                )

                update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )
              
        
        elif target is None and (board_window.board[initalrookmatrixrow] == board_window.board[finalrookmatrixrow] or board_window.board[initalrookmatrixcolumn] ==  board_window.board[finalrookmatrixcolumn]) and all(item in [None] for item in spacesbetween) :
               board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = None 
               board_window.board[finalrookmatrixrow][finalrookmatrixcolumn] = widget 
               
               
               board_window.update_overlay_blocked(
               board_window.board,
               board_window.grouped_rules
              
               )
              
               update_overlay_blocked(
               board_window.board,
               board_window.grouped_rules
              
               )
              
                     
        elif target in board_window.blue_pieces:
            board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass

        
        else :
            board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
    board_window = event.widget.master
    
   
    
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
    
    
    


def move_to_rankwhiterook(event): # this function allows the piece to move to a specifc square after the user lets go
    widget = event.widget   
  # coordinate mapping
    x = widget.winfo_x()
    y = widget.winfo_y()    

    file, nearest_x = min(xcoords.items(), 
                    key=lambda item: abs(item[1] - x) # this takes the absolute value of the distance between a piece and a file. 
    )                                                 # item[] contains all the file coordinates.
                    
    rank, nearest_y = min(ycoords.items(),             # this does the same for ranks
                    key=lambda item: abs(item[1] - y)
    )
    
    start_position = getattr(widget, "drag_start_position", None)
   
    
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    if start_position is None or start_position == destination:
        return                          
    initalrookmatrixcolumn = (start_position[0]- 433 ) // 65
    initalrookmatrixrow = (start_position[1] - 121) // 67
    finalrookmatrixcolumn =  (nearest_x - 433) // 65  
    finalrookmatrixrow = (nearest_y -121) // 67

    validnotation = r"^(?:O-O(?:-O)?|(?:[wb][12][KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    if  initalrookmatrixrow == 7 and  initalrookmatrixcolumn == 7:
            notationused = "w2R" + file + rank
    elif  initalrookmatrixrow == 7 and  initalrookmatrixcolumn == 0:
            notationused = "w1R" + file + rank
    
    else:
              validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
              notationused = "R" + file + rank 
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
        board_window = event.widget.master
        target = board_window.board[finalrookmatrixrow][finalrookmatrixcolumn]
        spacesbetween = []
        horizontalspacesbetween = []
        
        
        if initalrookmatrixcolumn == finalrookmatrixcolumn:
            for row in board_window.board[(initalrookmatrixrow) + 1 :(finalrookmatrixrow)  ]:
                spacesbetween.append(row[finalrookmatrixcolumn])
        
        
        
        
            for row in board_window.board[(finalrookmatrixrow) + 1 :(initalrookmatrixrow)]:
                    spacesbetween.append(row[finalrookmatrixcolumn])
        
        if initalrookmatrixrow == finalrookmatrixrow:            
           if  (initalrookmatrixcolumn) < (finalrookmatrixcolumn):
              for column in board_window.board[initalrookmatrixrow][initalrookmatrixcolumn + 1:finalrookmatrixcolumn]:
                 horizontalspacesbetween.append(column)
           elif (finalrookmatrixcolumn) < (initalrookmatrixcolumn):
                for column in board_window.board[initalrookmatrixrow][finalrookmatrixcolumn + 1:initalrookmatrixcolumn]:
                    horizontalspacesbetween.append(column)
            
        if target  in board_window.blue_pieces and (initalrookmatrixrow == finalrookmatrixrow or initalrookmatrixcolumn ==  finalrookmatrixcolumn) and all(item in [None] for item in spacesbetween) and all(item in [None] for item in horizontalspacesbetween):
        
                target.destroy() 
        
                board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = None
                board_window.board[finalrookmatrixrow][finalrookmatrixcolumn] = widget
                print_move(notationused, validnotation)
        elif target is None and (initalrookmatrixrow == finalrookmatrixrow or initalrookmatrixcolumn ==  finalrookmatrixcolumn) and all(item in [None] for item in spacesbetween) and all(item in [None] for item in horizontalspacesbetween):
               board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = None  
               board_window.board[finalrookmatrixrow][finalrookmatrixcolumn] = widget
               print_move(notationused, validnotation)
        elif target in board_window.white_pieces:
            board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
        
        else :
            board_window.board[initalrookmatrixrow][initalrookmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
            
  
          
    board_window = event.widget.master
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
                        
  
def start_dragwhitebishop(event):

    if move_count % 2 == 1:
         return
    bishop = event.widget
    bishop.drag_start_position = (bishop.winfo_x(), bishop.winfo_y())
    bishop.drag_x = event.x
    bishop.drag_y = event.y


def drag_whitebishop(event):
    if move_count % 2 == 1:
             return
    board_window = event.widget.master
    for item in board_window.board[7]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    
    widget.place(x=x, y=y)

def start_dragbluebishop(event):
    board_window = event.widget.master
    if move_count % 2 == 0:
         return
    for item in board_window.board[0]:
            if item in board_window.white_pawns:
                return
    bishop = event.widget
    bishop.drag_start_position = (bishop.winfo_x(), bishop.winfo_y())
    bishop.drag_x = event.x
    bishop.drag_y = event.y


def drag_bluebishop(event):
    if move_count % 2 == 0:
             return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)

xcoords = {
    "a": 433,
    "b": 498,
    "c": 563,
    "d": 628,
    "e": 693,
    "f": 758,
    "g": 823,
    "h": 888
}

ycoords = {
    "8": 121,
    "7": 188,
    "6": 255,
    "5": 322,
    "4": 389,
    "3": 456,
    "2": 523,
    "1": 590
}


def move_to_rank_bluebishop(event):
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )

    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)

    
    start_position = getattr(widget, "drag_start_position", None)
    
    
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    board_window = event.widget.master
    board = board_window.board
    
    
    if start_position is None or start_position == destination:
        return                          
    
    
    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    notationused = "B" + file + rank

    initalbishopmatrixcolumn = (start_position[0]- 433 ) // 65
    initalbishopmatrixrow = (start_position[1] - 121) // 67
    finalbishopmatrixcolumn =  (nearest_x - 433) // 65  
    finalbishopmatrixrow = (nearest_y -121) // 67 
    def update_overlay_blocked(x, y):
       if board_window.blue_in_check:
                board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget 
                board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = target                         
                widget.place(x = start_position[0], y = start_position[1])
                
       else:  
            pass        
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 1:
        spacesbetween = []
        if finalbishopmatrixrow > initalbishopmatrixrow  and  finalbishopmatrixcolumn > initalbishopmatrixcolumn:
            spacesbetween = [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow + 1, finalbishopmatrixrow ), range(initalbishopmatrixcolumn + 1  , finalbishopmatrixcolumn ))]
       
        elif finalbishopmatrixrow > initalbishopmatrixrow  and finalbishopmatrixcolumn < initalbishopmatrixcolumn:
           spacesbetween = [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow + 1, finalbishopmatrixrow ), range(initalbishopmatrixcolumn -1   , finalbishopmatrixcolumn, -1 ))] 
        
        elif finalbishopmatrixrow < initalbishopmatrixrow and finalbishopmatrixcolumn > initalbishopmatrixcolumn:
           spacesbetween =  [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow -1 , finalbishopmatrixrow, -1 ), range(initalbishopmatrixcolumn + 1  , finalbishopmatrixcolumn,  ))] 
        
        elif finalbishopmatrixrow < initalbishopmatrixrow and finalbishopmatrixcolumn  < initalbishopmatrixcolumn:
            spacesbetween =  [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow -1  , finalbishopmatrixrow , -1 ), range(initalbishopmatrixcolumn -1   , finalbishopmatrixcolumn  , -1  ))] 
    
        
        board_window = event.widget.master
        target = board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn]
        
        
        if target  in board_window.white_pieces and abs(((start_position[0]- 433 ) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67) ) and all(item in [None] for item in spacesbetween)   :
       
                
       
                board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = None
                board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = widget

                board_window.update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )
                
                update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )

                if not board_window.blue_in_check:
                                if target is not None:
                                    target.destroy()
                                print_move(notationused, validnotation)
                            
        elif target is None and abs(((start_position[0]- 433 ) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67) ) and all(item in [None] for item in spacesbetween)  :
               board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = None 
               board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = widget 

               board_window.update_overlay_blocked(
               board_window.board,
               board_window.grouped_rules
               
               )
               
               update_overlay_blocked(
               board_window.board,
               board_window.grouped_rules
               
               )
               if not board_window.blue_in_check:
                               if target is not None:
                                   target.destroy()
                               print_move(notationused, validnotation)
                           
        elif target in board_window.blue_pieces:
            board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
       
        else :
            pass
           
            board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            
            
    board_window = event.widget.master
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
    

def move_to_rank_whitebishop(event):
    if move_count % 2 == 1:
        return
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file_name, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    notationused = "B" + file_name + rank
    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    start_position = getattr(widget, "drag_start_position", None)
    board_window = event.widget.master
    board = board_window.board
    
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    if start_position is None or start_position == destination:
        return  
    initalbishopmatrixcolumn = (start_position[0]- 433 ) // 65
    initalbishopmatrixrow = (start_position[1] - 121) // 67
    finalbishopmatrixcolumn =  (nearest_x - 433) // 65  
    finalbishopmatrixrow = (nearest_y -121) // 67     

    def update_overlay_blocked(x, y):
        if board_window.checklabel.winfo_manager() == "place":
            board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget
            board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = None
            widget.place(x=start_position[0], y=start_position[1])
        else:
            print_move(notationused, validnotation)           
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
            spacesbetween = []
    if finalbishopmatrixrow > initalbishopmatrixrow  and  finalbishopmatrixcolumn > initalbishopmatrixcolumn:
            spacesbetween = [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow + 1, finalbishopmatrixrow ), range(initalbishopmatrixcolumn + 1  , finalbishopmatrixcolumn ))]
       
    elif finalbishopmatrixrow > initalbishopmatrixrow  and finalbishopmatrixcolumn < initalbishopmatrixcolumn:
           spacesbetween = [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow + 1, finalbishopmatrixrow ), range(initalbishopmatrixcolumn -1   , finalbishopmatrixcolumn, -1 ))] 
       
    elif finalbishopmatrixrow < initalbishopmatrixrow and finalbishopmatrixcolumn > initalbishopmatrixcolumn:
           spacesbetween =  [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow -1 , finalbishopmatrixrow, -1 ), range(initalbishopmatrixcolumn + 1  , finalbishopmatrixcolumn,  ))] 
       
    elif finalbishopmatrixrow < initalbishopmatrixrow and finalbishopmatrixcolumn  < initalbishopmatrixcolumn:
            spacesbetween =  [board_window.board[r][c] for r, c in zip(range(initalbishopmatrixrow -1  , finalbishopmatrixrow , -1 ), range(initalbishopmatrixcolumn -1   , finalbishopmatrixcolumn  , -1  ))] 
    else:
              board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget   
              widget.place(x = start_position[0], y = start_position[1])
       
    board_window = event.widget.master
    target = board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn]
       
    if target in board_window.blue_pieces and abs(((start_position[0]- 433 ) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67) ) and all(item in [None] for item in spacesbetween)   :
       
                target.destroy() 
       
                board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = None
                board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = widget
                print_move(notationused, validnotation) 
                
                
                
    elif target is None and abs(((start_position[0]- 433 ) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67) ) and all(item in [None] for item in spacesbetween)  :
               board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = None 
               board_window.board[finalbishopmatrixrow][finalbishopmatrixcolumn] = widget 
               print_move(notationused, validnotation) 
               board_window.update_overlay_blocked(
               board_window.board,
               board_window.grouped_rules
               
               )
               
             
    elif target in board_window.white_pieces:
            board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
       
    else :
            pass
            board_window.board[initalbishopmatrixrow][initalbishopmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
       
       
    board_window = event.widget.master
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)

def move_to_rank_whiteknight(event):
    if move_count % 2 == 1:
        return
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file_name, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    start_position = getattr(widget, "drag_start_position", None)
        
        
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    if start_position is None or start_position == destination:
            return                   
    widget.place(x=nearest_x, y=nearest_y)
    notationused = "N" + file_name + rank
    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    initalknightmatrixcolumn = (start_position[0]- 433 ) // 65
    initalknightmatrixrow = (start_position[1] - 121) // 67
    finalknightmatrixcolumn =  (nearest_x - 433) // 65  
    finalknightmatrixrow = (nearest_y -121) // 67
    def update_overlay_blocked(x, y):
       if board_window.checklabel.winfo_manager() == "place":
                board_window.board[initalknightmatrixrow][initalknightmatrixcolumn] = widget 
                board_window.board[finalknightmatrixrow][finalknightmatrixcolumn] = None                         
                widget.place(x = start_position[0], y = start_position[1])
       else:
                print_move(notationused, validnotation)    
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
        board_window = event.widget.master
        target = board_window.board[finalknightmatrixrow][finalknightmatrixcolumn]
        
        if target  in board_window.blue_pieces and abs(finalknightmatrixrow -  initalknightmatrixrow ) + abs(finalknightmatrixcolumn - initalknightmatrixcolumn  ) == 3 and abs ( abs(finalknightmatrixrow -  initalknightmatrixrow ) - abs(finalknightmatrixcolumn - initalknightmatrixcolumn  )) == 1:
        
                target.destroy() 
        
                board_window.board[initalknightmatrixrow][initalknightmatrixcolumn] = None
                board_window.board[finalknightmatrixrow][finalknightmatrixcolumn] = widget
                print_move(notationused, validnotation)
        elif target is None and abs(finalknightmatrixrow -  initalknightmatrixrow ) + abs(finalknightmatrixcolumn - initalknightmatrixcolumn  ) == 3 and  abs (abs(finalknightmatrixrow -  initalknightmatrixrow ) - abs(finalknightmatrixcolumn - initalknightmatrixcolumn  )) == 1:
               board_window.board[initalknightmatrixrow][initalknightmatrixcolumn] = None 
               board_window.board[finalknightmatrixrow][finalknightmatrixcolumn] = widget 
               print_move(notationused, validnotation)
        elif target in board_window.white_pieces: 
            board_window.board[initalknightmatrixrow][initalknightmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
        
        else :
              board_window.board[initalknightmatrixrow][initalknightmatrixcolumn] = widget   
              widget.place(x = start_position[0], y = start_position[1])
              pass
    board_window = event.widget.master
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
           










def start_dragwhiteknight(event): # function allows pieces to be dragged
    if move_count % 2 == 1:
                             return
    knight = event.widget
    knight.drag_start_position = (knight.winfo_x(), knight.winfo_y())
    knight.drag_x = event.x
    knight.drag_y = event.y

def dragwhiteknight(event):
    if move_count % 2 == 1:
                             return
    board_window = event.widget.master
    for item in board_window.board[7]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master
    x =event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y
   

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590
    x = max(left, min(x, right)) 
    y = max(top, min (y, bottom))      # this limits the pieces to the corners of the board
    widget.place(x=x, y=y)

xcoords = {
        "a": 433,
        "b": 498,
        "c": 563,
        "d": 628,
        "e": 693,
        "f": 758,
        "g": 823,
        "h": 888
} 

ycoords = {
        "8": 121,
        "7":188,
        "6": 255,
        "5": 322,
        "4": 389,
        "3": 456,
        "2": 523,
        "1": 590,
} 


def start_dragblueknight(event): # function allows pieces to be dragged
    if move_count % 2 == 0:
             return
    board_window = event.widget.master
    if move_count % 2 == 0:
             return
    for item in board_window.board[0]:
                if item in board_window.white_pawns:
                    return
    knight = event.widget
    knight.drag_start_position = (knight.winfo_x(), knight.winfo_y())

    knight.drag_x = event.x
    knight.drag_y = event.y

def dragblueknight(event):
    if move_count % 2 == 0:
             return
    widget = event.widget
    parent = widget.master
    x =event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y
   

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590
    x = max(left, min(x, right)) 
    y = max(top, min (y, bottom))      # this limits the pieces to the corners of the board
    widget.place(x=x, y=y)

xcoords = {
        "a": 433,
        "b": 498,
        "c": 563,
        "d": 628,
        "e": 693,
        "f": 758,
        "g": 823,
        "h": 888
} 

ycoords = {
        "8": 121,
        "7":188,
        "6": 255,
        "5": 322,
        "4": 389,
        "3": 456,
        "2": 523,
        "1": 590,
} 

def move_to_rankblueknight(event):
    
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
        return

    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    notationused = "N" + file + rank
    initial_column = (start_position[0] - 433) // 65
    initial_row = (start_position[1] - 121) // 67
    final_column = (nearest_x - 433) // 65
    final_row = (nearest_y - 121) // 67
    board_window = event.widget.master
    def update_overlay_blocked(x, y):
       if board_window.blue_in_check:
                board_window.board[initial_row ][initial_column ] = widget 
                board_window.board[final_row][final_column] = target                         
                widget.place(x = start_position[0], y = start_position[1])
       else:
             print_move(notationused, validnotation)   
    if not re.fullmatch(validnotation, notationused) or move_count % 2 != 1:
        widget.place(x=start_position[0], y=start_position[1])
        return

    row_distance = abs(final_row - initial_row)
    column_distance = abs(final_column - initial_column)
    if row_distance + column_distance != 3 or abs(row_distance - column_distance) != 1:
        widget.place(x=start_position[0], y=start_position[1])
        return

    target = board_window.board[final_row][final_column]
    if target in board_window.blue_pieces:
        widget.place(x=start_position[0], y=start_position[1])
        return

    if target in board_window.white_pieces:
        target.destroy()

    board_window.board[initial_row][initial_column] = None
    board_window.board[final_row][final_column] = widget
    

    board_window.update_overlay_blocked(
    board_window.board,
    board_window.grouped_rules
    
    )
    
    update_overlay_blocked(
    board_window.board,
    board_window.grouped_rules
    
    )
    
    
    
    
    
    
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
    
def start_dragbluequeen(event):
            if move_count % 2 == 0:
                         return
            board_window = event.widget.master
                
            for item in board_window.board[0]:
                if item in board_window.white_pawns:
                    return
            queen = event.widget
            queen.drag_start_position = (queen.winfo_x(), queen.winfo_y())
            queen.drag_x = event.x
            queen.drag_y = event.y


def dragbluequeen(event):
    if move_count % 2 == 0:
                 return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)

    
def move_to_rank_bluequeen(event):
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )

    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    ) 
    
    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
            return          
    widget.place(x=nearest_x, y=nearest_y)

    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    start_position = getattr(widget, "drag_start_position", None)
    initalqueenmatrixcolumn = (start_position[0]- 433 ) // 65
    initalqueenmatrixrow = (start_position[1] - 121) // 67
    finalqueenmatrixcolumn =  (nearest_x - 433) // 65  
    finalqueenmatrixrow = (nearest_y -121) // 67 
    notationused = "Q" + file + rank
    destination = (nearest_x, nearest_y)
    board_window = event.widget.master
    target = board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn]
    def update_overlay_blocked(x, y):
           if board_window.blue_in_check:
                    board_window.board[initalqueenmatrixrow ][initalqueenmatrixcolumn] = widget 
                    board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn] = target                         
                    widget.place(x = start_position[0], y = start_position[1])
           else:
                 pass
    if start_position is None or start_position == destination:
            return             
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 1:
        diagonalspacesbetween = []
        horizontalspacesbetween = []
        verticalspacesbetween = []
        if finalqueenmatrixrow > initalqueenmatrixrow and finalqueenmatrixcolumn > initalqueenmatrixcolumn:
             diagonalspacesbetween= [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow + 1, finalqueenmatrixrow), range(initalqueenmatrixcolumn + 1, finalqueenmatrixcolumn))]
        
        elif finalqueenmatrixrow > initalqueenmatrixrow and finalqueenmatrixcolumn < initalqueenmatrixcolumn:
            diagonalspacesbetween = [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow + 1, finalqueenmatrixrow), range(initalqueenmatrixcolumn - 1, finalqueenmatrixcolumn, -1))] 
        
        elif finalqueenmatrixrow < initalqueenmatrixrow and finalqueenmatrixcolumn > initalqueenmatrixcolumn:
            diagonalspacesbetween= [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow - 1, finalqueenmatrixrow, -1), range(initalqueenmatrixcolumn + 1, finalqueenmatrixcolumn))] 
        
        elif finalqueenmatrixrow < initalqueenmatrixrow and finalqueenmatrixcolumn < initalqueenmatrixcolumn:
             diagonalspacesbetween = [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow - 1, finalqueenmatrixrow, -1), range(initalqueenmatrixcolumn - 1, finalqueenmatrixcolumn, -1))] 
        
        
        elif initalqueenmatrixcolumn == finalqueenmatrixcolumn and finalqueenmatrixrow > initalqueenmatrixrow:
            for row in board_window.board[initalqueenmatrixrow + 1:finalqueenmatrixrow]:
                verticalspacesbetween.append(row[finalqueenmatrixcolumn])
        elif initalqueenmatrixcolumn == finalqueenmatrixcolumn and finalqueenmatrixrow < initalqueenmatrixrow:
            for row in board_window.board[initalqueenmatrixrow -1 :finalqueenmatrixrow: -1]:
                        verticalspacesbetween.append(row[finalqueenmatrixcolumn])
           
        
        if initalqueenmatrixrow == finalqueenmatrixrow:
            if initalqueenmatrixcolumn < finalqueenmatrixcolumn:
                for column in board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn + 1:finalqueenmatrixcolumn]:
                 horizontalspacesbetween.append(column)
        if finalqueenmatrixcolumn < initalqueenmatrixcolumn:
            for column in board_window.board[initalqueenmatrixrow][finalqueenmatrixcolumn + 1:initalqueenmatrixcolumn]:
               horizontalspacesbetween.append(column)

     
        
        if (
        target in board_window.white_pieces
          and (
                 abs(((start_position[0] - 433) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67))
                 or  initalqueenmatrixrow == finalqueenmatrixrow
                 or initalqueenmatrixcolumn ==  finalqueenmatrixcolumn 
        )
            and all(item in [None] for item in verticalspacesbetween + horizontalspacesbetween + diagonalspacesbetween)):
             
            board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = None
            board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn] = widget
           

            board_window.update_overlay_blocked(
            board_window.board,
            board_window.grouped_rules
            
            )
            
            update_overlay_blocked(
            board_window.board,
            board_window.grouped_rules
            
            )
            if not board_window.blue_in_check:
                if target is not None:
                    target.destroy()
                print_move(notationused, validnotation)
            
    
        elif (
        target is None
          and (
                 abs(((start_position[0] - 433) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67))
                 or  initalqueenmatrixrow == finalqueenmatrixrow
                 or  initalqueenmatrixcolumn ==  finalqueenmatrixcolumn 
        )
        
        and all(item in [None] for item in verticalspacesbetween + horizontalspacesbetween + diagonalspacesbetween) ):
             board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = None 
             board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn] = widget 
             
             board_window.update_overlay_blocked(
             board_window.board,
             board_window.grouped_rules
             
             )
             
             update_overlay_blocked(
             board_window.board,
             board_window.grouped_rules
             
             )
             if not board_window.blue_in_check:
                             print_move(notationused, validnotation) 
            
             
        
                

        elif target in board_window.blue_pieces:
                 board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = widget   
                 widget.place(x=start_position[0], y=start_position[1])
                 pass
        
        else:
                 board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = widget   
                 widget.place(x=start_position[0], y=start_position[1])
                 pass
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
        





def start_dragwhitequeen(event):
            if move_count % 2 == 1:
                                     return
            queen = event.widget
            queen.drag_start_position = (queen.winfo_x(), queen.winfo_y())
            queen.drag_x = event.x
            queen.drag_y = event.y


def dragwhitequeen(event):
    if move_count % 2 == 1:
                             return
    board_window = event.widget.master
    for item in board_window.board[7]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)

def move_to_rankwhitequeen(event):
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()

    file_name, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
            return             
    notationused = "Q" + file_name + rank
    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$" # regex is third party coem this is regex used fir all possible chess notation
    initalqueenmatrixcolumn = (start_position[0]- 433 ) // 65
    initalqueenmatrixrow = (start_position[1] - 121) // 67
    finalqueenmatrixcolumn =  (nearest_x - 433) // 65  
    finalqueenmatrixrow = (nearest_y -121) // 67 
    destination = (nearest_x, nearest_y)
    board_window = event.widget.master
   
             
    
    target = board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn]
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
       diagonalspacesbetween = []
       horizontalspacesbetween = []
       verticalspacesbetween = []
       if finalqueenmatrixrow > initalqueenmatrixrow and finalqueenmatrixcolumn > initalqueenmatrixcolumn:
            diagonalspacesbetween= [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow + 1, finalqueenmatrixrow), range(initalqueenmatrixcolumn + 1, finalqueenmatrixcolumn))]
       
       elif finalqueenmatrixrow > initalqueenmatrixrow and finalqueenmatrixcolumn < initalqueenmatrixcolumn:
           diagonalspacesbetween = [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow + 1, finalqueenmatrixrow), range(initalqueenmatrixcolumn - 1, finalqueenmatrixcolumn, -1))] 
       
       elif finalqueenmatrixrow < initalqueenmatrixrow and finalqueenmatrixcolumn > initalqueenmatrixcolumn:
           diagonalspacesbetween= [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow - 1, finalqueenmatrixrow, -1), range(initalqueenmatrixcolumn + 1, finalqueenmatrixcolumn))] 
       
       elif finalqueenmatrixrow < initalqueenmatrixrow and finalqueenmatrixcolumn < initalqueenmatrixcolumn:
            diagonalspacesbetween = [board_window.board[r][c] for r, c in zip(range(initalqueenmatrixrow - 1, finalqueenmatrixrow, -1), range(initalqueenmatrixcolumn - 1, finalqueenmatrixcolumn, -1))] 
       
       
       elif initalqueenmatrixcolumn == finalqueenmatrixcolumn and finalqueenmatrixrow > initalqueenmatrixrow:
           for row in board_window.board[initalqueenmatrixrow + 1:finalqueenmatrixrow]:
               verticalspacesbetween.append(row[finalqueenmatrixcolumn])
       elif initalqueenmatrixcolumn == finalqueenmatrixcolumn and finalqueenmatrixrow < initalqueenmatrixrow:
           for row in board_window.board[initalqueenmatrixrow -1 :finalqueenmatrixrow: -1]:
                       verticalspacesbetween.append(row[finalqueenmatrixcolumn])
       
       
       if initalqueenmatrixrow == finalqueenmatrixrow:
           if initalqueenmatrixcolumn < finalqueenmatrixcolumn:
               for column in board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn + 1:finalqueenmatrixcolumn]:
                horizontalspacesbetween.append(column)
       if initalqueenmatrixrow == finalqueenmatrixrow and finalqueenmatrixcolumn < initalqueenmatrixcolumn:
           for column in board_window.board[initalqueenmatrixrow][finalqueenmatrixcolumn + 1:initalqueenmatrixcolumn]:
              horizontalspacesbetween.append(column)
       
       
       
       if (
       target in board_window.blue_pieces
         and (
                abs(((start_position[0] - 433) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67))
                or  initalqueenmatrixrow == finalqueenmatrixrow
                or initalqueenmatrixcolumn ==  finalqueenmatrixcolumn
                
               
                 
       )
           and all(item in [None] for item in verticalspacesbetween + horizontalspacesbetween + diagonalspacesbetween)):
           target.destroy() 
           board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = None
           board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn] = widget
           print_move(notationused, validnotation)


           
       
       
       
       elif (
       target is None
         and (
                abs(((start_position[0] - 433) // 65) - ((nearest_x - 433) // 65)) == abs(((start_position[1] - 121) // 67) - ((nearest_y - 121) // 67))
                or  initalqueenmatrixrow == finalqueenmatrixrow
                or  initalqueenmatrixcolumn ==  finalqueenmatrixcolumn 
       )
       
       and all(item in [None] for item in verticalspacesbetween + horizontalspacesbetween + diagonalspacesbetween) ):
            board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = None 
            board_window.board[finalqueenmatrixrow][finalqueenmatrixcolumn] = widget 
            print_move(notationused, validnotation)

            board_window.update_overlay_blocked(
            board_window.board,
            board_window.grouped_rules
            
            )
            
        
       
       elif target in board_window.white_pieces:
            board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = widget   
            widget.place(x=start_position[0], y=start_position[1])
            pass
       
       else:
            board_window.board[initalqueenmatrixrow][initalqueenmatrixcolumn] = widget   
            widget.place(x=start_position[0], y=start_position[1])
            pass
       
       
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)
       
       
       

def start_dragblueking(event):
            if move_count % 2 == 0:
                         return
            board_window = event.widget.master
            
            for item in board_window.board[0]:
                            if item in board_window.white_pawns:
                                return
            king = event.widget
            king.drag_start_position = (king.winfo_x(), king.winfo_y())
            king.drag_x = event.x
            king.drag_y = event.y


def dragblueking(event):
    if move_count % 2 == 0:
                 return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)


def move_to_rankblueking(event):
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()
    board_window = event.widget.master
    file, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
                return         
    validnotation = r"^(?:O-O(?:-O)?|(?:[wb][KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    initalkingmatrixcolumn = (start_position[0]- 433 ) // 65
    initalkingmatrixrow = (start_position[1] - 121) // 67
    finalkingmatrixcolumn =  (nearest_x - 433) // 65  
    finalkingmatrixrow = (nearest_y -121) // 67
  
    notationused = "bK" + file + rank
    board_window = event.widget.master
    overlay = board_window.overlay
    
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 1:
        board_window = event.widget.master
        target = board_window.board[finalkingmatrixrow][finalkingmatrixcolumn]
        white_rook_label = board_window.board[7][7]  # Assuming the rook is at h8 (row 7, column 7)

        # castling: king e8 -> c8 (queenside) or g8 (kingside)
        castling_attempt = (
            target is None
            and initalkingmatrixrow == 0 and initalkingmatrixcolumn == 4
            and finalkingmatrixrow == 0 and finalkingmatrixcolumn in (2, 6)
        )
        if castling_attempt:
            if can_castle(board_window, "b", finalkingmatrixcolumn):
                perform_castle(board_window, widget, "b", finalkingmatrixcolumn)
                board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = None  
                board_window.board[finalkingmatrixrow][finalkingmatrixcolumn] = widget
                board_window.board[7][7] = None 
                board_window.board[7][5] = white_rook_label  # Move the rook to f8 
                print_move(notationused, validnotation)
            else:
                widget.place(x = start_position[0], y = start_position[1])
        
        elif target is None and max(abs(finalkingmatrixrow - initalkingmatrixrow), abs(finalkingmatrixcolumn - initalkingmatrixcolumn)) == 1 and overlay[finalkingmatrixrow][finalkingmatrixcolumn] != 'X':
               board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = None  
               board_window.board[finalkingmatrixrow][finalkingmatrixcolumn] = widget
               print_move(notationused, validnotation)
        
        elif target  in board_window.white_pieces and max(abs(finalkingmatrixrow - initalkingmatrixrow), abs(finalkingmatrixcolumn - initalkingmatrixcolumn)) == 1 and  overlay[finalkingmatrixrow][finalkingmatrixcolumn] != 'X':
        
                target.destroy() 
        
                board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = None
                board_window.board[finalkingmatrixrow][finalkingmatrixcolumn] = widget
                print_move(notationused, validnotation)
        
        elif target in board_window.blue_pieces:
            board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
        
        else :
            board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)




def start_dragwhitepawn(event):
    if move_count % 2 == 1:
        return
    board_window = event.widget.master
    for item in board_window.board[7]:
            if item in board_window.bluepawns:
                return
    pawn = event.widget
    pawn.drag_start_position = (pawn.winfo_x(), pawn.winfo_y())
    pawn.drag_x = event.x
    pawn.drag_y = event.y


def dragwhitepawn(event):
    if move_count % 2 == 1:
        return
    board_window = event.widget.master
    for item in board_window.board[0]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)

    

def move_to_rankwhitepawn(event):
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()
    info = None
    def promote(event):
              nonlocal info
              whitequeen_label2 = tk.Label(board_window, image=whitequeen, bg="#324A66")
    
              whitequeen_label2.bind("<ButtonPress-1>", start_dragwhitequeen)
              whitequeen_label2.bind("<B1-Motion>", dragwhitequeen)
              whitequeen_label2.bind("<ButtonRelease-1>", move_to_rankwhitequeen)
    
              whiterook_label2 = tk.Label(board_window, image=whiterook, bg="#324A66")
    
              whiterook_label2.bind("<ButtonPress-1>", start_dragwhiterook)
              whiterook_label2.bind("<B1-Motion>", dragwhiterook)
              whiterook_label2.bind("<ButtonRelease-1>", move_to_rankwhiterook)
    
              whiteknight_label2 = tk.Label(board_window, image=whiteknight, bg="#324A66")
    
              whiteknight_label2.bind("<ButtonPress-1>", start_dragwhiteknight)
              whiteknight_label2.bind("<B1-Motion>", dragwhiteknight)
              whiteknight_label2.bind("<ButtonRelease-1>", move_to_rank_whiteknight)
    
              whitebishop_label2 = tk.Label(board_window, image=whitebishop, bg="#324A66")
    
              whitebishop_label2.bind("<ButtonPress-1>", start_dragwhitebishop)
              whitebishop_label2.bind("<B1-Motion>", drag_whitebishop)
              whitebishop_label2.bind("<ButtonRelease-1>", move_to_rank_whitebishop)
              
             
             
              piece = entry.get().strip().lower()
              if piece == "queen":
                     board[finalpawnmatrixrow][finalpawnmatrixcolumn] = whitequeen_label2
                     board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                     whitequeen_label2.place(x=nearest_x , y=nearest_y)
                     board_window.grouped_rules[(whitequeen_label2,)] = ("X", "queen")
                     board_window.white_pieces = board_window.white_pieces + (whitequeen_label2,)
                     board_window.update_overlay_blocked(board, board_window.grouped_rules)
                     entry.destroy()
                     instructions.destroy()
                     widget.destroy()
                     if info is not None:
                       info.destroy()
                       info = None
                      
              elif piece == "rook": 
                            board[finalpawnmatrixrow][finalpawnmatrixcolumn] = whiterook_label2
                            board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                            whiterook_label2.place(x=nearest_x , y=nearest_y)
                            board_window.grouped_rules[(whiterook_label2,)] = ("X", "both")
                            board_window.white_pieces = board_window.white_pieces + (whiterook_label2,)
                            board_window.update_overlay_blocked(board, board_window.grouped_rules)
                            entry.destroy()
                            instructions.destroy()
                            widget.destroy()
                            if info is not None:
                              info.destroy()
                              info = None
              elif piece == "knight":
                    board[finalpawnmatrixrow][finalpawnmatrixcolumn] = whiteknight_label2
                    board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                    whiteknight_label2.place(x=nearest_x , y=nearest_y)
                    board_window.grouped_rules[(whiteknight_label2,)] = ("X", "knight")
                    board_window.white_pieces = board_window.white_pieces + (whiteknight_label2,)
                    board_window.update_overlay_blocked(board, board_window.grouped_rules)
                    entry.destroy()
                    instructions.destroy()
                    widget.destroy()
                    if info is not None:
                      info.destroy()
                      info = None
              elif piece == "bishop":
                          board[finalpawnmatrixrow][finalpawnmatrixcolumn] = whitebishop_label2
                          board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                          whitebishop_label2.place(x=nearest_x , y=nearest_y)
                          board_window.grouped_rules[(whitebishop_label2,)] = ("X", "bishop")
                          board_window.white_pieces = board_window.white_pieces + (whitebishop_label2,)
                          board_window.update_overlay_blocked(board, board_window.grouped_rules)
                          entry.destroy()
                          instructions.destroy()
                          widget.destroy()
                          if info is not None:
                            info.destroy()
                            info = None
    
              else: 
                instructions.destroy()
                info = tk.Label(board_window, text = "Invalid piece name: choose out of 'queen', 'rook', 'knight', 'bishop' ")
                info.place(x=23, y =121)
    file_name, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
                return         
    notationused =  "w" + file_name + rank
    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBNwb][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    initalpawnmatrixcolumn = (start_position[0]- 433 ) // 65
    initalpawnmatrixrow = (start_position[1] - 121) // 67
    finalpawnmatrixcolumn =  (nearest_x - 433) // 65  
    finalpawnmatrixrow = (nearest_y -121) // 67 
     
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
        
        board_window = event.widget.master
        board = board_window.board
        target = board[finalpawnmatrixrow][finalpawnmatrixcolumn]
        whitepawns = board_window.white_pawns
       
        if finalpawnmatrixrow == 0 and re.fullmatch(validnotation, notationused):
            promotionoption = tk.StringVar()
            promotionoption.set("")
            entry = tk.Entry(board_window,  textvariable = promotionoption, width = 7)
            entry.place(x=233, y=171)
     
            instructions = tk.Label(board_window, text = "type the piece you want to promote to")
            instructions.place(x=133, y =121)
            entry.bind("<Return>", promote) 

                
                        
        if (
            target in board_window.blue_pieces
            and finalpawnmatrixrow == initalpawnmatrixrow - 1
            and abs(finalpawnmatrixcolumn - initalpawnmatrixcolumn) == 1
        ):
            target.destroy()
            board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
            board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
            print_move(notationused, validnotation)
        elif (
            target is None
            
            and initalpawnmatrixrow == 3
            and finalpawnmatrixrow == 2
            and abs(finalpawnmatrixcolumn - initalpawnmatrixcolumn) == 1
        ):
            adjacent_pawn = board[initalpawnmatrixrow][finalpawnmatrixcolumn]
            widget.last_double_step_move = move_count + 1 
            if (
                adjacent_pawn in board_window.bluepawns
                and getattr(adjacent_pawn, "last_double_step_move", None) == move_count
            ):
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                adjacent_pawn.destroy()
                board[initalpawnmatrixrow][finalpawnmatrixcolumn] = None
                print_move(notationused, validnotation)
            else:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
                widget.place(x=start_position[0], y=start_position[1])
        elif target is None and finalpawnmatrixcolumn == initalpawnmatrixcolumn:
            if finalpawnmatrixrow == initalpawnmatrixrow - 1:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                print_move(notationused, validnotation)
            elif (
                initalpawnmatrixrow == 6
                and finalpawnmatrixrow == 4
                and board[5][initalpawnmatrixcolumn] == None
            ):
                widget.last_double_step_move = move_count + 1
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                print_move(notationused, validnotation)
            else:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
                widget.place(x=start_position[0], y=start_position[1])     
        else:
             board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
             widget.place(x=start_position[0], y=start_position[1])
       
    board_window = event.widget.master
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)

  

  

def start_dragbluepawn(event):
            if move_count % 2 == 0:
                         return
            board_window = event.widget.master
            
            for item in board_window.board[0]:
                if item in board_window.white_pawns:
                    return
            pawn = event.widget
            pawn.drag_start_position = (pawn.winfo_x(), pawn.winfo_y())
            pawn.drag_x = event.x
            pawn.drag_y = event.y


def dragbluepawn(event):
    if move_count % 2 == 0:
                 return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)




def move_to_rankbluepawn(event):
    
    widget = event.widget
    x = widget.winfo_x()
    y = widget.winfo_y()
    info = None
    def promote(widget):
              nonlocal info
              queen_label2 = tk.Label(board_window, image=bluequeen, bg="#324A66")
    
              queen_label2.bind("<ButtonPress-1>", start_dragbluequeen)
              queen_label2.bind("<B1-Motion>", dragbluequeen)
              queen_label2.bind("<ButtonRelease-1>", move_to_rank_bluequeen)
  
              rook_label2 = tk.Label(board_window, image=bluerook, bg="#324A66")
              
              rook_label2.bind("<ButtonPress-1>", start_dragbluerook)
              rook_label2.bind("<B1-Motion>", dragbluerook)
              rook_label2.bind("<ButtonRelease-1>", move_to_rankbluerook)

              knight_label2 = tk.Label(board_window, image=blueknight, bg="#324A66")
              
              knight_label2.bind("<ButtonPress-1>", start_dragblueknight)
              knight_label2.bind("<B1-Motion>", dragblueknight)
              knight_label2.bind("<ButtonRelease-1>", move_to_rankblueknight)

              bishop_label2 = tk.Label(board_window, image=bluebishop, bg="#324A66")
              
              bishop_label2.bind("<ButtonPress-1>", start_dragbluebishop)
              bishop_label2.bind("<B1-Motion>", drag_bluebishop)
              bishop_label2.bind("<ButtonRelease-1>", move_to_rank_bluebishop)
    
              piece = entry.get().strip().lower()
              if piece == "queen":
                     board[finalpawnmatrixrow][finalpawnmatrixcolumn] = queen_label2
                     board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                     queen_label2.place(x=nearest_x , y=nearest_y)
                     board_window.grouped_rules[(queen_label2,)] = ('O', 'queen')
                     board_window.blue_pieces = board_window.blue_pieces + (queen_label2,)
                     board_window.update_overlay_blocked(board, board_window.grouped_rules)
                     entry.destroy()
                     instructions.destroy()
                     widget.destroy()
                    
              elif piece == "rook": 
                            board[finalpawnmatrixrow][finalpawnmatrixcolumn] = rook_label2
                            board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                            rook_label2.place(x=nearest_x , y=nearest_y)
                            board_window.grouped_rules[(rook_label2,)] = ('O', 'both')
                            board_window.blue_pieces = board_window.blue_pieces + (rook_label2,)
                            board_window.update_overlay_blocked(board, board_window.grouped_rules)
                            entry.destroy()
                            instructions.destroy()
                            widget.destroy()
                            if info is not None:
                              info.destroy()
              elif piece == "knight":
                    board[finalpawnmatrixrow][finalpawnmatrixcolumn] = knight_label2
                    board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                    knight_label2.place(x=nearest_x , y=nearest_y)
                    board_window.grouped_rules[(knight_label2,)] = ('O', 'knight')
                    board_window.blue_pieces = board_window.blue_pieces + (knight_label2,)
                    board_window.update_overlay_blocked(board, board_window.grouped_rules)
                    entry.destroy()
                    instructions.destroy()
                    widget.destroy()
                    if info is not None:
                      info.destroy()
              elif piece == "bishop":
                          board[finalpawnmatrixrow][finalpawnmatrixcolumn] = bishop_label2
                          board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                          bishop_label2.place(x=nearest_x , y=nearest_y)
                          board_window.grouped_rules[(bishop_label2,)] = ('O', 'bishop')
                          board_window.blue_pieces = board_window.blue_pieces + (bishop_label2,)
                          board_window.update_overlay_blocked(board, board_window.grouped_rules)
                          entry.destroy()
                          instructions.destroy()
                          widget.destroy()
                          if info is not None:
                            info.destroy()
              
              else: 
                    instructions.destroy()
                    info = tk.Label(board_window, text = "Invalid piece name: choose out of 'queen', 'rook', 'knight', 'bishop' ")
                    info.place(x=23, y =121)
    file_name, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    notationused = "b" + file_name + rank
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
        return

    validnotation = r"^(?:O-O(?:-O)?|(?:[KQRBNwb][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"

    initalpawnmatrixcolumn = (start_position[0] - 433) // 65
    initalpawnmatrixrow = (start_position[1] - 121) // 67
    finalpawnmatrixcolumn = (nearest_x - 433) // 65
    finalpawnmatrixrow = (nearest_y - 121) // 67
    board_window = event.widget.master
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 1:
        
        board = board_window.board
        target = board[finalpawnmatrixrow][finalpawnmatrixcolumn]
        whitepawns = board_window.white_pawns
        def update_overlay_blocked(x, y):
                           if board_window.blue_in_check:
                                    board_window.board[initalpawnmatrixrow ][initalpawnmatrixcolumn] = widget 
                                    board_window.board[finalpawnmatrixrow][finalpawnmatrixcolumn] = target                         
                                    widget.place(x = start_position[0], y = start_position[1])
                           else:
                                 pass
        if finalpawnmatrixrow == 7 and re.fullmatch(validnotation, notationused):
            promotionoption = tk.StringVar()
            promotionoption.set("")
            print(move_count % 2)
            entry = tk.Entry(board_window,  textvariable = promotionoption, width = 7)
            entry.place(x= 233, y =171)
            instructions = tk.Label(board_window, text = "type the piece you want to promote to")
            instructions.place(x=133, y =121)
            
        
            entry.bind("<Return>", promote) 
                          
        if (
            target in board_window.white_pieces
            and finalpawnmatrixrow == initalpawnmatrixrow + 1
            and abs(finalpawnmatrixcolumn - initalpawnmatrixcolumn) == 1
        ):
            
            board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
            board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
            

            board_window.update_overlay_blocked(
            board_window.board,
            board_window.grouped_rules
            
            )
            
            update_overlay_blocked(
            board_window.board,
            board_window.grouped_rules
            
            )
            if not board_window.blue_in_check:
                            if target is not None:
                                target.destroy()
                            print_move(notationused, validnotation)
                        
        elif (
            
            target is None
            and initalpawnmatrixrow == 4
            and finalpawnmatrixrow == 5
            and abs(finalpawnmatrixcolumn - initalpawnmatrixcolumn) == 1
            
        ):
            adjacent_pawn = board[initalpawnmatrixrow][finalpawnmatrixcolumn]
            
            if (
                adjacent_pawn in whitepawns
                and getattr(adjacent_pawn, "last_double_step_move", None) == move_count
            ):
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                adjacent_pawn.destroy()
                board[initalpawnmatrixrow][finalpawnmatrixcolumn] = None
                print_move(notationused, validnotation)
                            
            else:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
                widget.place(x=start_position[0], y=start_position[1])
        elif target is None and finalpawnmatrixcolumn == initalpawnmatrixcolumn:
            if finalpawnmatrixrow == initalpawnmatrixrow + 1:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                board_window.update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )
                
                update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )
                if not board_window.blue_in_check:
                                if target is not None:
                                    target.destroy()
                                print_move(notationused, validnotation)
                            

      
                
            elif (
                initalpawnmatrixrow == 1
                and finalpawnmatrixrow == 3
                and board[2][initalpawnmatrixcolumn] == None
                
                
               
            ):
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = None
                board[finalpawnmatrixrow][finalpawnmatrixcolumn] = widget
                widget.last_double_step_move = move_count + 1

                board_window.update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                
                )
                
                update_overlay_blocked(
                board_window.board,
                board_window.grouped_rules
                )
                if not board_window.blue_in_check:
                                
                                    
                                    print_move(notationused, validnotation)
                            
                
            else:
                board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
                widget.place(x=start_position[0], y=start_position[1])     
        else:
             board[initalpawnmatrixrow][initalpawnmatrixcolumn] = widget
             widget.place(x=start_position[0], y=start_position[1])
    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)

def start_dragwhiteking(event):
            if move_count % 2 == 1:
                         return
            king = event.widget
            king.drag_start_position = (king.winfo_x(), king.winfo_y())
            king.drag_x = event.x
            king.drag_y = event.y


def dragwhiteking(event):
    if move_count % 2 == 1:
                             return
    board_window = event.widget.master
    for item in board_window.board[7]:
        if item in board_window.bluepawns:
            return
    widget = event.widget
    parent = widget.master

    x = event.x_root - parent.winfo_rootx() - widget.drag_x
    y = event.y_root - parent.winfo_rooty() - widget.drag_y

    left = 417
    top = 121
    right = 909
    bottom = 590

    x = max(left, min(x, right))
    y = max(top, min(y, bottom))
    widget.place(x=x, y=y)


def move_to_rankwhiteking(event):
    widget = event.widget
    board_window = event.widget.master
    x = widget.winfo_x()
    y = widget.winfo_y()

    file, nearest_x = min(
        xcoords.items(),
        key=lambda item: abs(item[1] - x)
    )
    rank, nearest_y = min(
        ycoords.items(),
        key=lambda item: abs(item[1] - y)
    )

    widget.place(x=nearest_x, y=nearest_y)
    destination = (nearest_x, nearest_y)
    start_position = getattr(widget, "drag_start_position", None)
    if start_position is None or start_position == destination:
        return
    initalkingmatrixcolumn = (start_position[0] - 433 ) // 65
    initalkingmatrixrow = (start_position[1] - 121) // 67
    finalkingmatrixcolumn =  (nearest_x - 433) // 65  
    finalkingmatrixrow = (nearest_y -121) // 67 
    notationused = "wK" + file + rank
    
    validnotation = r"^(?:O-O(?:-O)?|(?:[wb][KQRBN][a-h]?[1-8]?|[a-h])?x?[a-h][1-8](?:=[QRBN])?)[+#]?$"
    if re.fullmatch(validnotation, notationused) and move_count % 2 == 0:
        
        board_window = event.widget.master
        target = board_window.board[finalkingmatrixrow][finalkingmatrixcolumn]
        overlay = board_window.overlay

        # castling: king e1 -> c1 (queenside) or g1 (kingside)
        castling_attempt = (
            target is None
            and initalkingmatrixrow == 7 and initalkingmatrixcolumn == 4
            and finalkingmatrixrow == 7 and finalkingmatrixcolumn in (2, 6)
        )
        if castling_attempt:
            if can_castle(board_window, "w", finalkingmatrixcolumn):
                perform_castle(board_window, widget, "w", finalkingmatrixcolumn)
                print_move(notationused, validnotation)
            else:
                widget.place(x = start_position[0], y = start_position[1])

        elif target  in board_window.blue_pieces and  max(abs(finalkingmatrixrow - initalkingmatrixrow), abs(finalkingmatrixcolumn - initalkingmatrixcolumn)) == 1  and overlay[finalkingmatrixrow][finalkingmatrixcolumn] != 'O':
       
                target.destroy() 
       
                board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = None
                board_window.board[finalkingmatrixrow][finalkingmatrixcolumn] = widget
                print_move(notationused, validnotation)
        elif target is None  and overlay[finalkingmatrixrow][finalkingmatrixcolumn] != 'O':
            if max(abs(finalkingmatrixrow - initalkingmatrixrow), abs(finalkingmatrixcolumn - initalkingmatrixcolumn)) == 1:
                board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = None
                board_window.board[finalkingmatrixrow][finalkingmatrixcolumn] = widget
                print_move(notationused, validnotation)
        elif target in board_window.white_pieces:
            board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass
       
        else :
            
            board_window.board[initalkingmatrixrow][initalkingmatrixcolumn] = widget   
            widget.place(x = start_position[0], y = start_position[1])
            pass

    return board_window.update_overlay_blocked(board_window.board, board_window.grouped_rules)

       
# ======================= CHECKMATE / STALEMATE / CASTLING HELPERS =======================
PIECE_IMAGE_KINDS = {
    str(whitepawn): ("w", "P"), str(whiteknight): ("w", "N"), str(whitebishop): ("w", "B"),
    str(whiterook): ("w", "R"), str(whitequeen): ("w", "Q"), str(whiteking): ("w", "K"),
    str(bluepawn): ("b", "P"), str(blueknight): ("b", "N"), str(bluebishop): ("b", "B"),
    str(bluerook): ("b", "R"), str(bluequeen): ("b", "Q"), str(blueking): ("b", "K"),
}
KNIGHT_STEPS = ((1, 2), (-1, 2), (-2, 1), (-2, -1), (2, 1), (2, -1), (-1, -2), (1, -2))
KING_STEPS = ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1), (0, -1), (-1, 0), (1, 0))
DIAGONAL_STEPS = ((1, 1), (1, -1), (-1, 1), (-1, -1))
STRAIGHT_STEPS = ((0, 1), (0, -1), (-1, 0), (1, 0))


def piece_identity(piece):
    # Empty board squares contain None; they are not Tk labels.
    if piece is None:
        return None
    # works out colour + type from the label's image, so promoted pieces are recognised too
    try:
        return PIECE_IMAGE_KINDS.get(str(piece.cget("image")))
    except (tk.TclError, AttributeError):
        return None


def snapshot_board(board_window):
    snap = [[None for _ in range(8)] for _ in range(8)]
    ep_square = None
    for r in range(8):
        for c in range(8):
            piece = board_window.board[r][c]
            if piece is None:
                continue
            snap[r][c] = piece_identity(piece)
            if snap[r][c] is not None and snap[r][c][1] == "P" and getattr(piece, "last_double_step_move", None) == move_count:
                ep_square = (r, c)
    return snap, ep_square


def pseudo_moves(snap, r, c, ep_square=None):
    colour, kind = snap[r][c]
    enemy = "b" if colour == "w" else "w"
    moves = []

    def free_or_enemy(nr, nc):
        return 0 <= nr < 8 and 0 <= nc < 8 and (snap[nr][nc] is None or snap[nr][nc][0] == enemy)

    if kind == "P":
        step = -1 if colour == "w" else 1
        home_row = 6 if colour == "w" else 1
        ep_row = 3 if colour == "w" else 4
        if 0 <= r + step < 8 and snap[r + step][c] is None:
            moves.append((r + step, c))
            if r == home_row and snap[r + 2 * step][c] is None:
                moves.append((r + 2 * step, c))
        for dc in (-1, 1):
            nr, nc = r + step, c + dc
            if not (0 <= nr < 8 and 0 <= nc < 8):
                continue
            if snap[nr][nc] is not None and snap[nr][nc][0] == enemy:
                moves.append((nr, nc))
            elif snap[nr][nc] is None and r == ep_row and ep_square == (r, nc) and snap[r][nc] == (enemy, "P"):
                moves.append((nr, nc))
    elif kind in ("N", "K"):
        for dr, dc in (KNIGHT_STEPS if kind == "N" else KING_STEPS):
            if free_or_enemy(r + dr, c + dc):
                moves.append((r + dr, c + dc))
    else:
        directions = DIAGONAL_STEPS if kind == "B" else STRAIGHT_STEPS if kind == "R" else DIAGONAL_STEPS + STRAIGHT_STEPS
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                if snap[nr][nc] is None:
                    moves.append((nr, nc))
                else:
                    if snap[nr][nc][0] == enemy:
                        moves.append((nr, nc))
                    break
                nr += dr
                nc += dc
    return moves


def apply_trial(snap, src, dst):
    trial = [row[:] for row in snap]
    (sr, sc), (dr, dc) = src, dst
    piece = trial[sr][sc]
    if piece[1] == "P" and sc != dc and trial[dr][dc] is None:
        trial[sr][dc] = None            # en passant removes the passed pawn
    trial[dr][dc] = piece
    trial[sr][sc] = None
    return trial


def square_attacked(snap, row, col, by):
    pawn_row = row + 1 if by == "w" else row - 1
    for dc in (-1, 1):
        if 0 <= pawn_row < 8 and 0 <= col + dc < 8 and snap[pawn_row][col + dc] == (by, "P"):
            return True
    for steps, kind in ((KNIGHT_STEPS, "N"), (KING_STEPS, "K")):
        for dr, dc in steps:
            nr, nc = row + dr, col + dc
            if 0 <= nr < 8 and 0 <= nc < 8 and snap[nr][nc] == (by, kind):
                return True
    for steps, sliders in ((DIAGONAL_STEPS, ("B", "Q")), (STRAIGHT_STEPS, ("R", "Q"))):
        for dr, dc in steps:
            nr, nc = row + dr, col + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                if snap[nr][nc] is not None:
                    if snap[nr][nc][0] == by and snap[nr][nc][1] in sliders:
                        return True
                    break
                nr += dr
                nc += dc
    return False


def king_in_check(snap, colour):
    for r in range(8):
        for c in range(8):
            if snap[r][c] == (colour, "K"):
                return square_attacked(snap, r, c, "b" if colour == "w" else "w")
    return False


def has_legal_move(snap, colour, ep_square=None):
    for r in range(8):
        for c in range(8):
            if snap[r][c] is not None and snap[r][c][0] == colour:
                for dst in pseudo_moves(snap, r, c, ep_square):
                    if not king_in_check(apply_trial(snap, (r, c), dst), colour):
                        return True
    return False


def end_game(board_window, message):
    board_window.game_over = True
    board_window.checklabel.place_forget()
    for child in board_window.winfo_children():      # freeze every piece
        for sequence in ("<ButtonPress-1>", "<B1-Motion>", "<ButtonRelease-1>"):
            child.unbind(sequence)
    result = tk.Label(board_window, text=message, font=("Consolas", 48, "bold"), fg="black", bg="#324A66")
    result.place(x=(1000 - 1300) // 2, y=10, width=1300)
    result.lift()


def check_game_end(board_window):
    if getattr(board_window, "game_over", False) or not hasattr(board_window, "board"):
        return
    snap, ep_square = snapshot_board(board_window)
    if any(snap[0][c] == ("w", "P") or snap[7][c] == ("b", "P") for c in range(8)):
        return                                        # a pawn is still waiting to be promoted
    colour = "w" if move_count % 2 == 0 else "b"
    if not any(cell == (colour, "K") for row in snap for cell in row):
        return
    if has_legal_move(snap, colour, ep_square):
        return
    if king_in_check(snap, colour):
        end_game(board_window, "CHECKMATE! " + ("Black" if colour == "w" else "White") + " wins")
    else:
        end_game(board_window, "STALEMATE! Draw")


def poll_game_end(board_window):
    try:
        if not board_window.winfo_exists():
            return
        check_game_end(board_window)
        if not getattr(board_window, "game_over", False):
            board_window.after(250, lambda: poll_game_end(board_window))
    except tk.TclError:
        pass


def can_castle(board_window, colour, final_col):
    row = 7 if colour == "w" else 0
    enemy = "b" if colour == "w" else "w"
    queenside = final_col == 2
    rook_col = 0 if queenside else 7
    if any(m.startswith(colour + "K") for m in move_history):                       # king has moved
        return False
    if any(m.startswith(colour + ("1R" if queenside else "2R")) for m in move_history):   # that rook has moved
        return False
    snap, _ = snapshot_board(board_window)
    if snap[row][4] != (colour, "K") or snap[row][rook_col] != (colour, "R"):
        return False
    if any(snap[row][col] is not None for col in ((1, 2, 3) if queenside else (5, 6))):
        return False
    for col in ((4, 3, 2) if queenside else (4, 5, 6)):     # not in check, not through check, not into check
        trial = [r[:] for r in snap]
        trial[row][4] = None
        trial[row][col] = (colour, "K")
        if square_attacked(trial, row, col, enemy):
            return False
    return True


def perform_castle(board_window, king, colour, final_col):
    row = 7 if colour == "w" else 0
    y = ycoords["1"] if colour == "w" else ycoords["8"]
    xs = list(xcoords.values())
    rook_col, new_rook_col = (0, 3) if final_col == 2 else (7, 5)
    board = board_window.board
    rook = board[row][rook_col]
    board[row][4] = None
    board[row][rook_col] = None
    board[row][final_col] = king
    board[row][new_rook_col] = rook
    king.place(x=xs[final_col], y=y)
    rook.place(x=xs[new_rook_col], y=y)       # the same rook label moves, so it stays draggable


def king_safety_guard(handler):
    # refuses any move that would leave the mover's own king attacked (pins, ignoring check, etc.)
    def guarded(event):
        widget = event.widget
        board_window = widget.master
        start_position = getattr(widget, "drag_start_position", None)
        if getattr(board_window, "ai_thinking", False):
            if start_position is not None:
                widget.place(x=start_position[0], y=start_position[1])
            return
        if start_position is not None and not getattr(board_window, "game_over", False):
            x, y = widget.winfo_x(), widget.winfo_y()
            nearest_x = min(xcoords.values(), key=lambda v: abs(v - x))
            nearest_y = min(ycoords.values(), key=lambda v: abs(v - y))
            src = ((start_position[1] - 121) // 67, (start_position[0] - 433) // 65)
            dst = ((nearest_y - 121) // 67, (nearest_x - 433) // 65)
            if src != dst and all(0 <= n < 8 for n in src + dst) and board_window.board[src[0]][src[1]] is widget:
                snap, ep_square = snapshot_board(board_window)
                ident = snap[src[0]][src[1]]
                if ident is not None and (ident[0] == "w") == (move_count % 2 == 0):
                    if dst in pseudo_moves(snap, src[0], src[1], ep_square):
                        if king_in_check(apply_trial(snap, src, dst), ident[0]):
                            widget.place(x=start_position[0], y=start_position[1])
                            return
        return handler(event)
    return guarded


for _handler_name in (
    "move_to_rankbluerook", "move_to_rankwhiterook", "move_to_rank_bluebishop", "move_to_rank_whitebishop",
    "move_to_rankblueknight", "move_to_rank_whiteknight", "move_to_rank_bluequeen", "move_to_rankwhitequeen",
    "move_to_rankblueking", "move_to_rankwhiteking", "move_to_rankbluepawn", "move_to_rankwhitepawn",
):
    globals()[_handler_name] = king_safety_guard(globals()[_handler_name])


# Rank 8 — blue pieces



# Rank 7 — blue pawns

router = GameEngineRouter(window)
menu = Modes(buttons, router)
menu.button()


difficultyentry.lift() 







window.mainloop()

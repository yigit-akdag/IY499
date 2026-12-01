import tkinter as tk
from matplotlib import image

#here is the main window for the game

window = tk.Tk()
window.title("Test Town RPG")
window.geometry("1280x720")
window.configure(bg="black")
#making 2 different frames for the menu and the character creation screen
menu_frame = tk.Frame(window, bg="black")
character_frame = tk.Frame(window, bg="black")
#displaying the main menu
menu_frame.pack(fill="both", expand=True)

#functions to switch between screens
def show_character_selection():
    print("switching to character selection screen...")
    menu_frame.pack_forget()
    character_frame.pack(fill="both", expand=True)

def show_main_menu():
    character_frame.pack_forget()
    menu_frame.pack(fill="both", expand=True)


bg = tk.PhotoImage(file="C:\\Users\\Morni\\Downloads\\rpg_town_1280x720.png")
tk.Label(menu_frame, image=bg).place(x=0, y=0, relwidth=1, relheight=1)
#here is the first options to start or load a save file and quit the game

heading = tk.Label(menu_frame, text="Welcome to Test Town RPG", font=("Arial", 30), fg="white", bg="black")
heading.pack(pady=40)

start_button = tk.Button(menu_frame, text="Start New Game", font=("Arial", 20), command=show_character_selection)
start_button.pack(pady=40)

load_button = tk.Button(menu_frame, text="Load Save File", font=("Arial", 20), command=lambda: print("Loading save file..."))
load_button.pack(pady=40)

quit_button = tk.Button(menu_frame, text="Quit Game", font=("Arial", 20), command=window.destroy)
quit_button.pack(pady=40)

# Character selection screen (trying to fix)
character_heading = tk.Label(character_frame, text="Select Your Character", font=("Arial", 30), fg="white", bg="black")
character_heading.pack(pady=40)

window.mainloop()


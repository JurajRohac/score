from tkinter import *
import os

cwd = os.getcwd()

class Score:
    def __init__(self):
        self.score = 0

    def __str__(self) -> str:
        return str(self.score)

    def increase(self):
        self.score += 1

    def decrease(self):
        if self.score > 0:
            self.score -= 1

home_score = Score()
away_score = Score()

root = Tk()
root.geometry("400x250")
root.title("Score")
#oot.iconbitmap("./score.ico")


score = Label(root, text=f"{home_score}:{away_score}", font='arial 36 bold')
score.pack(side=TOP)

def update_score():
    # update txt file
    file = open(os.path.join(cwd, "SCORE.txt"), "w")
    file.write(f"{home_score}:{away_score}")
    file.close()
    # update label
    score.config(text=f"{home_score}:{away_score}")

btn_font = "arial 20"
btn_width = 2
btn_height = 1

button_inc_home = Button(root, height=btn_height, width=btn_width, text="+", font=btn_font, command=lambda :[home_score.increase(), update_score()])
button_dec_home = Button(root, height=btn_height, width=btn_width, text="-", font=btn_font, command=lambda :[home_score.decrease(), update_score()])
button_inc_home.pack(side=LEFT)
button_dec_home.pack(side=LEFT)

button_inc_away = Button(root, height=btn_height, width=btn_width, text="+", font=btn_font, command=lambda :[away_score.increase(), update_score()])
button_dec_away = Button(root, height=btn_height, width=btn_width, text="-", font=btn_font, command=lambda :[away_score.decrease(), update_score()])
button_inc_away.pack(side=RIGHT)
button_dec_away.pack(side=RIGHT)

update_score()
root.mainloop()
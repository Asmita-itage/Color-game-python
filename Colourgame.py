# import the modules 
import tkinter
import random

# list of possible colours
colours = ['Red','Blue','Green','Pink','Black',
           'Yellow','Orange','White','Purple','Brown']
score = 0

# the game time left, initially 30 seconds
timeleft = 30

# function to start the game
def startGame(event):
    global timeleft
    if timeleft == 30:
        countdown()
    nextColour()

# function to choose and display the next colour
def nextColour():
    global score
    global timeleft

    if timeleft > 0:
        e.focus_set()

        # check if typed color matches the font color
        if e.get().lower() == label.cget("fg").lower():
            score += 1

        e.delete(0, tkinter.END)

        random.shuffle(colours)

        # update the colour text and colour itself
        label.config(fg=str(colours[1]), text=str(colours[0]))

        # update the score
        scoreLabel.config(text="Score: " + str(score))

# countdown timer function
def countdown():
    global timeleft

    if timeleft > 0:
        timeleft -= 1
        timeLabel.config(text="Time left: " + str(timeleft))
        timeLabel.after(1000, countdown)

# Driver code
root = tkinter.Tk()
root.title("COLOR GAME")
root.geometry("375x200")

# instructions
instructions = tkinter.Label(root, text="Type in the colour of the words, not the word text!",
                             font=('Helvetica', 12))
instructions.pack()

# score label
scoreLabel = tkinter.Label(root, text="Press Enter to start", font=('Helvetica', 12))
scoreLabel.pack()

# time left label
timeLabel = tkinter.Label(root, text="Time left: " + str(timeleft), font=('Helvetica', 12))
timeLabel.pack()

# label to display the color words
label = tkinter.Label(root, font=('Helvetica', 60))
label.pack()

# input entry box
e = tkinter.Entry(root)
e.pack()
e.focus_set()

# bind Enter key to startGame
root.bind('<Return>', startGame)

# start GUI
root.mainloop()

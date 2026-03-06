# The following were shell/git commands accidentally added to the Python file.
# Run these in a terminal instead of inside this Python script:
# echo "# Wallpaper" >> README.md
# git init
# git add README.md
# git commit -m "first commit"
# git branch -M main
# git remote add origin https://github.com/AnanyaaPandey14/wallpaper.git
# git push -u origin main
from tkinter import *
from PIL import Image, ImageTk
import os
def rotate_image():
    global  counter 
    img_label.config(image=img_array[counter%len(img_array)])
    counter += 1
     
counter =1
root = Tk()
root.title("Wallpaper Viewer")
root.geometry("300x400")
root.config(bg="black")
Files = os.listdir("C:/Users/Ananya Pandey/Pictures/Wallpapers")
img_array = []
for file in Files:
    img = Image.open("C:/Users/Ananya Pandey/Pictures/Wallpapers/"+file)
    img = img.resize((300,400),Image.ANTIALIAS)
    img_array.append(ImageTk.PhotoImage(img))
img_label = Label(root, bg="black")
img_label.pack()
btn = Button(root, text="Next", command=rotate_image)
btn.pack()
root.mainloop()

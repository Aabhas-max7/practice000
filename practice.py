import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("300x300")

def cheak():
    label.config(text = "Nice!")

label = tk.Label(window, text = "Is the code working?", font = ("Arial", 20))
label.pack(pady = 10, padx = 10)

button = tk.Button(window, text = "Button", command = cheak)
button.pack(pady = 10, padx = 10)
window.mainloop()

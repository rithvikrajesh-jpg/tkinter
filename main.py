import tkinter as tk

root = tk.Tk()

root.title("My Application")

root.geometry("1901x300")


frame = tk.Frame(root, bg='chocolate')
frame.pack(fill="both", expand=True)


usernamelabel = tk.Label(frame, text="username")
usernamelabel.pack(pady=10)

usernameentry = tk.Entry(frame)
usernameentry.pack(pady=10)

usernamelabel = tk.Label(frame, text="password")
usernamelabel.pack(pady=10)

passwordentry = tk.Entry(frame)
passwordentry.pack(pady=10)

btn = tk.Button(frame, text="login", bg="blue")
btn.pack()

root.mainloop()              
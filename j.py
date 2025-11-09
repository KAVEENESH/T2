import tkinter as tk 
w=tk.Tk()
for i in range(3):
    for j in range(3):
        f=tk.Frame(master=w,relief=tk.RAISED ,borderwidth=5)
        f.grid(row=i,column=j,padx=5,pady=5)
        l=tk.Label(master=f ,text=f'row{i}\n column{j}')
        l.pack()
w.mainloop()
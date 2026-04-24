import tkinter as tk
def main():
    ab=tk.Tk()
    group=tk.LabelFrame(main,test='ab',padx=800,pady=800)
    group.pack()
    tk.Label(group,text='acvv').grid(row=2,column=2)
    ba=tk.Tk()
    group_b=tk.LabelFrame(main,text='bbb',padx=400,pady=400)
    tk.Label(group,text='asdf').grid(row=3,column=3)
    group_b.pack()
main()

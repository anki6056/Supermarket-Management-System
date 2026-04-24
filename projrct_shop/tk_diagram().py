import tkinter as tk
def main():
    bill=tk.Tk()
    group=tk.LabelFrame(bill,text="Diagram",padx=100,pady=400)
    group.pack()
    q=tk.DoubleVar(bill)
    for i in range(4):
        
        i=tk.Label(group,text='Bill NO').grid(row=1,column=2)
        tk.Entry(group,textvariable=q).grid(row=1,column=3)
main()

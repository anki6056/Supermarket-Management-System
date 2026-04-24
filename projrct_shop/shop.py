import tkinter as tk
import mysql.connector as sql
con=sql.connect(host='localhost',user='root',passwd='manager',database='shop_user')
c1=con.cursor()
def shop():
    mas=tk.Tk()
    group=tk.LabelFrame(mas,text='shop',padx=40,pady=50)
    group.pack()
    q= tk.StringVar(mas)
    w= tk.StringVar(mas)
    e= tk.StringVar(mas)
    r= tk.StringVar(mas)
    t= tk.StringVar(mas)
    y= tk.StringVar(mas)
    u= tk.StringVar(mas)
    i= tk.StringVar(mas)
    o= tk.StringVar(mas)
    p= tk.StringVar(mas)

    def update():
        import item_update
    tk.Button(group,text='Add Item',command=update,bg='yellow').grid(row=3,column=3)
    tk.Label(group).grid(row=2,column=3)
    def bill_update():
        import bill_update
    tk.Button(group,text='Make Bill ',command=bill_update,bg='yellow').grid(row=1,column=3)
    tk.Label(group).grid(row=4,column=3)
    def view_bill():
        import view_bill
    tk.Button(group,text='View Bill',command=view_bill,bg='yellow').grid(row=5,column=3)
    mas.mainloop()

shop()

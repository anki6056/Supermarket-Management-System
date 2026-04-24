import tkinter as tk
import mysql.connector as sql
con=sql.connect(host='localhost',user='root',passwd='manager',database='shop_user')
c1=con.cursor()
def new_user():
    user=tk.Tk()
    group=tk.LabelFrame(user,text='NEW USER',padx=100,pady=100)
    group.pack()
    u= tk.StringVar(user)
    p= tk.StringVar(user)
    n= tk.StringVar(user)
    tk.Label(group,text='Please select a user id and password',bg='yellow').grid(row=0,column=0)
    tk.Label(group,text='user_id').grid(row=2,column=2)
    user_id=tk.Entry(group,textvariable=u).grid(row=2,column=3)
    tk.Label(group,text='password').grid(row=3,column=2)
    pas=tk.Entry(group,textvariable=p).grid(row=3,column=3)
    tk.Label(group,text='Name').grid(row=4,column=2)
    name=tk.Entry(group,textvariable=n).grid(row=4,column=3)
    def sql():
        g1=u.get()
        g2=p.get()
        g3=n.get()
        c1=con.cursor()
        update=("insert into users values(' "+str(g1)+" ',' "+str(g2)+" ',' "+str(g3)+" ')")
        c1.execute(update)
        con.commit()
        
       
        tk.Label(group,text='Account Created',bg='yellow').grid(row=6,column=3)
    b=tk.Button(group,text='enter',command=sql).grid(row=5,column=2)
    user.mainloop()
new_user()

import tkinter as tk
import mysql.connector as sql
con=sql.connect(host='localhost',user='root',passwd='manager',database='shop_user')
c1=con.cursor()
def login():
    login=tk.Tk()
    group=tk.LabelFrame(login,text='LOGIN',padx=80,pady=60)
    group.pack()
    u= tk.StringVar(login)
    p= tk.StringVar(login)
    tk.Label(group,text='PLEASE ENTRY USER ID AND PASSWORD',bg='pink').grid(row=1,column=1)
    tk.Label(group,text='user_id').grid(row=2,column=1)
    user_id=tk.Entry(group,textvariable=u).grid(row=2,column=2)
    tk.Label(group,text='password').grid(row=3,column=1)
    pas=tk.Entry(group,textvariable=p,show="*").grid(row=3,column=2)
    def main():
        g1=str(u.get())
        g2=p.get()
        c1=con.cursor()
        c1.execute("select * from users")
        data=c1.fetchall()
        con.commit()
        count=c1.rowcount
        #print(count)
        con.commit()
        #print(data)
        if g1 in data():
            import shop
         
        #3elif g2 in data():
            import shop
        else :
            tk.Label(group,text='something wrong',bg='red').grid(row=6,column=2)
    b=tk.Button(group,text='login',command=main).grid(row=4,column=2)
    login.mainloop()

login()

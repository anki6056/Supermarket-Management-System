import tkinter as tk
import mysql.connector as sql
con=sql.connect(host='localhost',user='root',passwd='manager',database='shop_user')
c1=con.cursor()
def bill():
    bill=tk.Tk()
    group=tk.LabelFrame(bill,text='NEW BILL',padx=120,pady=140)
    group.pack()
    q=tk.DoubleVar(bill)
    w=tk.DoubleVar(bill)
    e=tk.StringVar(bill)
    r=tk.DoubleVar(bill)
    t=tk.DoubleVar(bill)
    y=tk.DoubleVar(bill)
    u=tk.DoubleVar(bill)
    i=tk.DoubleVar(bill)
    o=tk.StringVar(bill)
    p=tk.DoubleVar(bill)
    tk.Label(group,text='Bill NO').grid(row=1,column=2)
    tk.Entry(group,textvariable=q).grid(row=1,column=8)
    tk.Label(group,text='Item NO').grid(row=3,column=2)
    tk.Entry(group,textvariable=w).grid(row=3,column=8)
    tk.Label(group,text='quantity').grid(row=5,column=2)
    tk.Entry(group,textvariable=t).grid(row=5,column=8)
    #tk.Label(group,text=' Paid Amt').grid(row7,column=2)
    #tk.Entry(group,textvariable=u).grid(row=7,column=8)
    tk.Label(group,text='castermer Name').grid(row=9,column=2)
    tk.Entry(group,textvariable=o).grid(row=9,column=8)
    tk.Label(group,text='castermer MOB').grid(row=11,column=2)
    tk.Entry(group,textvariable=p).grid(row=11,column=8)
    
    def main():
        g1=q.get()
        g9=o.get()
        g10=p.get()
        h2=t.get()
        g7=00
        g8=00
        g10=p.get()
        g2=int(w.get())
        c1=con.cursor()
        c1.execute("select * from items where Item_no={}".format(g2))
        data=c1.fetchall()
        count=c1.rowcount
        con.commit()
        for row in data:
            a=row[1]
            b=row[2]
            tk.Label(group,text='Item Name').grid(row=13,column=2)
            tk.Label(group,text=a).grid(row=13,column=8)
            tk.Label(group,text='Item Cost').grid(row=14,column=2)
            tk.Label(group,text=b).grid(row=14,column=8)
            h1=b
            m=h2*h1
            tk.Label(group,text='Total amt').grid(row=16,column=2)
            tk.Label(group,text=m).grid(row=16,column=8)
            update=("insert into bill_details values(' "+str(g1)+" ',' "+str(g2)+" ',' "+str(a)+" ',' "+str(b)+" ',' "+str(h2)+" ',' "+str(m)+" ',' "+str(g7)+" ',' "+str(g8)+" ',' "+str(g9)+" ',' "+str(g10)+" ')")
            c1.execute(update)
            con.commit()
    tk.Button(group,text='enter',command=main).grid(row=12,column=8)
    bill.mainloop()
bill()
        

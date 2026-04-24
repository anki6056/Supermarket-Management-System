import tkinter as tk
import mysql.connector as sql
con=sql.connect(host='localhost',user='root',passwd='manager',database='shop_user')
c1=con.cursor()
def itams_fatch():
    mas=tk.Tk()
    group=tk.LabelFrame(mas,text='ITAM',padx=200,pady=100)
    group.pack()
    c1=con.cursor()
    c1.execute("select * from items")
    data=c1.fetchall()
    c=c1.rowcount
    print(c)
    a=tk.Label(group,text='as').pack()
    for a in c:
        



itams_fatch()
    

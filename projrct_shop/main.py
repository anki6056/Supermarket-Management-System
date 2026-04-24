import tkinter as tk
def main():
    shop=tk.Tk()
    group=tk.LabelFrame(shop,text='SHOP MANAGER',bg='grey',padx=100,pady=100)
    group.pack()
    def login():
        import login
    b1=tk.Button(group,text='Login',command=login,bg='blue').pack()
    def new_user():
        import users
    b2=tk.Button(group,text='New User',command=new_user,bg='blue').pack()       
    shop.mainloop()
main()
    

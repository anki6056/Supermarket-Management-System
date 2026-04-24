import mysql.connector as sql
#pas=input('Enter your sql password')
con=sql.connect(host='localhost',user='root',passwd='manager')
if con.is_connected():
    print('WELCOME')
    c1=con.cursor()
    c1.execute("create database if not exists shop_user")
    c1.execute('use shop_user')
    c1.execute('create table if not exists users\
(user_id varchar(25)primary key,\
password varchar(25),\
Name varchar(100))')
    c1.execute('create table if not exists bill_details\
(Bill_no int(18)primary key,Item_no int(12), \
Item_Name varchar(500),Item_cost int(14),\
quentity int(8),total_amt int(25),\
paid_amt int(25),dues int(24),\
Name_castermer varchar(125),mobile_no int(112))')
    c1.execute('create table if not exists Items\
(Item_no int(12)primary key,\
Item_name varchar(500),Item_cost int(14))')
    
    con.commit()
    print('user table created')

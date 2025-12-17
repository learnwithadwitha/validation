import streamlit as st
import sqlite3
import pandas as pd
conn=sqlite3.connect("emp.dp",check_same_thread=False)
cursor=conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS employee(id integer,name text,dept text,sal integer)""")
conn.commit()
menu=("INSERT","VIEW","REGISTER")
choice=st.sidebar.selectbox("MENU",menu)
if choice=="INSERT":
    eid=st.number_input("ID")
    name=st.text_input("NAME")
    detp=st.selectbox("DEPEARTEMENT",["CSE","ECE","CSM"])
    salary=st.number_input("SALARY", min_value=10000)
    if st.button("SAVE"):
        cursor.execute("""INSERT INTO employee(id,name,dep,sal)VALUES(?,?,?,?)""",(eid,name,dep,salary))
        id=="230509",name=="adwitha" ,dep=="cse", sal=="30000"
        conn.commit()
        st.success("EMPLOYEE ADDED SUCCESFULLY")
if choice=="VIEW":
    data=cursor.execute("SELECT * FROM employee")
    st.dataframe(data)
conn=sqlite3.connect("user.dp",check_same_thread=False)
cursor.execute("""CREATE TABLE IF NOT EXISTS user(name text,password text)""")
conn.commit()
if choice =="REGESTER":
      name=st.text_input("name")
      password=st.text_input("password",type="paassword")
      if st.button("register"):
        cursor.execute("""INSERT INTO user(name text,password text) VALUES(?,?)""",(name,password))
        conn.commit()
        st.success("REGISTERED SUCESSFULLY")
  

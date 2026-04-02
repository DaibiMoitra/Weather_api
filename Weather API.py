from tkinter import *
from tkinter import ttk
import requests


def data_get():
   city=city_name.get()
   data=requests.get("http://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=2c358dd916ab447bc759ac527ac94037&units=metric").json()
   w_label1.config(text=data["weather"][0]["main"])
   wb_label1.config(text=data["weather"][0]["description"])
   temp_label1.config(text=str(int(data["main"]["temp"])) + "°C")
   Pressure_label1.config(text=data["main"]["pressure"]) 






win=Tk()
win.title("Weather forecasting App")
win.config(bg="blue")
win.geometry("500x560")

name_label=Label(win,text="Weather forecasting App",font=("Arial",20,"bold"))
name_label.place(x=25,y=50, height=50, width=450)

city_name=StringVar()


list_name=["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
"Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand","Jammu and Kashmir",
"Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur",
"Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
"Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
"Uttar Pradesh", "Uttarakhand", "West Bengal"]


com=ttk.Combobox(win,text="Weather forecasting App",font=("Arial",20,"bold"),values=list_name,textvariable=city_name)
com.place(x=25,y=120, height=50, width=450)


w_label=Label(win,text="Weather Climate",font=("Arial",18,"bold"))
w_label.place(x=25,y=260, height=45, width=210)

w_label1=Label(win,text="",font=("Arial",18,"bold"))
w_label1.place(x=250,y=260, height=45, width=210)



wb_label=Label(win,text="Weather Description",font=("Arial",14,"bold"))
wb_label.place(x=25,y=320, height=45, width=210)

wb_label1=Label(win,text="",font=("Arial",14,"bold"))
wb_label1.place(x=250,y=320, height=45, width=210)

temp_label=Label(win,text="Temperature",font=("Arial",14,"bold"))
temp_label.place(x=25,y=370, height=45, width=210)

temp_label1=Label(win,text="Temperature",font=("Arial",14,"bold"))
temp_label1.place(x=250,y=370, height=45, width=210)

Pressure_label=Label(win,text="Pressure",font=("Arial",14,"bold"))
Pressure_label.place(x=25,y=420, height=45, width=210)

Pressure_label1=Label(win,text="Pressure",font=("Arial",14,"bold"))
Pressure_label1.place(x=250,y=420, height=45, width=210)

done_button=Button(win,text="Done",font=("Arial",20,"bold"),command=data_get)
done_button.place(x=200,y=190,height=50,width=100)

win.mainloop()
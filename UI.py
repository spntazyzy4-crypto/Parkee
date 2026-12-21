import re
import os
import customtkinter as ctk
import random
import json
import datetime


def build_code():
    """build a car code for space"""
    code = ""
    code += str(random.randint(10,99))
    code += " "
    code += random.choice(["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"])
    code += " "
    code += str(random.randint(100,999))
    code += " "
    code += str(random.randint(10,99))
    return code


def setup_window():
    global rig_frame

    win = ctk.CTk()
    win.geometry("800x600")
    win.title("parkee")
    win.iconbitmap("parking-sign_icon-icons.com_72642.ico")
    win.resizable(False,False)
    win.configure(fg_color="#FFFFFF")


    lef_frame = ctk.CTkFrame(win,width=200,height=585,bg_color="#ffffff",corner_radius=25)
    lef_frame.place(relx=0.01,rely=0.01)



    add_car_b = ctk.CTkButton(lef_frame,fg_color="#00ff00",text="i'm coming!",font=("Arial",20,"bold"),width=180,height=60,command=lambda: add_car(rig_frame))
    add_car_b.place(relx=0.05,rely=0.3)

    remove_car_b = ctk.CTkButton(lef_frame,fg_color="#00ff00",text="i'm leaving!",font=("Arial",20,"bold"),width=180,height=60,command=lambda: remove_car(rig_frame))
    remove_car_b.place(relx=0.05,rely=0.42)

    search_car_b = ctk.CTkButton(lef_frame,fg_color="#00ff00",text="i'm searching!",font=("Arial",20,"bold"),width=180,height=60,command=lambda: search_car(rig_frame))
    search_car_b.place(relx=0.05,rely=0.54)

    show_car_b = ctk.CTkButton(lef_frame,fg_color="#00ff00",text="show cars",font=("Arial",20,"bold"),width=180,height=60,command=lambda: show_all_codes(rig_frame))
    show_car_b.place(relx=0.05,rely=0.66)

    about_us = ctk.CTkLabel(lef_frame,text="developer :\n data_lover",width=100,height=20,font=("Arial",20,"bold"),bg_color="#2b2b2b")
    about_us.place(relx = 0.2,rely = 0.81)

    rig_frame = ctk.CTkFrame(win,width=570,height=585,bg_color="#ffffff",corner_radius=25)
    rig_frame.place(relx=0.27,rely=0.01)

    sfont = ctk.CTkFont(family="Coolvetica", size=38)

    label1 = ctk.CTkLabel(rig_frame,text="parkee.co",width=120,height=50,font=sfont,bg_color="#2b2b2b")
    label1.place(relx = 0.38,rely = 0.1)

    textbox = ctk.CTkTextbox(rig_frame,width=500,height=330,corner_radius=5,text_color="#ffffff",fg_color="#2b2b2b",font=("Arial",20,"bold"))
    textbox.place(relx = 0.05,rely = 0.3)

    welcome ="""
    this is an UI for parkee company and a space
    reservation for you and your car to have a 
    better day.                                        

    1. button 'i'm coming!' reserves your car in 
    a space in our parking lot.   
                                         
    2. button 'i'm leaving!' means that your   
    ready to leave.                 
                                         
    3. button 'show cars' shows all of the space
    we have. 
                                         
    4. button 'i'm searching!' helps you find 
    your car."""

    textbox.insert(0.0,welcome)
    textbox.configure(state="disabled")

    if not os.path.exists("space.json"):
        with open("space.json","w",encoding="utf-8") as f:
            data = {
    "A1": "",
    "A2": "",
    "A3": "",
    "A4": "",
    "A5": "",
    "A6": "",
    "A7": "",
    "A8": "",
    "A9": "",
    "A10": "",
    "B1": "",
    "B2": "",
    "B3": "",
    "B4": "",
    "B5": "",
    "B6": "",
    "B7": "",
    "B8": "",
    "B9": "",
    "B10": "",
    "C1": "",
    "C2": "",
    "C3": "",
    "C4": "",
    "C5": "",
    "C6": "",
    "C7": "",
    "C8": "",
    "C9": "",
    "C10": "",
    "D1": "",
    "D2": "",
    "D3": "",
    "D4": "",
    "D5": "",
    "D6": "",
    "D7": "",
    "D8": "",
    "D9": "",
    "D10": "",
    "E1": "",
    "E2": "",
    "E3": "",
    "E4": "",
    "E5": "",
    "E6": "",
    "E7": "",
    "E8": "",
    "E9": "",
    "E10": ""
}
            json.dump(data,f,indent=4)

    win.mainloop()


def destroy(list:list , rig_frame : ctk.CTkFrame):
    """destroy wiget"""
    i:ctk.CTk = None
    for i in list:
        i.destroy()

    sfont = ctk.CTkFont(family="Coolvetica", size=38)

    label1 = ctk.CTkLabel(rig_frame,text="parkee.co",width=120,height=50,font=sfont,bg_color="#2b2b2b")
    label1.place(relx = 0.38,rely = 0.1)

    textbox = ctk.CTkTextbox(rig_frame,width=500,height=330,corner_radius=5,text_color="#ffffff",fg_color="#2b2b2b",font=("Arial",20,"bold"))
    textbox.place(relx = 0.05,rely = 0.3)

    welcome ="""
    this is an UI for parkee company and a space
    reservation for you and your car to have a 
    better day.                                        

    1. button 'i'm coming!' reserves your car in 
    a space in our parking lot.   
                                         
    2. button 'i'm leaving!' means that your   
    ready to leave.                 
                                         
    3. button 'show cars' shows all of the space
    we have. 
                                         
    4. button 'i'm searching!' helps you find 
    your car."""

    textbox.insert(0.0,welcome)
    textbox.configure(state="disabled")


def destroys(master:ctk.CTk):
    """destroy wigets in master"""
    for w in master.winfo_children():
        w.destroy()


def add_car(rig_frame : ctk.CTkFrame):
    """add a car code to space"""

    destroys(rig_frame)

    code = build_code()

    label = ctk.CTkLabel(rig_frame,text="",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label.place(relx = 0.15,rely = 0.3)

    with open("space.json","r",encoding="utf-8") as f1:
        data:dict = json.load(f1)
        data_empty = []
        for i in data.keys():
            if data[i] == "":
                data_empty.append(i)
        if data_empty == []:
            label.configure(text=f"there is no space!!",text_color="#ff0000")
        else:
            space = random.choice(data_empty)
            data[space] = code
            label.configure(text=f"park your car({code}) in {space}")
            with open("space.json","w",encoding="utf-8") as f1:
                json.dump(data,f1,indent=4)
            with open("in&out.txt","r") as f2:
                inout = str(f2.read())
                if inout == "" :
                    with open("in&out.txt","w") as f3:
                        f3.write(f"\ncar({code}) has parked in {space} at {datetime.datetime.now()})")
                else :
                    with open("in&out.txt","w") as f3:
                        inout += f"\ncar({code}) has parked in {space} at {datetime.datetime.now()})"
                        f3.write(inout)


    close = ctk.CTkButton(rig_frame,fg_color="#ff0000",text="close",font=("Arial",29,"bold"),width=180,height=60,command=lambda : destroy([close,label],rig_frame))
    close.place(relx=0.35,rely=0.89)


def remove_car(rig_frame : ctk.CTkFrame):
    """take out car from space"""


    destroys(rig_frame)

    label1 = ctk.CTkLabel(rig_frame,text="enter your car code :: ",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label1.place(relx = 0.1,rely = 0.1)


    entry = ctk.CTkEntry(rig_frame,width = 430,height = 10,font=("Arial",27,"bold"),)
    entry.place(relx = 0.1,rely = 0.2)


    label2 = ctk.CTkLabel(rig_frame,text="",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label2.place(relx = 0.05,rely = 0.3)


    def enter_pressed():

        code = entry.get()
        with open("space.json","r",encoding="utf-8") as f1:
            data: dict = json.load(f1)

        if re.search(r"\d{2}\s+\w\s+\d{3}\s+\d{2}",code) is not None:
            for i in data.keys():
                if data[i] == code:
                    data[i] = ""
                    label2.configure(text_color="#ffffff",text=f"your car({code}) is out successfully")
                    with open("space.json","w",encoding="utf-8") as f1:
                        json.dump(data,f1,indent=4)
                    with open("in&out.txt","r") as f2:
                        inout = f2.read()
                        if inout == "" :
                            with open("in&out.txt","w") as f3:
                                f3.write(f"\ncar({code}) has got out at {datetime.datetime.now()})")
                        else :
                            with open("in&out.txt","w") as f3:
                                inout += f"\ncar({code}) has got out at {datetime.datetime.now()})"
                                f3.write(inout)
                    break
                else:
                    label2.configure(text="NOT FOUND!!",text_color="#ff0000")
        elif code == "all":
            for i in data.keys():
                data[i] = "" 
            with open("space.json","w",encoding="utf-8") as f1:
                json.dump(data,f1,indent=4)
            with open("in&out.txt","r") as f2:
                inout = f2.read()
                if inout == "" :
                    with open("in&out.txt","w") as f3:
                        f3.write(f"\nall of the cars have got out at {datetime.datetime.now()})")
                else :
                    with open("in&out.txt","w") as f3:
                        inout += f"\nall of the cars have got out at {datetime.datetime.now()})"
                        f3.write(inout)


        else:
            label2.configure(text="that's not a code",text_color="#ff0000")
            

    enter = ctk.CTkButton(rig_frame,height=30,width=5,text="done",text_color="#000000",font=("Arial",27,"bold"),fg_color="#00ff00",command=enter_pressed)
    enter.place(relx = 0.86, rely = 0.2)


    close = ctk.CTkButton(rig_frame,fg_color="#ff0000",text="close",font=("Arial",29,"bold"),width=180,height=60,command=lambda : destroy([label1,label2,entry,enter,close],rig_frame))
    close.place(relx=0.35,rely=0.89)
 

def show_all_codes(rig_frame : ctk.CTkFrame):
    """show space"""

    destroys(rig_frame)

    label1 = ctk.CTkLabel(rig_frame,text="show all codes :: ",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label1.place(relx = 0.1,rely = 0.1)

    textbox = ctk.CTkTextbox(rig_frame,width=350,height=250,corner_radius=5,text_color="#ffffff",)
    textbox.place(relx = 0.2,rely = 0.2)

    with open("space.json","r") as f:
        data: dict = json.load(f)

    yesno = []
    for i in data.keys():
        if data[i] == "":
            yesno.append("-")
        else:
            yesno.append("0")

    
    text = """   A      B      C      D      E """
    text += f"\n                     "
    text += f"\n1   {yesno[0]}      {yesno[10]}      {yesno[20]}      {yesno[30]}      {yesno[40]} "
    text += f"\n                     "
    text += f"\n2   {yesno[1]}      {yesno[11]}      {yesno[21]}      {yesno[31]}      {yesno[41]} "
    text += f"\n                     "
    text += f"\n3   {yesno[2]}      {yesno[12]}      {yesno[22]}      {yesno[32]}      {yesno[42]} "
    text += f"\n                     "
    text += f"\n4   {yesno[3]}      {yesno[13]}      {yesno[23]}      {yesno[33]}      {yesno[43]} "    
    text += f"\n                     "
    text += f"\n5   {yesno[4]}      {yesno[14]}      {yesno[24]}      {yesno[34]}      {yesno[44]} "  
    text += f"\n                     "
    text += f"\n6   {yesno[5]}      {yesno[15]}      {yesno[25]}      {yesno[35]}      {yesno[45]} "    
    text += f"\n                     "
    text += f"\n7   {yesno[6]}      {yesno[16]}      {yesno[26]}      {yesno[36]}      {yesno[46]} "    
    text += f"\n                     "
    text += f"\n8   {yesno[7]}      {yesno[17]}      {yesno[27]}      {yesno[37]}      {yesno[47]} "    
    text += f"\n                     "
    text += f"\n9   {yesno[8]}      {yesno[18]}      {yesno[28]}      {yesno[38]}      {yesno[48]} "    
    text += f"\n                     "
    text += f"\n10  {yesno[9]}      {yesno[19]}      {yesno[29]}      {yesno[39]}      {yesno[49]} "    

    textbox.insert(0.0,text) 
    textbox.configure(state="disabled")

    close = ctk.CTkButton(rig_frame,fg_color="#ff0000",text="close",font=("Arial",29,"bold"),width=180,height=60,command=lambda : destroy([label1,textbox,close],rig_frame))
    close.place(relx=0.35,rely=0.89)   


def search_car(rig_frame : ctk.CTkFrame):
    """search car place with code"""

    destroys(rig_frame)

    label1 = ctk.CTkLabel(rig_frame,text="enter your car code :: ",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label1.place(relx = 0.1,rely = 0.1)


    entry = ctk.CTkEntry(rig_frame,width = 430,height = 10,font=("Arial",27,"bold"),)
    entry.place(relx = 0.1,rely = 0.2)


    label2 = ctk.CTkLabel(rig_frame,text="",width=100,height=20,font=("Arial",27,"bold"),bg_color="#2b2b2b")
    label2.place(relx = 0.05,rely = 0.3)

    def enter_pressed():

        code = entry.get()
        with open("space.json","r",encoding="utf-8") as f1:
            data: dict = json.load(f1)

        if re.search(r"\d{2}\s+\w\s+\d{3}\s+\d{2}",code) is not None:
            for i in data.keys():
                if data[i] == code:
                    label2.configure(text=f"your car({code}) is on {i}",text_color="#ffffff")
                    break
                else:
                    label2.configure(text="NOT FOUND!!",text_color="#ff0000")
        else:
            label2.configure(text="that's not a code",text_color="#ff0000")

    enter = ctk.CTkButton(rig_frame,height=30,width=5,text="done",text_color="#000000",font=("Arial",27,"bold"),fg_color="#00ff00",command=enter_pressed)
    enter.place(relx = 0.86, rely = 0.2)


    close = ctk.CTkButton(rig_frame,fg_color="#ff0000",text="close",font=("Arial",29,"bold"),width=180,height=60,command=lambda : destroy([label1,label2,entry,enter,close],rig_frame))
    close.place(relx=0.35,rely=0.89)


setup_window()

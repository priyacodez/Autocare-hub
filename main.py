from tkinter import *
from tkinter import messagebox
import sqlite3

con=sqlite3.connect("database.db")
cur=con.cursor()

cur.execute("create table if not exists userinfo (user text, pwd text)")
cur.execute("create table if not exists bookings (user text, vehicle integer, service text)")
print("created")
con.commit()

root=Tk()
root.title("vehicle service center")
root.geometry("600x600")
bg_color = "#FFF0F5"
btn_color = "#EFA3B1"
root.configure(bg=bg_color)
box = Frame(root, bg="white")
box.place(relx=0.5, rely=0.6, anchor="center", width=350, height=400)
Label(root, text="AUTOCARE HUB", font=("Raleway", 21,"bold"), bg=bg_color, fg="#4A2C2A").pack(pady=(50,0))
Label(root, text="Smart service for smarter driving !", font=("Arial", 14), bg=bg_color, fg="#4A2C2A").pack(pady=(0,30))
Label(root, text="Login", font=("Arial", 23,"bold"), bg="white", fg="#4A2C2A").pack(pady=(50,0))


def signup():
    
    win=Toplevel(root)
    win.geometry("400x300")
    win.configure(bg=bg_color)
    Label(win, text="USERNAME",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=20)
    user=Entry(win)
    user.pack()
    Label(win, text="PASSWORD",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=30)
    pwd=Entry(win,show="*")
    pwd.pack()
    def sub():
      u=user.get() 
      p=pwd.get()
      cur.execute("select * from userinfo where user=? and pwd=?",(u,p))
      res=cur.fetchone()  
      if res:
        messagebox.showinfo("info", "Account already exists")
        win.destroy()
      else:
        cur.execute("insert into userinfo values(?,?)", (user.get(), pwd.get()))
        con.commit()
        messagebox.showinfo("Success", "Account created successfully")
        win.destroy()
        
    Button(win, text="SUBMIT",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=sub).pack(pady=20)
    



def signin():
     
    win=Toplevel(root)
    win.geometry("400x300")
    win.configure(bg=bg_color)
    Label(win, text="USERNAME",font=("Arial", 16), bg=bg_color, fg="#4A2C2A").pack(pady=20)
    user=Entry(win)
    user.pack()
    Label(win, text="PASSWORD",font=("Arial", 16), bg=bg_color, fg="#4A2C2A").pack(pady=30)
    pwd=Entry(win,show="*")
    pwd.pack()
    def check():
      u=user.get() 
      p=pwd.get()
      cur.execute("select * from userinfo where user=? and pwd=?",(u,p))
      res=cur.fetchone()
      if res:
        messagebox.showinfo("Success", "Login successful")
        win.destroy()
        menu(root,u)
      else:
        messagebox.showerror("error","wrong info")
        
    Button(win, text="LOGIN",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=check).pack(pady=20)
        
def menu(root,user):
    win2=Toplevel(root)
    win2.geometry("600x600")
    win2.configure(bg=bg_color)
    def booking():
           win3=Toplevel(win2)
           win3.geometry("600x600")
           win3.configure(bg=bg_color)
           Label(win3, text="USERNAME",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=20)
           user=Entry(win3)
           user.pack()
           Label(win3, text="VEHICLE NO",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=30)
           vehicle=Entry(win3)
           vehicle.pack()
           Label(win3, text="SERVICE TYPE",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=30)
           service=Entry(win3)
           service.pack()
           def sub():
             u=user.get() 
             v=vehicle.get()
             s=service.get()
             cur.execute("select * from bookings where user=? and vehicle=? and service=?",(u,v,s))
             res=cur.fetchone()  
             if res:
               messagebox.showinfo("info", "Already booked")
               win3.destroy()
             else:
               cur.execute("insert into bookings values(?,?,?)", (user.get(), vehicle.get(), service.get()))
               con.commit()
               messagebox.showinfo("Success", "service booked succesfully")
               win3.destroy()
        
           Button(win3, text="SUBMIT",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=sub).pack(pady=20)
    


    def history():
        win4=Toplevel(win2)
        win4.configure(bg=bg_color)
        win4.geometry("400x300")
        cur.execute("SELECT * FROM bookings WHERE user=?",(user,))
        data=cur.fetchall()
        if data:
          for row in data:
             Label(win4, text="HISTORY",bg=bg_color, fg="#4A2C2A",font=("Arial", 17,"bold")).pack(pady=(20,20))
             Label(win4, text=str(row),bg=bg_color, fg="#4A2C2A").pack(pady=(10,0))
        else:
             Label(win4, text="No records found", bg=bg_color, fg="#4A2C2A", font=("Arial", 12)).pack(pady=20)

        def back():
                win4.destroy()
                
        Button(win4, text="BACK",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=back).pack(pady=40)


        

    def cancel_booking():
         win5=Toplevel(win2)
         win5.geometry("600x600")
         win5.configure(bg=bg_color)
         Label(win5, text="USERNAME",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=(80,20))
         user=Entry(win5)
         user.pack()
         Label(win5, text="VEHICLE NO",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=(40,20))
         vehicle=Entry(win5)
         vehicle.pack()
         Label(win5, text="SERVICE TYPE",font=("Arial", 16),bg=bg_color, fg="#4A2C2A").pack(pady=(20,20))
         service=Entry(win5)
         service.pack()
         def remove():
             u=user.get()
             v=vehicle.get()
             s=service.get()
             cur.execute("select * from bookings where user=? and vehicle=? and service=?",(u,v,s))
             res=cur.fetchone()
            
             if res:
                 ask = messagebox.askyesno("Confirm", "Do you want to cancel this booking?")
                 if ask:
                    cur.execute("DELETE FROM bookings WHERE user=? AND vehicle=? AND service=?",(u, v, s))
                    con.commit()
                    messagebox.showinfo("info", "booking cancelled succesfully")
                    win5.destroy()
             
                 else:
                   messagebox.showerror("error", "booking not cancelled")
                   win5.destroy()

             else:
                 
                messagebox.showerror("error", "bookings not found")
                win5.destroy()


         def back():
                win5.destroy()
                
         Button(win5, text="SUBMIT",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=remove).pack(pady=40)
         Button(win5, text="BACK",bg=btn_color, fg="#4A2C2A",font=("Arial", 12), width=14, height=2, command=back).pack(pady=10)



         
    def logout():
         win2.destroy()

        
    Button(win2, text="BOOKING",bg=btn_color, fg="#4A2C2A", font=("Arial", 14), width=16, height=2, command=booking).pack(pady=(80,20))
    Button(win2, text="HISTORY",bg=btn_color, fg="#4A2C2A", font=("Arial", 14), width=16, height=2,command=history).pack(pady=(40,20))
    Button(win2, text="CANCEL BOOKING",bg=btn_color, fg="#4A2C2A", font=("Arial", 14), width=16, height=2, command=cancel_booking).pack(pady=40)
    Button(win2, text="LOGOUT",bg=btn_color, fg="#4A2C2A", font=("Arial", 14), width=16, height=2, command=logout).pack(pady=(20,20))



Button(root, text="SIGN UP", font=("Arial", 14), width=16, height=2,bg=btn_color, fg="#4A2C2A", command=signup).pack(pady=(50,20))
Button(root, text="SIGN IN", font=("Arial", 14), width=16, height=2, bg=btn_color, fg="#4A2C2A", command=signin).pack(pady=(10,20))
Button(root, text="EXIT", font=("Arial", 14), width=16, height=2,bg=btn_color, fg="#4A2C2A", command=root.destroy).pack(pady=(10,0))


root.mainloop()

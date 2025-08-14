from tkinter import* 
from tkinter import messagebox
def login():
    UserName=entry1.get()
    password=entry2.get()
    email=entry3.get()
    if UserName=="" and password=="" :
        messagebox.showerror("login",'pls input something')
    elif UserName=="fru"and password=="123":
        messagebox.showinfo('login',"login success")
        window.destroy()
        Gaming=Tk()
        Gaming.configure(bg="cyan4")
        label4=Label(Gaming,text="GAMING HUB BABY\n-Fru Neba a.k.a master\n -Marshall the student\n -chijioke the apprentice\n -Rayan the lost gamer\n",font=("Arial black",45),bg='grey')
        label4.place(x=300, y=100)
    else: messagebox.showerror('incorrect username and password','pls try agin')
window=Tk()
window.configure(bg='cyan4')
window.geometry("3000x8000")
window.title("login page")
global entry1
global entry2
global entry3
label1=Label(window, text="Login page",bg='cyan4',fg='dark blue',font=('segoe script',45))
label1.place(x=500, y=20)

label2=Label(window,text="UserName:",font=("Arial black",20),bg="cyan4",fg="gold")
label2.place(x=310, y=190)

label3=Label(window,text="Password:",font=("Arial black",20),bg="cyan4",fg="WHITE")
label3.place(x=310, y=265)

label3=Label(window,text="Email:",font=("Arial black",20),bg="cyan4",fg="gold")
label3.place(x=310, y=340)

entry1 =Entry(window, font=('Arial black',20))
entry1.place(x=600, y=190)

entry2 =Entry(window, font=('Arial black',20),show="*")
entry2.place(x=600, y=265)

entry3 =Entry(window, font=('Arial black',20))
entry3.place(x=600, y=340)

button=Button(window,text="Login",bg="green",font=("segoe script",20),fg="black",bd=15,command=login)
button.place(x=650, y=450)



window.mainloop()

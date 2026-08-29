from tkinter import *
from PIL import Image,ImageTk
from tkinter import font
from tkinter import messagebox
import mysql.connector
from database_config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
import random

mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER, passwd=DB_PASSWORD, database=DB_NAME)
mycursor=mydb.cursor()
cost=0
mycursor.execute("select * from bill_number")
result1 = mycursor.fetchall()
print(result1)
bill_no=result1[0][0]
bill_no+=1
print(bill_no)
temp=0


def on_enter(event):
    event.widget.config(bg='white')
    event.widget.config(fg='black')
    event.widget.config(cursor="hand2")
def on_leave(event):
    event.widget.config(bg='black')
    event.widget.config(fg='beige')
    event.widget.config(cursor="")


def on_ent(event):
    event.widget.config(bg='white')
    event.widget.config(fg='black')
    event.widget.config(cursor="hand2")
def on_lv(event):
    event.widget.config(bg='#505050')
    event.widget.config(fg='beige')
    event.widget.config(cursor="")

root=Tk()
num_people_var=IntVar()

root.geometry("400x400")
f1=Frame(root,bg="Black", width=20, height=30)
f1.pack(side=TOP, fill=X)
 
f2=Frame(root,bg="#505050", width=20, height=100)
f2.place(y=30, relwidth=1)

p1=Image.open("bgimg4.png")
y = p1.resize((1550, 690), Image.LANCZOS)
a = ImageTk.PhotoImage(y)

picture = Label(root, image=a)
picture.place(x=0, y=100)

l1=Label(picture, text="Journey Genie:", font=("Times", "27","italic"),
         bg="azure", fg="black").place(x=650, y=500)
l2=Label(picture, text="Where every trip is a story waiting to be told",
         font=("Times", "27","italic"), bg="azure", fg="black").place(x=470, y=550)
#SEARCH BAR
search_icon = Image.open("search2.jpg")
search_resized_icon = search_icon.resize((30, 30), Image.LANCZOS)
search_img = ImageTk.PhotoImage(search_resized_icon)
search_entry = Entry(picture, width=40, font=("Arial", 16), highlightthickness=2, highlightcolor="white", highlightbackground="black")
search_entry.place(x=600, y=20)
 
def perform_search():
    search_term = search_entry.get()
    print("Search term entered:", search_term)

search_button = Button(picture, image=search_img, border=0, bg="black",
                       command=perform_search)
search_button.place(x=600, y=20)

#LOGIN\REGISTER PAGE
def login():
    popup = Toplevel(root)
    popup.geometry("500x300")
    popup.title("Login")
    p2 = Image.open("backgroundimg.jpg")
    y = p2.resize((500, 300), Image.LANCZOS)
    a = ImageTk.PhotoImage(y)
    picture = Label(popup, image=a)
    picture.place(relwidth=1, relheight=1)
    Button(picture, text="I am a Traveller", command=lambda:reg(popup)).place(x=400,y=50, anchor="n")
    Button(picture, text="I am an Employee", command=lambda:log(popup)).place(relx=0.8, rely=1.0, anchor="s", y=-150)
    popup.bg_image = a
 
def reg(popup):
    popup.withdraw()
    popup2 = Toplevel(root)
    popup2.geometry("450x450")
    popup2.title("TRAVELLER")
    p2 = Image.open("backgroundimg4.jpg")
    y = p2.resize((450, 450), Image.LANCZOS)
    a = ImageTk.PhotoImage(y)
    picture = Label(popup2, image=a)
    picture.place(relwidth=1, relheight=1)
    Button(picture, text="REGISTER", command=lambda:open_register_traveller(popup2)).place(relx=0.5, rely=0.5, anchor="center", y=-40)
    Button(picture, text="LOGIN", command=lambda:fetch_user_details(popup2)).place(relx=0.5, rely=0.5, anchor="n", y=-140)
    popup2.bg_image = a

def log(popup):
    popup.withdraw()
    popup3 = Toplevel(root)
    popup3.geometry("390x450")
    popup3.title("EMPLOYEE")
    p2 = Image.open("backgroundimg3.jpg")
    y = p2.resize((450, 450), Image.LANCZOS)
    a = ImageTk.PhotoImage(y)
    picture = Label(popup3, image=a)
    picture.place(relwidth=1, relheight=1)
    Button(picture, text="REGISTER",command=lambda:open_register_employee(popup3),bg="black",fg="white").place(relx=0.5, rely=0.5, anchor="center", y=-40)
    Button(picture, text="LOGIN", command=lambda:fetch_user_details(popup),bg="black",fg="white").place(relx=0.5, rely=0.5, anchor="center", y=40)
    popup3.bg_image = a

#TRAVELLER REGISTER PAGE

def open_register_traveller(popup2):
    popup2.withdraw()
    popup1 = Toplevel(root)
    popup1.geometry("500x350")
    popup1.title("Register as a traveller")
    popup_frame1 = Frame(popup1, bg="cadetblue", width=500, height=300)
    popup_frame1.pack(pady=50)

    Label(popup_frame1, text="NAME", font=("Arial", 12), bg="cadetblue").place(x=5, y=10)
    myentry1=Entry(popup_frame1, width=40)
    myentry1.place(x=80,y=10)

    Label(popup_frame1, text="EMAIL ID", font=("Arial", 12), bg="cadetblue").place(x=5, y=40)
    myentry2=Entry(popup_frame1, width=40)
    myentry2.place(x=80,y=40)

    Label(popup_frame1, text="Password", font=("Arial", 12), bg="cadetblue").place(x=5, y=70)
    myentry3=Entry(popup_frame1, width=40 , show = "*")
    myentry3.place(x=80,y=70)

    Label(popup_frame1, text="DOB", font=("Arial", 12), bg="cadetblue").place(x=5, y=100)
    myentry4=Entry(popup_frame1, width=40)
    myentry4.place(x=80,y=100)

    Label(popup_frame1, text="Ph no.",font=("Arial", 12), bg="cadetblue").place(x=5, y=140)
    myentry5=Entry(popup_frame1, width=40)
    myentry5.place(x=80,y=140)
    Label(popup_frame1, text="GENDER", font=("Arial", 12), bg="cadetblue").place(x=5, y=180)

    gender_var = StringVar(value="Male")
    Radiobutton(popup_frame1, text="MALE",
                variable=gender_var,value="Male").place(x=80, y=170)
    Radiobutton(popup_frame1, text="FEMALE", variable=gender_var,
                value="Female").place(x=160, y=170)
    Radiobutton(popup_frame1, text="OTHERS", variable=gender_var,
                value="Others").place(x=250, y=170)
    Button(popup_frame1, text="REGISTER",command=lambda: logintrav(myentry1, myentry2, myentry3, myentry4, myentry5, gender_var.get())).place(relx=0.5, rely=1.0, anchor="s", y=-5)

def logintrav(myentry1, myentry2, myentry3, myentry4, myentry5, gender):
    a=myentry1.get()
    b=myentry2.get()
    c=myentry3.get()
    d=myentry4.get()
    e=myentry5.get()
    if not a or not b or not c or not d or not e:
        messagebox.showerror("Input Error", "Data can't be empty")

    elif not all(char.isalpha() or char.isspace() for char in a):
        messagebox.showerror("Input Error", "Name can only contain letters.")
    elif not b.endswith("@gmail.com"):
        messagebox.showerror("Input Error", "Invalid email address.")
    elif e.isalpha():
        messagebox.showerror("Input Error", "phone number can only contain numbers")
    elif len(e)!=10:
        messagebox.showerror("Input Error", "invalid phone number")
    else:
        messagebox.showinfo("Success", "Your data has been submitted!")

        mycursor.execute("INSERT INTO travellers VALUES (%s, %s, %s,%s, %s,%s)",(a,b,c,d,e, gender))
        mydb.commit()

root.deiconify()
 
#EMPLOYEE REGISTER PAGE

def open_register_employee(popup3):
    popup3.withdraw()

    popup4 = Toplevel(root)
    popup4.geometry("550x400")
    popup4.title("Register as a employee")
    popup_frame4 = Frame(popup4, bg="cadetblue", width=550, height=400)
    popup_frame4.pack(pady=50)

    Label(popup_frame4, text="NAME", font=("Arial", 12), bg="cadetblue").place(x=5, y=10)
    myentry1=Entry(popup_frame4, width=40)
    myentry1.place(x=140,y=10)

    Label(popup_frame4, text="EMAIL ID", font=("Arial", 12), bg="cadetblue").place(x=5, y=40)
    myentry2=Entry(popup_frame4, width=40)
    myentry2.place(x=140,y=40)

    Label(popup_frame4, text="Password", font=("Arial", 12), bg="cadetblue").place(x=5, y=70)
    myentry3=Entry(popup_frame4,show="*", width=40)
    myentry3.place(x=140,y=70)

    Label(popup_frame4, text="DOB", font=("Arial", 12), bg="cadetblue").place(x=5, y=100)
    myentry4=Entry(popup_frame4, width=40)
    myentry4.place(x=140,y=100)

    Label(popup_frame4, text="Ph no.",font=("Arial", 12), bg="cadetblue").place(x=5, y=140)
    myentry5=Entry(popup_frame4, width=40)
    myentry5.place(x=140,y=140)

    Label(popup_frame4, text="Salary expected",font=("Arial", 12), bg="cadetblue").place(x=5, y=170)
    myentry6=Entry(popup_frame4, width=40)
    myentry6.place(x=140,y=170)

    Label(popup_frame4, text="GENDER", font=("Arial", 12), bg="cadetblue").place(x=5, y=200)
    male_checkbox = Checkbutton(popup_frame4, text="MALE")
    male_checkbox.place(x=140, y=200)

    genderr_var = StringVar(value="Male")

    Radiobutton(popup_frame4, text="MALE", variable=genderr_var, value="Male").place(x=140, y=200)
    Radiobutton(popup_frame4, text="FEMALE", variable=genderr_var, value="Female").place(x=280, y=200)
    Radiobutton(popup_frame4, text="OTHERS", variable=genderr_var, value="Others").place(x=420, y=200)

    Button(popup_frame4, text="REGISTER", command=lambda: loginemp(myentry1, myentry2, myentry3, myentry4, myentry5, myentry6, genderr_var.get())).place(relx=0.5, rely=1.0, anchor="s", y=-25)




def loginemp(myentry1, myentry2, myentry3, myentry4, myentry5, myentry6, genderr):
    i=myentry1.get()
    j=myentry2.get()
    k=myentry3.get()
    l=myentry4.get()
    m=myentry5.get()
    n=myentry6.get()

    if not i or not j or not k or not l or not m or not n:
        messagebox.showerror("Input Error", "Data can't be empty")
    elif not all(char.isalpha() or char.isspace() for char in i):
        messagebox.showerror("Input Error", "Name can only contain letters.")
    elif not j.endswith("@gmail.com"):
        messagebox.showerror("Input Error", "Invalid email address.")
    elif m.isalpha():
        messagebox.showerror("Input Error", "phone number can only contain numbers")
    elif len(m)!=10:
        messagebox.showerror("Input Error", "invalid phone number")

    else:
        messagebox.showinfo("Success", "Your data has been submitted!")


        mycursor.execute("INSERT INTO employee VALUES (%s, %s, %s,%s, %s, %s, %s)", (i,j,k,l,m,genderr,n))
        mydb.commit()




root.deiconify()
 
#LOGIN PAGE

def fetch_user_details(popup2):
    popup2.withdraw()

    login_popup = Toplevel(root)
    login_popup.geometry("450x450")
    login_popup.title("Login")
    p2 = Image.open("backgroundimg0.jpg")
    y = p2.resize((450, 450), Image.LANCZOS)
    a = ImageTk.PhotoImage(y)
    picture = Label(login_popup, image=a)
    picture.place(relwidth=1, relheight=1)

    Label(picture, text="Enter your email:", font=("Arial", 12)).place(relx=0.15, rely=0.6, anchor="n")
    email_entry = Entry(picture, width=38)
    email_entry.place(relx=0.7, rely=0.6, anchor="n")


    Label(picture, text="Enter your password:", font=("Arial", 12)).place(relx=0.18, rely=0.7, anchor="n")
    password_entry = Entry(picture, show='*', width=38)
    password_entry.place(relx=0.7, rely=0.7, anchor="n")

    Button(picture, text="LOGIN", command=lambda:process_email(email_entry.get(), password_entry.get(), login_popup)).place(relx=0.5, rely=0.8, anchor="n")
    login_popup.bg_image=a

def process_email(email, password, login_popup):
    if not email or not password:
        messagebox.showerror("Input Error", "Please enter both email and password.")
        return
    try:
        mycursor.execute("SELECT name FROM travellers WHERE Email_id = %s AND password = %s",
                         (email, password))
        result = mycursor.fetchone()

        if result:
            messagebox.showinfo("Login Success", f"Welcome{result[0]}!")
            login_popup.destroy()
            return
        mycursor.execute("SELECT name FROM employee WHERE email_id = %s AND password = %s",
                         (email, password))
        result = mycursor.fetchone()

        if result:
            messagebox.showinfo("Login Success", f"Welcome{result[0]}!")
            show_main_page()
            return

            messagebox.showerror("Login Error", "Invalid email or password.")
    except mysql.connector.Error as err: messagebox.showerror("Database Error", f"Could not fetchdetails: {str(err)}")

#ASSIGNING PACKAGE TO EMPLOYEE
def show_main_page():
    """Display the main page for employee details."""
    pt = Toplevel(root)
    pt.geometry("500x500")
    pt.title("Journey Genie - Employee Details")

    title_label = Label(pt, text="Employee Details", font=("Helvetica", 16, "bold"))
    title_label.pack(pady=10)

    Label(pt, text="Employee ID (Email ID):").pack()
    id_entry = Entry(pt, width=30)
    id_entry.pack()

    Label(pt, text="Role:").pack()
    role_var = StringVar(value="Driver")
    role_dropdown = OptionMenu(pt, role_var, "Driver", "Guide", "Manager", "Other")
    role_dropdown.pack()

    Label(pt, text="Location (Current):").pack()
    location_entry = Entry(pt, width=30)
    location_entry.pack()

    Button(pt, text="Next", bg="blue", fg="white",
           command=lambda: show_trip_page(pt, id_entry.get().strip(),role_var.get(),
                                          location_entry.get().strip(),)).pack(pady=20)

def show_trip_page(pt, emp_id, role, location):
    """Display the trip assignment page."""
    if not emp_id or not location:
        messagebox.showerror("Input Error", "Please fill in all fields.")
        return

    employee_details.update({ "id": emp_id,"role": role, "location": location,})

    for widget in pt.winfo_children(): widget.destroy()

    title_label = Label(pt, text="Assign Trip Package", font=("Helvetica", 16, "bold"))
    title_label.pack(pady=10)

    details_text = ( f"ID: {emp_id}\n"f"Role: {role}\n" f"Location: {location}\n")

    Label(pt, text=details_text, font=("Helvetica", 12), justify="left").pack(pady=10)
    result_label = Label(pt, text="", font=("Helvetica", 12), wraplength=400, justify="center")
    Button(pt, text="Assign Trip Package", bg="green", fg="white", command=lambda: assign_package(result_label)).pack(pady=20)
    result_label.pack(pady=10)

    Button(pt, text="Ok", bg="gray", fg="white", command=pt.destroy).pack(pady=10)



def assign_package(result_label):
    """Assign a random trip package to the employee."""
    selected_package = random.choice(trip_packages)
    result_label.config(
        text=f"ID: {employee_details['id']} has been assigned to:\n{selected_package}")
 

trip_packages = [
"GOLDEN TRIANGLE\nDuration: 6 days/5 nights\nDestination: Delhi, Agra, Jaipur\nSalary(per day):250",
"HIMALAYAN ADVENTURE\nDuration: 10 days/9 nights\nDestination: Shimla, Manali, Dharamshala, Amritsar\nSalary(per day):250",
"UTTARAKHAND PILGRIMAGE\nDuration: 8 days/7 nights\nDestination: Haridwar, Rishikesh, Kedarnath, Badrinath\nSalary(per day):250",
"GOA BEACH GATEWAY\nDuration: 4 days/3 nights\nDestination: Goa\nSalary(per day):250",
"ANDAMAN ISLAND GATEWAY\nDuration: 6 days/5 nights\nDestination: Port Blair, Havelock Island\nSalary(per day):250",
"KARNATAKA WILDLIFE ADVENTURE\nDuration: 7 days/6 nights\nDestination: Bengaluru, Mysore, Bandipur, Nagarhole\nSalary(per day):250",
"JAMMU AND KASHMIR SCENIC BEAUTY\nDuration: 8 days/7 nights\nDestination: Srinagar, Gulmarg, Sonmarg, Katra",
"LADAKH ADVENTURE\nDuration: 10 days/9 nights\nDestination: Leh, Nubra Valley, Pangong Lake"
]
employee_details = {}
 
#CUSTOMIZE PACKAGE
def premium_services():
    premium_window = Toplevel(root)
    premium_window.title("Premium Package")
    premium_window.geometry("500x500")
    premium_window.configure(bg="#DEB887")
    services = [
        ("5-Star Hotel Room", 7000), ("AC Bus", 500),
        ("Private Car", 800), ("Swimming Pool Access", 300), ("Gym Access", 100),
        ("Pet services", 1500),
        ("Emergency Kit", 900),
        ("Spa Services", 2500),
        ("Laundry service", 400), ("Food and Beverage", 1500),
        ("Private Movie Screenings", 3000), ("Indoor/Outdoor Games", 250),
    ]

    label =Label(premium_window, text="You will receive the following Premium services:", font=("Helvetica", 12), bg="#DEB887")
    label.pack(pady=10)

    global cost
    totalcost=18750
    cost+=totalcost

    for service, price in services:
        label = Label(premium_window, text=f"{service} - ₹{price}", font=("Helvetica", 10), bg="#DEB887")
        label.pack(pady=5)

    def confirm_premium():
        confirmation = messagebox.askquestion("Confirm", "Are you sure?")

        if confirmation == "yes":
            messagebox.showinfo("Customization Successful", "You have successfully chosen the Premium Packages!")
            premium_window.destroy()
        else:
            premium_window.destroy()

    confirm_button =Button(premium_window, text="Confirm", command=bill_window)
    confirm_button.pack(pady=20)

def customize_services():
    customize_window = Toplevel(root)
    customize_window.title("Customize Your Package")
    customize_window.geometry("400x200")
    customize_window.configure(bg="#ADD8E6")

    label = Label(customize_window, text="Choose between Transport and Hotel services:", font=("Helvetica", 12), bg="#ADD8E6")
    label.pack(pady=10)

    def choose_transport():
        transport_services = [
            ("AC Bus", 500),
            ("Non-AC Bus", 300),
            ("Private Car", 800),
        ]
        show_transport_options(transport_services)

    def choose_hotel():
        hotel_services = [
            ("Swimming Pool", 150),
            ("Room Service", 250),
            ("Gym Access", 100),
            ("Three-course meal", 100),
            ("Pet services", 1500),
            ("Emergency Kit", 900),
            ("Spa Services", 2500),
            ("Laundry service", 400),
            ("Private Movie Screenings", 3000),
            ("Personal decors", 2500),
            ("Indoor/Outdoor Games", 250),
        ]
        show_hotel_services(hotel_services)

    transport_button = Button(customize_window, text="Transport", command=choose_transport)
    transport_button.pack(pady=10)

    hotel_button = Button(customize_window, text="Hotel", command=choose_hotel)
    hotel_button.pack(pady=10)




def show_transport_options(transport_services):
    transport_window = Toplevel(root)
    transport_window.title("Transport")
    transport_window.geometry("300x300")
    transport_window.configure(bg="#FFB6C1")

    label = Label(transport_window, text="Choose your transport:",
                  font=("Helvetica", 12), bg="#FFB6C1")
    label.pack(pady=10)

    transport_var = StringVar(value="")

    for service, price in transport_services:
        transport_radio = Radiobutton(transport_window,
                                      text=f"{service} - ₹{price}",
                                      variable=transport_var, value=service,
                                      font=("Helvetica", 10),bg="#FFB6C1",
                                      indicatoron=0)
        transport_radio.pack(pady=5)

    def next_step():
        if transport_var.get():
            messagebox.showinfo("Selection", f"You selected{transport_var.get()}.")
            transport_window.destroy()
            ask_for_hotel()
        else:
            messagebox.showwarning("No Selection", "Please select before proceeding.")

    next_button = Button(transport_window, text="Next", command=next_step)
    next_button.pack(pady=20)




def ask_for_hotel():
    hotel_window =Toplevel(root)
    hotel_window.title("Hotel")
    hotel_window.geometry("500x500")
    hotel_window.configure(bg="#FFD700")

    label = Label(hotel_window, text="Would you like to choose a hotel package?", font=("Helvetica", 12), bg="#FFD700")
    label.pack(pady=10)

    def choose_hotel_services():
        hotel_services = [
            ("Swimming Pool", 150),
            ("Gym Access", 100),
            ("Three-course meal", 100),
            ("Pet services", 1500),
            ("Emergency Kit", 900),
            ("Spa Services", 2500),
            ("laundry service", 400),
            ("Private Movie Screenings", 3000),
            ("Personal decors", 2500),
            ("Indoor/Outdoor Games", 250),
        ]
        show_hotel_services(hotel_services)

    hotel_yes_button =Button(hotel_window, text="Yes, I want hotel services", command=choose_hotel_services)
    hotel_yes_button.pack(pady=10)

    hotel_no_button = Button(hotel_window, text="No, I don't want hotel services", command=hotel_window.destroy)
    hotel_no_button.pack(pady=10)




def show_hotel_services(hotel_services):
    hotel_window = Toplevel(root)
    hotel_window.title("Hotel Package")
    hotel_window.geometry("300x500")
    hotel_window.configure(bg="#F0FFF0")

    label = Label(hotel_window, text="Choose your services:", font=("Helvetica", 12), bg="#F0FFF0")
    label.pack(pady=10)

    selected_services = []

    def toggle_service(service):
        if service in selected_services:
            selected_services.remove(service)
        else:
            selected_services.append(service)

    for service, price in hotel_services:
        service_check = Checkbutton(hotel_window, text=f"{service} -₹{price}", font=("Helvetica", 10), bg="#F0FFF0", command=lambda s=service: toggle_service(s))
        service_check.pack(pady=5)




    def confirm_services():
        if selected_services:
            total_price = sum(price for service,
                              price in hotel_services if service in selected_services)

            confirmation = messagebox.askquestion("Confirm", f"Are you sure you? : {', '.join(selected_services)}? Total Price: ₹{total_price}")
          
            if confirmation == "yes":
                global cost
                cost+=total_price
                bill_window()
            else:
                hotel_window.destroy()
        else:
            messagebox.showwarning("No Selection", "Please select at least one before confirming.")

    confirm_button =Button(hotel_window, text="Confirm Hotel Services", command=confirm_services)
    confirm_button.pack(pady=20)




def main_options():
    main_window = Toplevel(root)
    main_window.title("Package Options")
    main_window.geometry("400x200")
    main_window.configure(bg="#F5DEB3")

    label = Label(main_window, text="Would you like to choose Premium or Customize?", font=("Helvetica", 12), bg="#F5DEB3")
    label.pack(pady=10)

    def premium():
        premium_services()

    def customize():
        customize_services()

    premium_button = Button(main_window, text="Premium Package", command=premium)
    premium_button.pack(pady=10)

    customize_button = Button(main_window, text="Customize Package", command=customize)
    customize_button.pack(pady=10)




def customization():
    app = Tk()
    app.title("Customize Package")
    app.geometry("400x300")
    app.configure(bg="#F5F5DC")

    heading_label = Label(app, text="Welcome to the Customization Page", font=("Helvetica", 16, "bold"), bg="#F5F5DC")
    heading_label.pack(pady=20)

    description_label = Label(app, text="Would you like to customize your package?", wraplength=350, justify="center", bg="#F5F5DC")
    description_label.pack(pady=10)

    customize_button = Button(app, text="Start Customizing", font=("Helvetica", 12), bg="green", fg="white", command=main_options)
    customize_button.pack(pady=20)

    cancel_button = Button(app, text="Cancel", font=("Helvetica", 12), bg="red", fg="white", command=app.quit)
    cancel_button.pack(pady=10)

#TRAVEL DETAILS

def save_to_database():
    """Save the traveler details to the database."""
    global traveler_details_list

    '''if not traveler_details_list:
       messagebox.showinfo("Info", "No traveler details to save!")
       return'''
    for name, age, phone in traveler_details_list:
        mycursor.execute("INSERT INTO trav_details (Name, Age, Phone_Number, bill_no) VALUES (%s, %s, %s,%s)",(name, age, phone, bill_no))
        mycursor.execute("truncate table bill_number")
        mycursor.execute("insert into bill_number values (%s)", [bill_no])
        print(bill_no)
    mydb.commit()



    confirm = messagebox.askyesno("Confirm Save", "Do you want to customize the details?")
    if confirm:
        customization()

    else:
        bill_window()
 
def traveller_details():
    global pt2
    pt2 = Toplevel(root)
    pt2.geometry("500x500")
    pt2.title("Traveller Details")

    global num_people_var, entry_frames, input_frame, details_frame, traveler_details_list
    entry_frames = []
    traveler_details_list = []

    num_people_var = IntVar(value=1)
    num_people_frame = Frame(pt2, bg="#d9f2e6", padx=10, pady=10)
    num_people_frame.pack(pady=20)

    Label(
        num_people_frame,
        text="Enter Number of Travelers:", bg="#d9f2e6",
        fg="#004d33",
        font=("Arial", 12, "bold")
        ).grid(row=0, column=0, padx=5, pady=5)

    Entry(num_people_frame, textvariable=num_people_var, font=("Arial", 12)).grid(row=0, column=1, padx=5, pady=5)
    Button( num_people_frame, text="Submit", font=("Arial", 12, "bold"), bg="#009973",
            fg="white",command=lambda: setup_entries(num_people_frame)
            ).grid(row=0, column=2, padx=5, pady=5)

def setup_entries(num_people_frame):
    global entry_frames, input_frame, details_frame, traveler_details_list, cost

    cost=cost*num_people_var.get()
    print(cost)

    num_people = num_people_var.get()
    if num_people < 1:
        messagebox.showerror("Error", "Number of travelers must be at least 1!")
        return
    num_people_frame.destroy()

    input_frame = Frame(pt2, bg="#d9f2e6", bd=2, relief="groove")
    input_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=10)

    details_frame = Frame(pt2, bg="#f2e6d9", bd=2, relief="groove")
    details_frame.pack(side=RIGHT, fill=BOTH, expand=True, padx=10,pady=10)
    Label(
        input_frame, text="Traveler Details", bg="#d9f2e6", fg="#004d33",
        font=("Arial", 14, "bold")).pack(pady=10)

    button_frame = Frame(input_frame, bg="#d9f2e6")
    button_frame.pack(pady=10)
    Button(button_frame, text="Add", font=("Arial", 10, "bold"), bg="#007a5e", fg="white",
           command=lambda: add_person(input_frame,"0")).grid(row=0, column=0, padx=5)
    Button(button_frame, text="Delete", font=("Arial", 10, "bold"), bg="#b32400", fg="white",
           command=delete_person).grid(row=0, column=1, padx=5)
    Button(button_frame, text="Save", font=("Arial", 10, "bold"), bg="#009973", fg="white",
           command=save_details).grid(row=0, column=2, padx=5)

    Button(input_frame, text="Submit", font=("Arial", 12, "bold"), bg="#004d99", fg="white",
           command=save_to_database).pack(pady=10)
    for i in range(num_people):
            add_person(input_frame,"1")

def add_person(parent_frame, status):
    if status== "0":
        global cost, num_people_var, temp
        c_num=num_people_var.get()
        temp=cost/num_people_var.get()

        print(temp)
        cost+=temp
        num_people_var.set(c_num+1)

    person_num = len(entry_frames) + 1
    frame = Frame(parent_frame, bg="#d9f2e6", padx=5, pady=5, bd=1, relief="solid")
    frame.pack(padx=10, pady=5, fill=X)
    entry_frames.append(frame)

    Label(frame, text=f"Person {person_num} Name:", bg="#d9f2e6", fg="#004d33").grid(row=0, column=0, sticky="w", padx=5)
    name_var = StringVar()
    Entry(frame, textvariable=name_var).grid(row=0, column=1, padx=5)

    Label(frame, text="Age:", bg="#d9f2e6", fg="#004d33").grid(row=0, column=2, sticky="w", padx=5)
    age_var = StringVar()
    Entry(frame, textvariable=age_var).grid(row=0, column=3, padx=5)

    Label(frame, text="Phone Number:", bg="#d9f2e6", fg="#004d33").grid(row=0, column=4, sticky="w", padx=5)
    phone_var = StringVar()
    Entry(frame, textvariable=phone_var).grid(row=0, column=5, padx=5)

    frame.vars = (name_var, age_var, phone_var)
 
def delete_person():
    global traveler_details_list

    if entry_frames:
        frame = entry_frames.pop()
        frame.destroy()

        if traveler_details_list:
            traveler_details_list.pop()
            refresh_details()
    else:
        messagebox.showinfo("Info", "No more entries to delete.")

def save_details():
    global traveler_details_list
    traveler_details_list = []

    for i, frame in enumerate(entry_frames):
        name, age, phone = frame.vars
        name = name.get()
        age = age.get()
        phone = phone.get()

        if name and age and phone:
            traveler_details_list.append((name, age, phone))
        else:
            messagebox.showwarning("Warning", f"Details for Person{i+1} are incomplete!")
    refresh_details()
    
def refresh_details():
    for widget in details_frame.winfo_children():
        widget.destroy()

    Label(details_frame, text="Submitted Traveler Details", bg="#f2e6d9", font=("Arial", 14, "bold")).pack(pady=10)

    for i, (name, age, phone) in enumerate(traveler_details_list, start=1):
        Label(details_frame,text=f"Person {i}: Name: {name}, Age: {age}, Phone: {phone}", bg="#f2e6d9",
              fg="#663300",font=("Arial", 12)).pack(anchor="w", padx=10, pady=5)
 
#PACKAGES

def packages():
    packages_pop = Toplevel(root)
    packages_pop.geometry("600x600")
    packages_pop.title("Travel Package Selector")

    background_image = Image.open("background1.jpg")
    background_image = background_image.resize((600, 600),Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(background_image)

    picture = Label(packages_pop, image=bg_photo)
    picture.image = bg_photo
    picture.pack()

    button_frame = Frame(picture, bg="#f9f9f9", relief="ridge", bd=3)
    button_frame.place(relx=0.5, rely=0.1, anchor="n")

    selected_package = IntVar()
    selected_package.set(0)
    proceed_button = None

    def show_details(button, text):
        nonlocal proceed_button

        for widget in button_frame.winfo_children():
            if isinstance(widget, Label):
                widget.destroy()

        label = Label(button_frame, text=text, font=("Helvetica", 12), bg="#f9f9f9",
                      fg="black", wraplength=300, justify="left")
        label.pack(after=button, pady=5)

        if proceed_button is None:
            proceed_button = Button(packages_pop, text="Proceed", font=("Helvetica", 14), bg="#4CAF50", fg="white", command=traveller_details)
            proceed_button.place(relx=0.5, rely=0.8, anchor="center")
 

    def opening_frame():
        global cost
        cost=35000
        if selected_package.get() == 1:
            show_details(b, "Duration: 6 days/5 nights\nDestination: Delhi, Agra, Jaipur\nPrice: ₹35,000 per person")

    def opening_frame1():
        global cost
        cost=40000
        if selected_package.get() == 2:
            show_details(b1, "Duration: 10 days/9 nights\nDestination: Shimla, Manali, Dharamshala, Amritsar\nPrice: ₹40,000 per person")

    def opening_frame2():
        global cost
        cost=55000
        if selected_package.get() == 3:
            show_details(b2, "Duration: 8 days/7 nights\nDestination: Haridwar, Rishikesh, Kedarnath, Badrinath\nPrice: ₹55,000 per person")

    def opening_frame3():
        global cost
        cost=30000
        if selected_package.get() == 4:
            show_details(b3, "Duration: 4 days/3 nights\nDestination: Goa\nPrice: ₹30,000 per person")

    def opening_frame4():
        global cost
        cost=75000
        if selected_package.get() == 5:
            show_details(b4, "Duration: 6 days/5 nights\nDestination: Port Blair, Havelock Island\nPrice: ₹75,000 per person")

    def opening_frame5():
        global cost

        cost=60000
        if selected_package.get() == 6:
            show_details(b5, "Duration: 7 days/6 nights\nDestination: Bengaluru, Mysore, Bandipur, Nagarhole\nPrice: ₹60,000 per person")

    def opening_frame6():
        global cost
        cost=60000
        if selected_package.get() == 7:
            show_details(b6, "Duration: 8 days/7 nights\nDestination: Srinagar, Gulmarg, Sonmarg, Katra\nPrice: ₹60,000 per person")

    def opening_frame7():
        global cost
        cost=90000
        if selected_package.get() == 8:
            show_details(b7, "Duration: 10 days/9 nights\nDestination: Leh, Nubra Valley, Pangong Lake\nPrice: ₹90,000 per person")



    custom_font = font.Font(family="Helvetica", size=12, weight="bold")
    button_text_color = "#2b2b2b"

    b = Radiobutton(button_frame, text="Golden Triangle", variable=selected_package,
                    value=1, command=opening_frame, font=custom_font, fg=button_text_color,
                    bg="#f9f9f9", activebackground="#d3d3d3")
    b.pack(anchor="w", pady=2)

    b1 = Radiobutton(button_frame, text="Himalayan Adventure", variable=selected_package,
                     value=2, command=opening_frame1, font=custom_font, fg=button_text_color,
                     bg="#f9f9f9", activebackground="#d3d3d3")
    b1.pack(anchor="w", pady=2)

    b2 = Radiobutton(button_frame, text="Uttarakhand Pilgrimage", variable=selected_package,
                     value=3, command=opening_frame2, font=custom_font, fg=button_text_color,
                     bg="#f9f9f9", activebackground="#d3d3d3")
    b2.pack(anchor="w", pady=2)

    b3 = Radiobutton(button_frame, text="Goa Beach Getaway", variable=selected_package,
                     value=4, command=opening_frame3, font=custom_font, fg=button_text_color,
                     bg="#f9f9f9", activebackground="#d3d3d3")
    b3.pack(anchor="w", pady=2)

    b4 = Radiobutton(button_frame, text="Andaman Island Getaway", variable=selected_package,
                     value=5, command=opening_frame4, font=custom_font, fg=button_text_color,
                     bg="#f9f9f9", activebackground="#d3d3d3")
    b4.pack(anchor="w", pady=2)

    b5 = Radiobutton(button_frame, text="Karnataka Wildlife Adventure",
                     variable=selected_package, value=6, command=opening_frame5,
                     font=custom_font, fg=button_text_color, bg="#f9f9f9",
                     activebackground="#d3d3d3")
    b5.pack(anchor="w", pady=2)

    b6 = Radiobutton(button_frame, text="Jammu & Kashmir Scenic Beauty",
                     variable=selected_package,value=7,command=opening_frame6,
                     font=custom_font, fg=button_text_color, bg="#f9f9f9",
                     activebackground="#d3d3d3")
    b6.pack(anchor="w", pady=2)

    b7 = Radiobutton(button_frame, text="Ladakh Adventure", variable=selected_package,
                     value=8, command=opening_frame7, font=custom_font, fg=button_text_color,
                     bg="#f9f9f9", activebackground="#d3d3d3")
    b7.pack(anchor="w", pady=2)

#BILL

def bill_window():
    global bill_no, temp, cost

    bill_window = Toplevel(root)
    bill_window.title("Bill Window")
    bill_window.geometry("500x600")
    bill_window.configure(bg="#f0f8ff")

    Label(bill_window, text=f"Bill Number: {bill_no}", font=("Arial", 12, "bold"),
          bg="#f0f8ff",fg="black").pack(pady=10)

    header_frame = Frame(bill_window, bg="#dbe9f4")
    header_frame.pack(fill=X, pady=5)

    headers = ["S.No", "Name", "Age", "Phone No"]
    header_widths = [10, 20, 10, 15]
    for idx, header in enumerate(headers):
        Label(header_frame, text=header, font=("Arial", 10, "bold"), width=header_widths[idx], bg="#dbe9f4",
              fg="black").grid(row=0, column=idx, padx=5, pady=5)

    data = mycursor.execute("SELECT * FROM trav_details WHERE bill_no=%s", (bill_no,))
    result = mycursor.fetchall()

    data_frame = Frame(bill_window, bg="#f0f8ff")
    data_frame.pack(fill=BOTH, expand=True, padx=10, pady=5)

    for i, row in enumerate(result, start=1):
        Label(data_frame, text=i, font=("Arial", 10),width=10, bg="#f0f8ff",
              anchor="w").grid(row=i, column=1, padx=5, pady=5)

        Label(data_frame, text=row[0], font=("Arial", 10),width=20, bg="#f0f8ff",
              anchor="w").grid(row=i, column=2, padx=5, pady=5)
 
        Label(data_frame, text=row[1], font=("Arial", 10),width=10, bg="#f0f8ff",
              anchor="w").grid(row=i, column=3, padx=5, pady=5)

        Label(data_frame, text=row[2], font=("Arial", 10),width=15, bg="#f0f8ff",
              anchor="w").grid(row=i, column=4, padx=5, pady=5)

    customization_cost = cost - (temp * len(result))
    Label(bill_window, text=f"Per Person Package cost: {temp}",font=("Arial", 12),
          bg="#f0f8ff", fg="black").pack(pady=10)
    Label(bill_window, text=f"Customization Cost: Rs{customization_cost}",font=("Arial", 12),
          bg="#f0f8ff", fg="black").pack(pady=10)

    Label(bill_window, text=f"Total Cost: Rs {cost}", font=("Arial", 14, "bold"),
          bg="#f0f8ff",fg="black").pack(pady=5)

    button_frame = Frame(bill_window, bg="#f0f8ff")
    button_frame.pack(pady=20)
    Button(button_frame, text="Pay Now", font=("Arial", 12, "bold"), bg="#4CAF50",
           fg="white", padx=20,
           command=lambda:print("Payment Successful")).grid(row=0, column=0, padx=10)
 
    Button(button_frame, text="Cancel", font=("Arial", 12, "bold"),bg="#f44336",
           fg="white", padx=20, command=bill_window.destroy).grid(row=0, column=1, padx=10)#ABOUT US	

#ABOUT US

def show_about_us():
    about_text = ("At Journey Genie, we believe that every trip should be more than just ajourney—it should be an experience. "
                  "Whether you're planning an adventurous escape, a relaxing getaway, or a cultural exploration, our mission is to make your dream vacations come true.\n\n"
                  "Founded by a team of passionate travelers and industry experts, we understand the value of creating memories that last a lifetime. "
                  "With personalized packages, exclusive destinations, and exceptional customer service, Journey Genie is here to guide you every step of the way, ensuring your travel experience is nothing short of magical.\n\n"
                  "From exotic escapes to hidden gems, we offer unique travel experiences for every kind of traveler. "
                  "Let us take the stress out of planning, so you can focus on enjoying the adventure of a lifetime. "
                  "We don’t just help you book your trip; we make sure it’s unforgettable.\n\n"
                  "### Our Vision\n"
                  "To inspire and enable people around the world to discover new places, cultures, and experiences, turning every journey into a remarkable story.\n\n"
                  "### Our Values\n"
                  "- Excellence: We strive for perfection in every service we provide.\n"
                  "- Adventure: We encourage exploring new destinations and pushing boundaries.\n"
                  "- Customer-first: Your satisfaction is our top priority."
    )

    messagebox.showinfo("About Us", about_text)

def show_contact_info():
    contact_window = Toplevel(root)
    contact_window.title("Contact Us")
    contact_window.configure(bg="black")
    contact_window.geometry("600x400")
 
    contact_text = """Contact Me
    I’d love to hear from you! Whether you have questions, need assistance, or just want to connect, feel free to reach out using the following options:

    Email
    📧 contact@journeygenie.com
    For inquiries, feedback, or collaboration opportunities, drop us an email. We’ll get back to you promptly!

    Phone/WhatsApp
    📞 +91 9876543210
    Reach out directly by phone or send a quick message on WhatsApp. We’re here to assist you.

    Social Media
    🌐 Follow us and connect:
    Instagram: @JourneyGenie Facebook: Journey Genie LinkedIn: Journey Genie

    Office Address
    📍 Journey Genie Headquarters
    Plot No. 123, Dream Valley, New Delhi, India – 110001
 
    Working Hours
    🕒 Monday – Saturday: 9:00 AM to 6:00 PM (IST)
    💤 Sunday: Closed """



    contact_label = Label(contact_window, text=contact_text, bg="black", fg="white", font=("Arial", 12), justify="left", anchor="w")
    contact_label.pack(padx=10, pady=10, fill="both", expand=True)

    ok_button = Button(contact_window, text="OK", command=contact_window.destroy, bg="white", fg="black", font=("Arial", 12))
    ok_button.place(x=750, y=700)



#HELP

def help_info():
    help_window = Toplevel(root)
    help_window.title("help")
    help_window.configure(bg="black")
    help_window.geometry("900x900")

    help_text = """Welcome to the Help Center ✈
    Hey there, wanderer! Need some help planning your next big adventure? We’ve got your back.Below, you’ll find answers to the most common questions and
    tips to make your journey smooth and stress-free.

    1.	    How to Book a Trip?
    Browse through our travel packages.
    Update, delete and enter the names and phone number. You can customze your package too.
    Hit “Book Now” and follow the easy checkout process.
    Need a hand? Contact us anytime—your dream trip is just a few clicks away.

    2.	    Payment Methods
    We accept the following payment methods for a seamless experience:
    Credit/Debit Cards (Visa, Mastercard, etc.)
    UPI and Digital Wallets (PayTM, Google Pay, etc.) Net Banking
    International Payment Options (PayPal, Stripe)

    3.	    Cancellations & Refunds
 
    Life happens, yeah? We get it. If you need to cancel: Before 48 hours: Full refund available.
    Less than 48 hours: Partial refunds depend on the booking type. Contact our support team for quick assistance.

    5.	     Frequently Asked Questions (FAQs)
    Here are quick answers to common queries:
    Q: Can I change my travel dates after booking?
    A: Absolutely! Contact our team to reschedule your trip (fees may apply).
    Q: How do I get my booking confirmation?
    A: You’ll receive a confirmation email instantly. Check your spam folder if it doesn’t show up.
    Q: Is travel insurance included?
    A: Not automatically, but we can assist in adding it to your package. Just ask!

    6.	    Travel Tips & Resources
    Here’s some advice to make your journey stress-free: Carry printed copies of your tickets and IDs.
    Check your destination’s visa and COVID-19 guidelines. Pack smart—remember weather essentials.

    """
 
    help_label = Label(help_window, text=help_text, bg="black", fg="white", font=("Arial", 12), justify="left", anchor="w")
    help_label.pack(padx=10, pady=10, fill="both", expand=True)



    ok_button = Button(help_window, text="OK", command=help_window.destroy, bg="white", fg="black", font=("Arial", 12))
    ok_button.place(x=750, y=700)



Log_reg=Button(f2,text="Login/register",bg="#505050",fg="beige",padx=5,border=0,font=("Times New Roman" ,20, "bold"), command=login)
Log_reg.pack(side=RIGHT,padx=10,pady=13,anchor="center")
Log_reg.bind("<Enter>", on_ent)
Log_reg.bind("<Leave>", on_lv)

Packages=Button(f2,text="Packages",bg="#505050",fg="beige",padx= 5,border=0,font=("Times New Roman" ,20, "bold"),command=packages)
Packages.pack(side=RIGHT,padx=10,pady=13,anchor="center")
Packages.bind("<Enter>", on_ent)
Packages.bind("<Leave>", on_lv)
 
about_us=Button(f1,text="About Us",bg="black",fg="beige",padx=5,border=0,font=(("Times New Roman") ,12, "bold"),command=show_about_us)
about_us.pack(side=RIGHT,padx=10,pady=0)
about_us.bind("<Enter>", on_enter)
about_us.bind("<Leave>", on_leave)

helping=Button(f1,text="help",bg="black",fg="beige",padx=5,border= 0,font=(("Times New Roman") ,12, "bold"),command=help_info)
helping.pack(side=RIGHT,padx=10,pady=0)
helping.bind("<Enter>", on_enter)
helping.bind("<Leave>", on_leave)

contact=Button(f1,text="contact us",bg="black",fg="beige",padx=5,border=0,font=(("Times New Roman") ,12, "bold"),command=show_contact_info)
contact.pack(side=RIGHT,padx=10,pady=0)
contact.bind("<Enter>", on_enter)
contact.bind("<Leave>", on_leave)

root.mainloop()


















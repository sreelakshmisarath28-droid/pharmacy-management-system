from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import random  #reference number
import os

# Base directory (works on any computer)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'pharmacydatabasemanagement.db')
IMAGE_DIR = os.path.join(BASE_DIR, 'image')


def img_path(filename):   #helper function
    return os.path.join(IMAGE_DIR, filename)


class Pharmacy:
    def __init__(identity, base):
        identity.base = base
        identity.base.title("Pharmacy Database Management System")
        identity.base.geometry("1200x900+0+0")
        identity.base.resizable(True, True)

        # Set icon if it exists
        icon_path = img_path("doc.ico")
        if os.path.exists(icon_path):
            try:
                identity.base.iconbitmap(icon_path)
            except Exception:
                pass  # Skip icon if unsupported on this OS

        # Variables
        identity.reference_variable = StringVar()
        identity.addmed_variable = StringVar()

        # Text animation
        identity.txt = "PHARMACY DATABASE MANAGEMENT SYSTEM"
        identity.count = 0
        identity.text = ""
        identity.color = ["red", "blue", "green", "purple", "darkred"]
        identity.heading = Label(identity.base, text=identity.txt, font=(
            "times new roman", 30, "bold"), bg='white', fg="red", bd=10, relief=RIDGE)
        identity.heading.pack(side=TOP, fill=X)

        # Logo button
        image1 = Image.open(img_path("new.png"))
        image1 = image1.resize((50, 40), Image.LANCZOS)
        identity.photoimg1 = ImageTk.PhotoImage(image1)
        but1 = Button(identity.base, image=identity.photoimg1, borderwidth=0, bg='white')
        but1.place(x=15, y=12)

        # Top Frame
        tp_fr = Frame(identity.base, bg='white', bd=10, relief=RIDGE, padx=20)
        tp_fr.place(x=0, y=60, width=1400, height=400)

        # Bottom button frame
        dn_fr = Frame(identity.base, bg='white', bd=10, relief=RIDGE, padx=20)
        dn_fr.place(x=0, y=460, width=1400, height=60)

        # Left label frame
        lf_fr = LabelFrame(tp_fr, bg='white', bd=10, relief=RIDGE, padx=20,
                           text="Medicine Information", font=("times new roman", 13, "bold"), fg="black")
        lf_fr.place(x=0, y=5, width=820, height=350)

        # Right label frame
        rg_fr = LabelFrame(tp_fr, bg='white', bd=10, relief=RIDGE, padx=5,
                           text="New Medicine Inventory", font=("times new roman", 13, "bold"), fg="Black")
        rg_fr.place(x=846, y=5, width=452, height=350)

        # Form variables
        identity.referenceno_var = StringVar()
        identity.medicine_var = StringVar()
        identity.typemed_var = StringVar()
        identity.patientname_var = StringVar()
        identity.uses_var = StringVar()
        identity.warning_var = StringVar()
        identity.issuedt_var = StringVar()
        identity.price_var = StringVar()
        identity.lotno_var = StringVar()
        identity.expdt_var = StringVar()
        identity.sideeffect_var = StringVar()
        identity.quantity_var = StringVar()
        identity.dosage_var = StringVar()
        identity.search_txt = StringVar()
        identity.search_by = StringVar()

        # ---- Left frame fields ----
        Label(lf_fr, text="Reference No. :", padx=2, pady=4,
              font=("times new roman", 12, "bold"), bg="white").grid(row=0, column=0, sticky=W)

        conn = sqlite3.connect(database=DB_PATH)
        cur = conn.cursor()
        cur.execute("Select REFERENCE_NO from Information")
        row_01 = [r[0] for r in cur.fetchall()]
        conn.close()

        identity.reference_combo = ttk.Combobox(lf_fr, textvariable=identity.referenceno_var,
                                                 width=22, font=("times new roman", 12, "bold"), state="readonly")
        identity.reference_combo["values"] = ['Select'] + row_01
        identity.reference_combo.grid(row=0, column=1)
        identity.reference_combo.current(0)

        Label(lf_fr, text="Patient Name  :", padx=2, pady=4,
              font=("times new roman", 12, "bold"), bg="white").grid(row=1, column=0)
        Entry(lf_fr, textvariable=identity.patientname_var, width=24,
              font=("times new roman", 12, "bold"), fg="black", bg="white").grid(row=1, column=1)

        Label(lf_fr, text="Type Of Medicine :", padx=2, pady=4,
              font=("times new roman", 12, "bold"), bg="white").grid(row=2, column=0, sticky=W)
        identity.type_combo = ttk.Combobox(lf_fr, textvariable=identity.typemed_var,
                                            width=22, font=("times new roman", 12, "bold"), state="readonly")
        identity.type_combo["values"] = (" Select  ", "Capsule", "Tablet", "Drops", "Ayurvedic", "Injection", "Inhales")
        identity.type_combo.grid(row=2, column=1)
        identity.type_combo.current(0)

        Label(lf_fr, text="Medicine Name :", padx=2, pady=4,
              font=("times new roman", 12, "bold"), bg="white").grid(row=3, column=0, sticky=W)

        conn = sqlite3.connect(database=DB_PATH)
        cur = conn.cursor()
        cur.execute("Select MED_NAME from Information")
        row_02 = [r[0] for r in cur.fetchall()]
        conn.close()

        identity.medname_combo = ttk.Combobox(lf_fr, textvariable=identity.medicine_var,
                                               width=22, font=("times new roman", 12, "bold"), state="readonly")
        identity.medname_combo["values"] = ['Select'] + row_02
        identity.medname_combo.grid(row=3, column=1)
        identity.medname_combo.current(0)

        fields_left = [
            ("Lot No. :", identity.lotno_var, 4),
            ("Issue Date :", identity.issuedt_var, 5),
            ("Expiry Date :", identity.expdt_var, 6),
            ("Uses :", identity.uses_var, 7),
            ("Side Effect :", identity.sideeffect_var, 8),
            ("Prec & Warning:", identity.warning_var, 9),
        ]
        for label_text, var, row in fields_left:
            Label(lf_fr, text=label_text, padx=2, pady=4,
                  font=("times new roman", 12, "bold"), bg="white").grid(row=row, column=0)
            Entry(lf_fr, textvariable=var, width=24,
                  font=("times new roman", 12, "bold"), fg="black", bg="white").grid(row=row, column=1)

        fields_right = [
            ("Dosage :", identity.dosage_var, 0),
            ("Tablet Price :", identity.price_var, 1),
            ("Tablet Quantity :", identity.quantity_var, 2),
        ]
        for label_text, var, row in fields_right:
            Label(lf_fr, text=label_text, padx=2, pady=4,
                  font=("times new roman", 12, "bold"), bg="white").grid(row=row, column=2)
            Entry(lf_fr, textvariable=var, width=28,
                  font=("times new roman", 12, "bold"), fg="black", bg="white").grid(row=row, column=3)

        # ---- Right frame ----
        Label(rg_fr, text="Reference No:", font=("times new roman", 12, "bold"), bg="white").place(x=0, y=105)
        Entry(rg_fr, textvariable=identity.reference_variable, width=16,
              font=("times new roman", 12, "bold"), bg="white").place(x=100, y=105)

        Label(rg_fr, text="Med. Name:", font=("times new roman", 12, "bold"), bg="white").place(x=0, y=130)
        Entry(rg_fr, textvariable=identity.addmed_variable, width=16,
              font=("times new roman", 12, "bold"), bg="white").place(x=100, y=130)

        newfr = Frame(rg_fr, bg='darkgreen', bd=5, relief=RIDGE)
        newfr.place(x=256, y=160, width=150, height=150)

        for text, cmd, r in [("Add", identity.AddMed, 0), ("Update", identity.Update_med, 1),
                              ("Delete", identity.Delete_med, 2), ("Clear", identity.clear_med, 3)]:
            Button(newfr, text=text, font=("times new roman", 13, "bold"), width=13,
                   fg="white", bg="black", bd=3, command=cmd, relief=RIDGE,
                   activebackground="blue", activeforeground="white").grid(row=r, column=0)

        # Images in left frame
        identity.bg = ImageTk.PhotoImage(Image.open(img_path("med.jpg")).resize((200, 150), Image.LANCZOS))
        Label(lf_fr, image=identity.bg).place(x=370, y=165, width=200, height=150)

        identity.bgg = ImageTk.PhotoImage(Image.open(img_path("medi.jpg")).resize((200, 150), Image.LANCZOS))
        Label(lf_fr, image=identity.bgg).place(x=570, y=165, width=200, height=150)

        # Images in right frame
        identity.bg1 = ImageTk.PhotoImage(Image.open(img_path("co.jpg")).resize((240, 100), Image.LANCZOS))
        Label(rg_fr, image=identity.bg1).place(x=0, y=0, width=240, height=100)

        identity.bgg2 = ImageTk.PhotoImage(Image.open(img_path("inject.jpg")).resize((180, 150), Image.LANCZOS))
        Label(rg_fr, image=identity.bgg2).place(x=242, y=0, width=180, height=150)

        # ---- Bottom buttons ----
        btn_cfg = dict(font=("times new roman", 12, "bold"), fg="black", bg="lightblue", bd=3,
                       relief=RIDGE, activebackground="black", activeforeground="white")
        Button(dn_fr, text="Add Medicine", command=identity.addmedicine, width=14, **btn_cfg).grid(row=0, column=0)
        Button(dn_fr, text="Update", command=identity.update_new, width=14, **btn_cfg).grid(row=0, column=1)
        Button(dn_fr, text="Delete", width=13, **btn_cfg).grid(row=0, column=2)
        Button(dn_fr, text="Reset", command=identity.clear_new, width=12, **btn_cfg).grid(row=0, column=3)
        Button(dn_fr, text="Exit", command=identity.base.quit, width=10, **btn_cfg).grid(row=0, column=4)

        Label(dn_fr, text="Search By", font=("times new roman", 15, "bold"),
              fg="black", bg="lightblue", bd=3, padx=3).grid(row=0, column=5, sticky=W)

        identity.search_combo = ttk.Combobox(dn_fr, width=12, font=("times new roman", 13, "bold"),
                                              state="readonly", textvariable=identity.search_by)
        identity.search_combo["values"] = ("Select Options", "Reference No.")
        identity.search_combo.grid(row=0, column=6)
        identity.search_combo.current(0)

        Entry(dn_fr, font=("times new roman", 15, "bold"), fg="black", bg="lightblue",
              bd=3, width=12, relief=RIDGE, textvariable=identity.search_txt).grid(row=0, column=7)

        Button(dn_fr, text="Search", command=identity.search_data, width=10, **btn_cfg).grid(row=0, column=8)
        Button(dn_fr, text="Show All", command=identity.fetch_new, width=10, **btn_cfg).grid(row=0, column=9)

        # Inventory mini table (right frame)
        sd_fr = Frame(rg_fr, bd=4, relief=RIDGE, bg="light blue")
        sd_fr.place(x=0, y=160, width=250, height=150)

        sc_x = ttk.Scrollbar(sd_fr, orient=HORIZONTAL)
        sc_y = ttk.Scrollbar(sd_fr, orient=VERTICAL)
        identity.medicine_table = ttk.Treeview(sd_fr, column=("reference", "medname"),
                                                xscrollcommand=sc_x.set, yscrollcommand=sc_y.set)
        sc_x.pack(side=BOTTOM, fill=X)
        sc_y.pack(side=RIGHT, fill=Y)
        sc_x.config(command=identity.medicine_table.xview)
        sc_y.config(command=identity.medicine_table.yview)
        identity.medicine_table.heading("reference", text="Reference")
        identity.medicine_table.heading("medname", text="Medicine Name")
        identity.medicine_table["show"] = "headings"
        identity.medicine_table.pack(fill=BOTH, expand=1)
        identity.medicine_table.column("reference", width=100)
        identity.medicine_table.column("medname", width=100)
        identity.medicine_table.bind("<ButtonRelease-1>", identity.medget_cursor)
        identity.fetch_datamed()

        # Main data table (bottom)
        dwn_fr = Frame(identity.base, bg='yellow', bd=10, relief=RIDGE)
        dwn_fr.place(x=0, y=522, width=1400, height=212)

        srl_fr = Frame(dwn_fr, bd=2, relief=RIDGE, bg="white")
        srl_fr.place(x=0, y=0, width=1330, height=192)

        scroll_x = ttk.Scrollbar(srl_fr, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(srl_fr, orient=VERTICAL)
        cols = ("reference no", "patient name", "type", "medi name", "lot no",
                "issue", "exp", "uses", "side effect", "warning", "dosage", "price", "product")
        identity.info_table = ttk.Treeview(srl_fr, column=cols,
                                            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=identity.info_table.xview)
        scroll_y.config(command=identity.info_table.yview)

        headings = ["Reference No.", "Patient Name", "Type Of Medicine", "Medicine Name",
                    "Lot No.", "Issue Date", "Expiry Date", "Uses", "Side Effects",
                    "Prec & Warning", "Dosage", "Medicine Price", "Product Qt."]
        for col, heading in zip(cols, headings):
            identity.info_table.heading(col, text=heading)
            identity.info_table.column(col, width=100)

        identity.info_table["show"] = "headings"
        identity.info_table.pack(fill=BOTH, expand=1)
        identity.info_table.bind("<ButtonRelease-1>", identity.get_cursor)
        identity.fetch_new()

        # Start animations
        identity.slider()
        identity.heading_color()

    # ---- Inventory CRUD ----

    def AddMed(identity):
        if identity.reference_variable.get() == "" or identity.addmed_variable.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = sqlite3.connect(database=DB_PATH)
                cur = conn.cursor()
                # Insert as a full record with only reference and med name filled
                cur.execute(
                    "Insert into Information(REFERENCE_NO, MED_NAME) values(?,?)",
                    (identity.reference_variable.get(), identity.addmed_variable.get())
                )
                conn.commit()
                conn.close()
                identity.fetch_datamed()
                messagebox.showinfo("Success", "Medicine Added")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def fetch_datamed(identity):
        conn = sqlite3.connect(database=DB_PATH)
        cur = conn.cursor()
        cur.execute("select REFERENCE_NO, MED_NAME from Information")
        rows = cur.fetchall()
        conn.close()
        identity.medicine_table.delete(*identity.medicine_table.get_children())
        for i in rows:
            identity.medicine_table.insert("", END, values=i)

    def medget_cursor(identity, event=""):
        cursor_row = identity.medicine_table.focus()
        content = identity.medicine_table.item(cursor_row)
        row = content["values"]
        if row:
            identity.reference_variable.set(row[0])
            identity.addmed_variable.set(row[1])

    def Update_med(identity):
        if identity.reference_variable.get() == "" or identity.addmed_variable.get() == "":
            messagebox.showerror("Error", "Reference No. and Med Name are required")
        else:
            try:
                conn = sqlite3.connect(database=DB_PATH)
                cur = conn.cursor()
                cur.execute("Update Information set MED_NAME=? where REFERENCE_NO=?",
                            (identity.addmed_variable.get(), identity.reference_variable.get()))
                conn.commit()
                conn.close()
                messagebox.showinfo("Update", "Successfully Updated")
                identity.fetch_datamed()
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def Delete_med(identity):
        if identity.reference_variable.get() == "":
            messagebox.showerror("Error", "Reference No. is required")
        else:
            try:
                conn = sqlite3.connect(database=DB_PATH)
                cur = conn.cursor()
                cur.execute("Delete from Information where REFERENCE_NO=?",
                            (identity.reference_variable.get(),))
                conn.commit()
                conn.close()
                messagebox.showinfo("Delete", "Successfully Deleted")
                identity.fetch_datamed()
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def clear_med(identity):
        identity.reference_variable.set("")
        identity.addmed_variable.set("")

    # ---- Main record CRUD ----

    def addmedicine(identity):
        if identity.referenceno_var.get() == "" or identity.lotno_var.get() == "":
            messagebox.showerror("Error", "Reference No. and Lot No. are required")
        else:
            try:
                conn = sqlite3.connect(database=DB_PATH)
                cur = conn.cursor()
                cur.execute("""Insert into Information(REFERENCE_NO,PATIENT_NAME,TYPE_OF_MED,MED_NAME,
                    LOT_NO,ISSUE_DT,EXP_DT,USES,SIDE_EFFECT,PRECAUTION,DOSAGE,PRICE,QUANTITY)
                    values(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (identity.referenceno_var.get(), identity.patientname_var.get(),
                     identity.typemed_var.get(), identity.medicine_var.get(),
                     identity.lotno_var.get(), identity.issuedt_var.get(),
                     identity.expdt_var.get(), identity.uses_var.get(),
                     identity.sideeffect_var.get(), identity.warning_var.get(),
                     identity.dosage_var.get(), identity.price_var.get(),
                     identity.quantity_var.get()))
                conn.commit()
                conn.close()
                identity.fetch_new()
                messagebox.showinfo("Success", "Record added successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def fetch_new(identity):
        conn = sqlite3.connect(database=DB_PATH)
        cur = conn.cursor()
        cur.execute("select * from Information")
        rows = cur.fetchall()
        conn.close()
        identity.info_table.delete(*identity.info_table.get_children())
        for i in rows:
            identity.info_table.insert("", END, values=i)

    def get_cursor(identity, event=""):
        cursor_row = identity.info_table.focus()
        content = identity.info_table.item(cursor_row)
        row = content["values"]
        if row:
            identity.referenceno_var.set(row[0])
            identity.patientname_var.set(row[1])
            identity.typemed_var.set(row[2])
            identity.medicine_var.set(row[3])
            identity.lotno_var.set(row[4])
            identity.issuedt_var.set(row[5])
            identity.expdt_var.set(row[6])
            identity.uses_var.set(row[7])
            identity.sideeffect_var.set(row[8])
            identity.warning_var.set(row[9])
            identity.dosage_var.set(row[10])
            identity.price_var.set(row[11])
            identity.quantity_var.set(row[12])

    def update_new(identity):
        if identity.referenceno_var.get() == "" or identity.lotno_var.get() == "":
            messagebox.showerror("Error", "Reference No. and Lot No. are required")
        else:
            try:
                conn = sqlite3.connect(database=DB_PATH)
                cur = conn.cursor()
                cur.execute("""Update Information set PATIENT_NAME=?,TYPE_OF_MED=?,MED_NAME=?,
                    LOT_NO=?,ISSUE_DT=?,EXP_DT=?,USES=?,SIDE_EFFECT=?,PRECAUTION=?,
                    DOSAGE=?,PRICE=?,QUANTITY=? where REFERENCE_NO=?""",
                    (identity.patientname_var.get(), identity.typemed_var.get(),
                     identity.medicine_var.get(), identity.lotno_var.get(),
                     identity.issuedt_var.get(), identity.expdt_var.get(),
                     identity.uses_var.get(), identity.sideeffect_var.get(),
                     identity.warning_var.get(), identity.dosage_var.get(),
                     identity.price_var.get(), identity.quantity_var.get(),
                     identity.referenceno_var.get()))
                conn.commit()
                conn.close()
                identity.fetch_new()
                identity.clear_new()
                messagebox.showinfo("Success", "Record updated successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def clear_new(identity):
        for var in [identity.referenceno_var, identity.patientname_var, identity.typemed_var,
                    identity.medicine_var, identity.lotno_var, identity.issuedt_var,
                    identity.expdt_var, identity.uses_var, identity.sideeffect_var,
                    identity.warning_var, identity.dosage_var, identity.price_var,
                    identity.quantity_var]:
            var.set("")

    def search_data(identity):
        if identity.search_combo.get() == "Select Options":
            messagebox.showerror("Error", "Please choose a search option")
        else:
            conn = sqlite3.connect(database=DB_PATH)
            cur = conn.cursor()
            cur.execute("Select * from Information where REFERENCE_NO=?", (identity.search_txt.get(),))
            rows = cur.fetchall()
            conn.close()
            identity.info_table.delete(*identity.info_table.get_children())
            for i in rows:
                identity.info_table.insert("", END, values=i)

    # ---- Animations ----

    def slider(identity):
        if identity.count >= len(identity.txt):
            identity.count = -1
            identity.text = ""
        else:
            identity.text = identity.text + identity.txt[identity.count]
            identity.heading.config(text=identity.text)
        identity.count += 1
        identity.heading.after(200, identity.slider)

    def heading_color(identity):
        fg = random.choice(identity.color)
        identity.heading.config(fg=fg)
        identity.heading.after(100, identity.heading_color)


if __name__ == '__main__':
    # Create DB first if not exists
    from create_db import add
    add()

    base = Tk()
    obj = Pharmacy(base)
    base.mainloop()

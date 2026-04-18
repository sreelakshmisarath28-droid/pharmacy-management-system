# 💊 Pharmacy Database Management System

A Python desktop application built with **Tkinter** and **SQLite** to manage pharmacy records including medicine inventory, patient information, and more.

---

## 📸 Features

- Add, Update, Delete, Search pharmacy records
- Medicine inventory management (mini inventory table)
- Animated heading with color effects
- Search by Reference Number
- Scrollable data table with all fields
- SQLite database (no server needed)

---

## 🗂 Project Structure

```
Pharmacy_management-system/
│
├── final.py              # Main application (run this)
├── create_db.py          # Creates the SQLite database
├── requirements.txt      # Python dependencies
├── pharmacydatabasemanagement.db  # Auto-created on first run
│
└── image/
    ├── co.jpg
    ├── doc.ico
    ├── inject.jpg
    ├── med.jpg
    ├── medi.jpg
    └── new.png
```

---

## ⚙️ Requirements

- Python 3.7 or above
- Pillow (PIL) library
- Tkinter (comes built-in with Python)

---

## 🚀 How to Run

### Step 1 — Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/pharmacy-management-system.git
cd pharmacy-management-system
```

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run the application
```bash
python final.py
```

> The database (`pharmacydatabasemanagement.db`) will be created automatically on the first run.

---

## 🖥 How to Use

| Button | Action |
|--------|--------|
| **Add Medicine** | Adds a new patient/medicine record |
| **Update** | Updates selected record |
| **Reset** | Clears the input fields |
| **Exit** | Closes the application |
| **Search** | Search by Reference Number |
| **Show All** | Shows all records in the table |

In the **New Medicine Inventory** panel (right side):
- Enter a Reference No. and Medicine Name
- Use **Add / Update / Delete / Clear** buttons to manage the inventory list

---

## 🐛 Known Issues Fixed

- Replaced hardcoded Windows paths (`G:\Python\...`) with relative paths — now works on any OS
- Fixed `Image.ANTIALIAS` → `Image.LANCZOS` for Pillow compatibility
- Fixed SQL column name mismatch (`MEDNAME` → `MED_NAME`)
- Database is now created automatically on startup

---

## 📄 License

This project was created as a dissertation project. Feel free to use and modify for learning purposes.

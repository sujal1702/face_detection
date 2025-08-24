@"
# 👤 Face Detection Student Info System

This is a **Django + ML project** that predicts a student's details based on an uploaded face image.  
When a student photo is uploaded, the system matches it with stored images and displays:
- Name
- Gender
- Attendance
- Marks
- Result

---

## 🚀 Features
- Upload a student image.  
- Detects gender (Male/Female) using ML model.  
- Retrieves student details from **CSV dataset**.  
- Displays result on the web page.  
- Uses SQLite for storage.  

---

## 🛠️ Tech Stack
- Python 3.x  
- Django 5.x  
- OpenCV  
- Scikit-learn (Logistic Regression)  
- Pandas / NumPy  
- SQLite3  

---

## ⚡ Setup Instructions
```bash
git clone https://github.com/sujal1702/face_detection.git
cd face_detection
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

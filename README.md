# 🛡️ SignSecure - AI Signature Verification System

SignSecure is a Flask-based web application that allows users to securely register, log in, save their digital signatures, and verify signatures using image comparison techniques.

## 🚀 Features

- 👤 User Registration & Login
- 🔐 Secure Authentication
- ✍️ Save Digital Signature
- 📂 Upload Signature Images
- 🔍 Verify Signature Against Stored Signature
- 📊 Dashboard
- 💾 SQLite Database
- 🎨 Responsive User Interface (HTML, CSS, Bootstrap)
- 🤖 AI-Based Signature Comparison (OpenCV)

---

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### Libraries
- OpenCV
- NumPy
- Pillow
- Werkzeug

---

## 📁 Project Structure

```
SIGNSECURE/
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── uploads/
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── save-signature.html
│   ├── verify.html
│   ├── contact.html
│   └── about.html
│
├── app.py
├── database.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/signature-detection-system.git
```

### Move to Project Folder

```bash
cd signature-detection-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 📸 Modules

### Home Page

- Project Introduction
- Navigation
- Features

### User Authentication

- Register
- Login
- Logout

### Dashboard

- User Dashboard
- Navigation Cards

### Save Signature

- Upload Signature
- Store Signature
- Save Details

### Verify Signature

- Upload Test Signature
- Compare with Stored Signature
- Display Similarity Result

---

## 🗄️ Database

### Users Table

| Field | Type |
|------|------|
| id | Integer |
| firstname | Text |
| lastname | Text |
| mobile | Text |
| email | Text |
| password | Text |

### Signatures Table

| Field | Type |
|------|------|
| id | Integer |
| fullname | Text |
| userid | Text |
| category | Text |
| description | Text |
| filename | Text |

---

## 🔮 Future Improvements

- OTP-based Forgot Password
- Deep Learning Signature Verification
- Email Notifications
- Cloud Storage
- User Profile Management
- Admin Panel
- Signature History
- Multiple Signature Support

---

## 👩‍💻 Developed By

**Ruta Kakadiya**

B.E. Information Technology Student

---

# Nexora – Online Job Portal

Nexora is a Django-based Online Job Portal that connects job seekers with recruiters. It allows candidates to find and apply for jobs, while recruiters can post jobs and manage applications.

## 🚀 Features

### 👨‍💻 Candidate
- User Registration and Login
- Browse Available Jobs
- Search Jobs
- Filter Jobs by Location and Skills
- Apply for Jobs
- Upload Resume
- Track Job Applications
- Manage Profile

### 🏢 Recruiter
- Recruiter Registration and Login
- Post New Jobs
- Edit and Update Job Posts
- Manage Posted Jobs
- View Candidate Applications
- Update Application Status

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap
- JavaScript
- SQLite

## 📁 Project Structure
Nexora/
│
├── JobPortal/
│   ├── accounts/
│   ├── applications/
│   ├── jobs/
│   ├── job_portal/
│   ├── media/
│   ├── static/
│   ├── templates/
│   ├── manage.py
│   └── requirements.txt
│
└── README.md


## ⚙️ Installation and Setup

### 1. Clone the Repository
git clone https://github.com/chinmaymetil/Nexora.git


### 2. Navigate to Project Folder
cd Nexora/JobPortal

### 3. Create Virtual Environment
python -m venv venv


### 4. Activate Virtual Environment
Windows:
venv\Scripts\activate


### 5. Install Dependencies
pip install -r requirements.txt

### 6. Apply Migrations
python manage.py migrate

### 7. Run Development Server
python manage.py runserver

Open your browser and visit:
http://127.0.0.1:8000/


## 👨‍💻 Developer
**Chinmay Metil**
Python Full-Stack Developer (Learning)

## 📌 Project Status
Project developed using Django with candidate and recruiter functionalities.

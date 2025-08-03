# 🎉 EventSphere - Event, Ticket Booking & Project Showcase (Single Project)

EventSphere is a **complete Django project** that combines:

1. **Event Management** – Create, view, and manage events  
2. **Ticket Booking** – Users can book tickets and track availability  
3. **Projects Showcase** – Display projects/portfolio with descriptions and images  
4. **User Authentication** – Register, login, logout, and secure views  

This project is **perfect for learning Django** with real-world application structure.

---

## 🚀 Features

- ✅ Full Django Template System (no DRF)
- ✅ Event CRUD (Create, Read, Update, Delete)
- ✅ Ticket booking with availability tracking
- ✅ Projects/Portfolio management
- ✅ User authentication (Login, Register, Logout)
- ✅ Flash messages with Bootstrap close buttons
- ✅ Dynamic Navbar (shows Login/Logout depending on authentication)
- ✅ Responsive UI with Bootstrap 5

---

## 📂 Project Structure

eventsphere/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
├── eventsphere/ # Main project settings
│ ├── init.py
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── accounts/ # User authentication
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ └── templates/accounts/
│ ├── login.html
│ └── register.html
│
├── events/ # Event & Ticket booking
│ ├── models.py
│ ├── forms.py
│ ├── views.py
│ ├── urls.py
│ └── templates/events/
│ ├── home.html
│ ├── create_event.html
│ └── event_detail.html
│
├── projects/ # Projects/Portfolio
│ ├── models.py
│ ├── forms.py
│ ├── views.py
│ ├── urls.py
│ └── templates/projects/
│ ├── project_list.html
│ ├── project_detail.html
│ └── add_project.html
│
└── templates/
└── base.html



---

## ⚙️ Installation

1️⃣ **Clone the repository**

```bash
git clone https://github.com/zainchodry/eventsphere-django.git
cd eventsphere-django


#2️⃣ Create and activate virtual environment
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows



#3️⃣ Install dependencies


pip install -r requirements.txt



#4️⃣ Apply migrations

python manage.py makemigrations
python manage.py migrate



#5 Run the development server
python manage.py runserver




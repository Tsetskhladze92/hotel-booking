# Hotel Booking 🏨

A professional Django-based web application for hotel management and room reservations. This project provides a seamless experience for users to browse hotels and for administrators to manage bookings and room availability.

## 🚀 Features
* **User Authentication**: Secure Login, Register, and Logout functionality.
* **Hotel & Room Management**: Detailed listings of hotels and various room categories.
* **Booking System**: Functional check-in and check-out date selection for reservations.
* **Media Management**: Support for uploading hotel images, room photos, and user profile pictures.
* **Password Reset**: Integrated functionality for secure password recovery.
* **Responsive UI**: Custom CSS styling ensures the application looks great on all devices.

## 🛠️ Tech Stack
* **Language**: Python 3.13
* **Framework**: Django
* **Database**: SQLite (Default development database)
* **Frontend**: HTML5 & Custom CSS3 (Focused on pure CSS layouts, no JavaScript)

## 📂 Project Structure
'''text
hotel-booking/
├── hotel_booking/       # Project root directory
│   ├── manage.py        # Django management CLI
│   ├── requirements.txt # List of project dependencies
│   ├── hotel_booking/   # Main settings and URL configurations
│   ├── accounts/        # Authentication and profile management app
│   └── booking/         # Core hotel and reservation logic app
└── static/              # Global assets including custom CSS files


## ⚙️ How to Run
1. **Navigate to the project folder**: \cd hotel_booking\
2. **Install dependencies**: \pip install -r requirements.txt\
3. **Apply migrations**: \python manage.py migrate\
4. **Start server**: \python manage.py runserver\

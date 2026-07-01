# 🛍️ Thrift Store – Multi-User E-Commerce Platform

A full-stack e-commerce web application developed using **Django** that enables customers to buy products, sellers to manage their inventory, delivery agents to handle deliveries, and administrators to oversee the entire platform.

This project demonstrates role-based authentication, product management, order processing, and an integrated buyer–seller communication system.

---

## 📌 Features

### 👤 Customer
- User Registration & Login
- Browse Products
- Product Search
- Add to Cart
- Wishlist
- Place Orders
- Track Orders
- Product Reviews
- Chat with Sellers

### 🏪 Seller
- Seller Registration & Login
- Add Products
- Update Product Details
- Delete Products
- View Customer Orders
- Manage Inventory
- Communicate with Customers

### 🚚 Delivery Agent
- Delivery Agent Registration
- View Assigned Orders
- Update Delivery Status
- Track Deliveries

### 🛠️ Administrator
- Secure Admin Login
- Dashboard with Statistics
- Manage Customers
- Manage Sellers
- Manage Delivery Agents
- Manage Support Desk
- View All Products
- View All Orders
- Approve User Registrations
- Delete User Accounts
- Monitor Platform Revenue

---

## 📊 Admin Dashboard

The administrator dashboard provides an overview of the platform including:

- Total Customers
- Total Sellers
- Total Products
- Total Orders
- Total Revenue
- User Management

---

## 💬 Chat System

The application includes a simple messaging system that allows:

- Customers to contact Sellers
- Sellers to reply to customer queries

---

## 🛒 Modules

- Authentication System
- Customer Module
- Seller Module
- Delivery Agent Module
- Admin Module
- Product Module
- Cart Module
- Wishlist Module
- Order Management
- Review System
- Chat System

---

## 🛠️ Tech Stack

| Technology | Used |
|------------|------|
| Python | ✔ |
| Django | ✔ |
| SQLite3 | ✔ |
| HTML5 | ✔ |
| CSS3 | ✔ |
| Bootstrap | ✔ |
| JavaScript | ✔ |

---

## 📁 Project Structure

```
Thrift Store/
│
├── thrift_store_project/
│   ├── manage.py
│   ├── db.sqlite3
│   ├── templates/
│   ├── static/
│   ├── thrift_store_app/
│   └── thrift_store_project/
│
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/minciyaks/thrift_store.git
```

### Navigate to the project

```bash
cd thrift_store
```

### Create a virtual environment

```bash
python -m venv env
```

### Activate the environment

Windows

```bash
env\Scripts\activate
```

Linux / macOS

```bash
source env/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Apply migrations

```bash
python manage.py migrate
```

### Run the server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## 🚀 Future Improvements

- Online Payment Integration
- Email Notifications
- Product Recommendation System
- Advanced Search & Filters
- Analytics Dashboard
- Sales Reports
- Mobile Responsive Design
- REST API Integration
- Docker Deployment

---

## 📚 Learning Outcomes

Through this project I gained practical experience with:

- Django Authentication
- Role-Based Access Control
- CRUD Operations
- Django ORM
- Database Design
- Session Management
- File Upload Handling
- Template Inheritance
- Form Validation
- User Authorization
- Frontend Integration with Django

---

## 👨‍💻 Author

**Minciya K S**

Bachelor of Computer Applications (BCA)

GitHub: https://github.com/minciyaks

---

## 📄 License

This project was developed for educational purposes as part of academic learning.

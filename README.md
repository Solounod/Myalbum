

# 📸 My Album | Personal Photo Gallery

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

> A secure, modern, and responsive web application for managing personal photo collections. Built with a focus on clean architecture, user privacy, and intuitive UI/UX design.

---

## 🖼️ Project Overview      

**My Album** is a full-stack web application designed to simulate a private digital asset management system. It allows users to create themed albums, upload high-quality images, and manage their gallery in a secure environment.

The project demonstrates proficiency in **Django MVT architecture**, **User Authentication flows**, **CRUD operations**, and **Modern Frontend Development** using Bootstrap 5 and vanilla JavaScript for interactive elements like Lightbox viewing.

## ✨ Key Features

### 🔐 User Management
* **Secure Authentication:** Complete Login/Register system with session management.
* **Password Recovery:** Integrated SMTP flow for password resets via email.
* **Privacy First:** Users can only access, edit, or delete their own albums and photos.

### 📂 Gallery & Asset Management
* **Dynamic Albums:** Create, update, and delete albums to organize photos by themes.
* **Smart Uploads:** Image handling with validation.
* **Interactive Gallery:**
    * **Lightbox Zoom:** Custom JavaScript implementation to view images in full screen without reloading.
    * **Download & Share:** Direct download links for stored images.
* **Pagination:** Optimized performance using Django Paginator for large collections.

### 🎨 UI/UX Design
* **Modern Interface:** Glassmorphism effects, card-based layout, and smooth CSS transitions.
* **Fully Responsive:** optimized for Mobile, Tablet, and Desktop using Bootstrap 5 grid system.
* **User Feedback:** Interactive alerts and confirmation modals for destructive actions (deletions).

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | Python & Django | Core logic, ORM, and Routing. |
| **Frontend** | HTML5 / CSS3 | Semantic markup and custom styling (Glassmorphism). |
| **Framework** | Bootstrap 5 | Responsive grid and UI components. |
| **Scripting** | JavaScript (ES6) | DOM manipulation for the Lightbox feature. |
| **Admin** | Django Jazzmin | Enhanced, customizable admin dashboard interface. |
| **Database** | SQLite | Development database (Scalable to PostgreSQL). |

---

## 📸 Screenshots

*(Place your screenshots here. See instructions below)*

| **Dashboard** | **Lightbox View** |
|:---:|:---:|
| ![Dashboard](screenshots/dashboard.png) | ![Lightbox](screenshots/zoom.png) |

| **Albums** | **Detail album view** |
|:---:|:---:|
| ![Albums](screenshots/albums.png) | ![Detail-album](screenshots/albumdetail.png) |

| **Mobile View** | **Login Screen** |
|:---:|:---:|
| ![Mobile](screenshots/dashboard-mobile.png) | ![Login](screenshots/loginmobile.png) |

| **Custom admin** | 
|:---:|
| ![Mobile](screenshots/customadmin.png) | 

---

## 🚀 Installation & Setup

If you want to run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Solounod/Myalbum.git
    cd my-album
    ```

2.  **Create and activate a Virtual Environment:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # Mac/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up the Database:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5.  **Create a Superuser (Optional):**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the Server:**
    ```bash
    python manage.py runserver
    ```

7.  Access the app at `http://127.0.0.1:8000/`

---

## 📬 Contact & Credits

This project was designed and developed by **Ignacio Rojas Aravena**.

* **LinkedIn:** [www.linkedin.com/in/ignacio-rojas-aravena](https://www.linkedin.com/in/ignacio-rojas-aravena)
* **Email:** [rojas.ignacio.a.1@gmail.com](mailto:rojas.ignacio.a.1@gmail.com)

---
*© 2025 Ignacio Rojas Aravena. All Rights Reserved.*


# 🏋️ AI-Powered Gym Management System

A modern, high-performance Gym Management System built with **FastAPI**, featuring **Facial Recognition Attendance**, **ML-based Diet & Workout Recommendations**, and an **AI Chatbot**.

---

## 🚀 Key Features

### 🔐 Authentication & Roles
- **JWT-based Security**: Secure login and registration.
- **Role-Based Access Control (RBAC)**: Different permissions for Admins, Trainers, and Members.

### 🤖 AI & Machine Learning
- **Facial Recognition Attendance**: Mark attendance using DeepFace and OpenCV.
- **ML Recommendations**: Get personalized diet and workout plans based on age, BMI, and goals.
- **AI Chatbot**: A smart fitness assistant powered by local LLM (TinyLlama via Ollama).

### 📋 Management Modules
- **Member & Trainer Management**: CRUD operations for gym staff and clients.
- **Attendance Tracking**: Supports both Face Recognition and QR Code scanning.
- **Payment Processing**: Track memberships and payments.
- **Notifications**: Automated system notifications for members.
- **Membership Expiry**: Automatic daily checks for membership status.

---

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: [PostgreSQL](https://www.postgresql.org/) with [SQLAlchemy ORM](https://www.sqlalchemy.org/)
- **Authentication**: [Python-jose](https://python-jose.readthedocs.io/) (JWT), [Passlib](https://passlib.readthedocs.io/) (Bcrypt)
- **Computer Vision**: [DeepFace](https://github.com/serengil/deepface), [OpenCV](https://opencv.org/)
- **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/), [Pandas](https://pandas.pydata.org/), [Joblib](https://joblib.readthedocs.io/)
- **AI Backend**: [Ollama](https://ollama.com/) (Local LLM)
- **Utilities**: [QRCode](https://github.com/lincolnloop/python-qrcode), [Pillow](https://python-pillow.org/)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Gym_Management_System
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
Ensure **PostgreSQL** is running and create a database named `gym_management`. Update the connection string in `data/connection.py`:
```python
DATABASE_URL = "postgresql://postgres:password@localhost:5432/gym_management"
```

### 5. Start Ollama (For Chatbot)
Ensure Ollama is installed and the `tinyllama` model is pulled:
```bash
ollama run tinyllama
```

### 6. Run the Application
```bash
uvicorn main:app --reload
```
The API will be available at: `http://127.0.0.1:8000`  
Documentation (Swagger UI): `http://127.0.0.1:8000/docs`

---

## 📂 Project Structure

```text
Gym_Management_System/
├── data/           # DB Connection and Dependencies
├── models/         # SQLAlchemy Database Models
├── schemas/        # Pydantic Data Validation Schemas
├── routers/        # API Endpoints (Modularized)
├── services/       # Business Logic & AI/ML Integrations
├── utils/          # Security, JWT, and QR Utilities
├── ML/             # Datasets and Pre-trained Models
├── member_faces/   # Registered face images
└── main.py         # Application Entry Point
```

---

## 📡 API Endpoints (Brief)

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/auth/register` | POST | Register a new user |
| `/auth/login` | POST | Get JWT Access Token |
| `/face-attendance` | POST | Mark attendance via Face Recognition |
| `/ml-diet` | GET | Get ML-based Diet recommendations |
| `/chatbot` | POST | Chat with the AI Fitness Assistant |
| `/members` | GET/POST | Manage Gym Members |
| `/payments` | POST | Process membership payments |

---

## 📝 License
This project is for educational purposes. Feel free to use and modify!

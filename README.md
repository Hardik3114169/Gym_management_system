# Project Documentation - AI Gym Management System

This document provides a comprehensive overview of the AI Gym Management System, detailing the tools, libraries, models, concepts, and system design used in the project.

---

## 1. Project Overview

The AI Gym Management System is a modern web application designed to streamline gym operations and enhance member experience using Artificial Intelligence. It features role-based access control (Admin, Trainer, Member), attendance tracking via QR codes and Face Recognition, and an AI-powered fitness chatbot.

---

## 2. Tech Stack, Tools & Libraries

### 2.1 Frontend
- **Framework**: React.js (built with Vite)
- **Styling**: Tailwind CSS for responsive and modern UI.
- **Routing**: React Router for navigation.
- **HTTP Client**: Axios (wrapped in `api.js`) for backend communication.

### 2.2 Backend
- **Framework**: FastAPI (Python) - chosen for its speed and automatic documentation.
- **Database ORM**: SQLAlchemy - for database mapping and queries.
- **Database**: SQLite (default, based on standard local file usage).
- **Authentication**: JWT (JSON Web Tokens) using `python-jose`.
- **Password Hashing**: `passlib` with bcrypt.

### 2.3 AI & Machine Learning
- **Face Recognition**: `face_recognition` library (built on dlib) for identifying members/trainers.
- **Computer Vision**: OpenCV (`cv2`) for image processing and manipulation.
- **NLP / Chatbot**: Hugging Face `transformers` library.
  - **Model**: `TinyLlama/TinyLlama-1.1B-Chat-v1.0` - a lightweight causal language model.
- **Deep Learning Framework**: PyTorch (`torch`) - used by the transformers library.

---

## 3. Component Details & Usage

### 3.1 Authentication & Authorization
- **Location**: `routers/auth_router.py`, `data/auth_dependencies.py`, `utils/jwt_handler.py`.
- **Details**: Handles user registration, login, and token verification.
- **Concepts**:
  - **JWT Token**: Issued on login, contains user ID (email) and role.
  - **Role-Based Access Control (RBAC)**: Restricts access to specific routes based on roles (`admin`, `trainer`, `member`).

### 3.2 Member & Trainer Management
- **Location**: `routers/member_router.py`, `models/member.py`, `models/trainer.py`.
- **Details**: Admin can create members and trainers, assign emails, passwords, and capture face images.

### 3.3 Attendance System
- **Location**: `routers/attendance_router.py`, `models/attendance.py`, `frontend/src/pages/AttendancePage.jsx`.
- **Details**:
  - Admins can view all attendance.
  - Members/Trainers can mark their own attendance using the camera (Face Recognition).
- **Concepts**: Face encodings comparison using `face_recognition.compare_faces`.

### 3.4 AI Chatbot
- **Location**: `routers/chatbot_router.py`, `services/chatbot_service.py`, `frontend/src/pages/ChatbotPage.jsx`.
- **Details**: Provides a streaming chat interface for fitness-related questions.
- **Concepts**: Large Language Model (LLM) inference with streaming output using `TextIteratorStreamer`.

---

## 4. Key Concepts Used

1. **RESTful API**: Structured endpoints for communication between frontend and backend.
2. **Asynchronous Programming**: FastAPI uses `async`/`await` for efficient I/O operations.
3. **ORM (Object-Relational Mapping)**: Mapping Python classes to database tables.
4. **Facial Encoding**: Converting face images into a 128-dimension vector for comparison.
5. **Prompt Engineering**: Structuring inputs to the LLM (TinyLlama) to ensure it behaves as a fitness trainer.

---


### 5 Architecture Diagram

```mermaid
graph TD
    subgraph Frontend [React App]
        UI[User Interface] --> API_Client[Axios Client]
    end

    subgraph Backend [FastAPI Server]
        API_Client --> Routers[API Routers]
        Routers --> Auth[Auth Service / JWT]
        Routers --> Chatbot[Chatbot Service]
        Routers --> FaceRec[Face Recognition Service]
        Routers --> DB_Ops[Database Operations]
    end

    subgraph Storage & AI Models
        DB_Ops --> DB[(SQLite Database)]
        Chatbot --> LLM[TinyLlama Model]
        FaceRec --> Images[Stored Face Images]
    end
```

### 5.1 Explanation

1. **Frontend**: The user interacts with the React interface. Axios makes HTTP requests to the backend.
2. **Backend**: FastAPI receives requests and routes them to specific handlers (Routers).
   - **Auth Service**: Verifies tokens and permissions.
   - **Chatbot Service**: Loads the TinyLlama model and streams responses.
   - **Face Recognition**: Reads stored images and compares them with incoming camera frames.
3. **Storage**: Data is persisted in a SQLite database, and face images are stored on the local file system.

---

## 6. Folder Structure

- **`frontend/`**: React application (built with Vite).
  - **`src/pages/`**: UI pages (Dashboard, Members, Attendance, Chatbot, etc.).
  - **`src/components/`**: Reusable components (Sidebar, etc.).
  - **`src/services/`**: API communication layer (`api.js`).
- **`models/`**: SQLAlchemy database models (User, Member, Trainer, Attendance, etc.).
- **`routers/`**: FastAPI route handlers (API endpoints).
- **`schemas/`**: Pydantic models for request/response validation.
- **`services/`**: Business logic and heavy lifting (Chatbot service).
- **`data/`**: Database connection (`base.py`, `dependencies.py`) and auth dependencies.
- **`utils/`**: Helper functions (security, JWT handling).
- **`member_faces/`**: Directory where uploaded face images are stored for recognition.
- **`main.py`**: The entry point of the FastAPI application.

---

## 7. Application Flow

### 7.1 User Authentication Flow
1. **Request**: User enters email and password in the frontend login form.
2. **Process**: Frontend sends a POST request to `/login`. Backend verifies credentials against the database.
3. **Response**: If valid, backend returns a JWT access token. Frontend saves this token and the user's role in `localStorage` and redirects the user.

### 7.2 Face Attendance Flow
1. **Capture**: Member or Trainer opens the Attendance page and uses the camera to capture their face.
2. **Request**: Frontend sends the base64 image data to the `/face-attendance` endpoint.
3. **Process**: Backend decodes the image and uses the `face_recognition` library to compare it against all stored faces in the `member_faces/` directory.
4. **Action**: If a match is found, backend identifies the user and records their check-in or check-out time in the `Attendance` table.
5. **Response**: Backend returns success or failure message.

---

## 8. Docker Setup & Deployment

We have containerized the application using Docker and Docker Compose to make it easy to share and deploy.

### 8.1 What We Did
- **Dockerfile**: Created a multi-stage Dockerfile that builds the React frontend and runs the FastAPI backend in a Python 3.11 environment.
- **Docker Compose**: Orchestrated two services:
  - `db`: A PostgreSQL 15 database (replaced SQLite for production readiness).
  - `app`: The FastAPI application serving both API and the built React frontend.
- **Data Persistence**: Added volumes for PostgreSQL data, member face images, QR codes, and Hugging Face model cache.
- **Compatibility Fixes**: Resolved issues with `passlib` and newer `bcrypt` versions by using native bcrypt calls in `utils/security.py`.
- **CORS Fixes**: Updated the frontend to use relative API paths so it works seamlessly on `localhost` or any domain.

### 8.2 How to Run with Docker

1. **Start the containers**:
   ```powershell
   docker-compose up -d --build
   ```
   *(Note: The first time it runs, it will download the TinyLlama model which is about 2.2GB. This may take 5-10 minutes).*

2. **Create the Admin User**:
   Since the database starts empty, run the seed script to create the default admin:
   ```powershell
   docker-compose exec app python create_admin.py
   ```

3. **Access the App**:
   - URL: `http://localhost:8000`
   - Default Admin: `admin@example.com` / `admin123`

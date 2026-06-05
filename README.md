# 🚗 Car Vault - Advanced Vehicle Management System

A complete vehicle management system with MongoDB backend and Streamlit frontend.

## 🛠️ Prerequisites

- Node.js (v14+)
- Python (v3.8+)
- MongoDB (local or Atlas)

## 📦 Installation

### Backend

```bash
cd car-vault-backend
npm install
```

### Frontend (Streamlit)

```bash
cd streamlit-app
pip install -r requirements.txt
```

## 🚀 Running the Application

### 1. Start MongoDB

Make sure MongoDB is running on `localhost:27017`

### 2. Start Backend Server

```bash
cd car-vault-backend
node server.js
```

The backend will run at: `http://localhost:5000`

### 3. Start Streamlit Frontend

```bash
cd streamlit-app
streamlit run app.py
```

The frontend will open at: `http://localhost:8501`

## 📱 Features

- **Add Vehicle** - Complete form with all vehicle details
- **Vehicle Marketplace** - Browse with filters and sorting
- **Vehicle Details** - Full specs with 3D viewer
- **Buy / Sell** - Purchase vehicles system
- **Analytics Dashboard** - Charts and insights

## 🗂️ Project Structure

```
Car-Vault-Project/
├── backend/
│   ├── models/Car.js
│   ├── routes/carRoutes.js
│   ├── server.js
│   ├── package.json
│   └── .env
│
└── streamlit-app/
    ├── app.py
    ├── api_helper.py
    └── requirements.txt
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/cars | Add new car |
| GET | /api/cars | Get all cars |
| GET | /api/cars/:id | Get single car |
| PUT | /api/cars/:id | Update car |
| PUT | /api/cars/:id/buy | Buy car (mark sold) |
| DELETE | /api/cars/:id | Delete car |
| GET | /api/cars/analytics/summary | Get analytics |

## 🎨 Tech Stack

- **Frontend**: Streamlit (Python)
- **Backend**: Node.js + Express
- **Database**: MongoDB + Mongoose
- **Charts**: Plotly
- **3D Viewer**: model-viewer
- **3D Animation**: optional turntable auto-rotation (see `3d-car-animation.html` for a standalone demo)



## ⚠️ Important Notes

1. The React frontend in `car-vault-frontend/` is no longer needed
2. The main frontend is now the Streamlit app in `streamlit-app/`
3. Make sure MongoDB is running before starting the backend
4. The API must be running before opening Streamlit

## 🎯 Quick Start

```bash
# Terminal 1 - MongoDB
mongod

# Terminal 2 - Backend
cd car-vault-backend
npm install
node server.js

# Terminal 3 - Frontend
cd streamlit-app
pip install streamlit requests pandas plotly
streamlit run app.py
```

Then open `http://localhost:8501` in your browser!


# 🕶️ VeilVision – AI-Powered De-Identification MVP

This is the MVP for **VeilVision**, an AI system that anonymizes faces in images.

## 🚀 Run with Docker
```bash
git clone <your-repo-url>
cd veilvision-mvp
docker-compose up --build
```
- Frontend → http://localhost:3000  
- Backend → http://localhost:5000  

## 🛠️ Run locally (dev mode)
### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```
### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 📌 Features
- Upload an image
- Automatic face detection & anonymization (Gaussian blur)
- Download anonymized result

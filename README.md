# Food Delivery Time Predictor

A professional-looking Flask web app to estimate food delivery time using distance, order size,
traffic level, and weather.

## ✨ Features
- Modern UI (responsive, clean, dark gradient)
- Simple prediction endpoint (`/predict`)
- Ready for Render deployment

## ▶️ Run Locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://localhost:5000

## 🚀 Deploy on Render (Web Service)
1. Push this folder to GitHub.
2. On Render, create **New → Web Service** and connect your repo.
3. **Runtime**: Python 3.x
4. **Build Command**: `pip install -r requirements.txt`
5. **Start Command**: `gunicorn app:app`
6. Deploy. Your service will be available at a public URL.

> Tip: This repo includes `render.yaml` so you can also use **Blueprints** for one-click deploy.

## 📁 Structure
```
food-delivery-time-predictor/
├─ static/
│  ├─ style.css
│  └─ script.js
├─ templates/
│  └─ index.html
├─ app.py
├─ requirements.txt
└─ render.yaml
```

## 🔁 Replacing the Simulated Logic
Swap the formula in `app.py` with your real ML model later (e.g., load a `.pkl` and use it inside `/predict`).

---
Developed by Goutham, Thanveesh, Anjan & Nishanth

# MyFirstApp - Bitcoin Price Tracker 🪙

> โปรเจกต์แรก! ดึงราคา Bitcoin สดจาก Binance API และแสดงผลแบบ Real-time

## 👥 ทีมงาน

| ชื่อเล่น | ตำแหน่ง | งาน |
|---------|---------|-----|
| เอ A | Architect | ออกแบบโครงสร้างโฟลเดอร์ + สร้าง Repository |
| ดี D | Backend | เขียน app.py - ดึงราคา Bitcoin จาก Binance |
| ซี C | Frontend | ออกแบบ index.html แสดงผลราคา |
| อี E | Tester | ตรวจสอบ Bug + สร้าง Dockerfile |

## 🛠 Tech Stack

- **Backend:** Python + Flask
- **API:** Binance Public API (ไม่ต้องใช้ API Key)
- **Frontend:** HTML + CSS + Vanilla JS
- **Container:** Docker

## 📁 โครงสร้างโฟลเดอร์

```
MyFirstApp/
├── app/
│   ├── __init__.py
│   ├── app.py              # Backend - Flask API
│   ├── static/
│   │   └── css/
│   └── templates/
│       └── index.html      # Frontend - UI
├── tests/
│   └── test_app.py         # Unit Tests
├── Dockerfile              # Docker deployment
├── requirements.txt        # Python dependencies
└── README.md
```

## 🚀 วิธีรัน

### Local
```bash
pip install -r requirements.txt
python -m app.app
# เปิด http://localhost:5000
```

### Docker
```bash
docker build -t myfirstapp .
docker run -p 5000:5000 myfirstapp
```

## ✅ Run Tests
```bash
pytest tests/
```

# Dockerfile - Bitcoin Price Tracker
# Task: อี E - ตรวจสอบ Bug และสร้าง Dockerfile

FROM python:3.11-slim

WORKDIR /app

# ติดตั้ง dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอก source code
COPY app/ ./app/

# เปิด port
EXPOSE 5000

# รัน application
CMD ["python", "-m", "app.app"]

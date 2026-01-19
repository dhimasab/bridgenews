# Menggunakan base image Python yang ringan
FROM python:3.11-slim

# Mengatur working directory di dalam container
WORKDIR /app

# Menyalin requirements terlebih dahulu untuk optimasi cache
COPY requirements.txt .

# Menginstal library yang diperlukan
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh kode ke dalam container
COPY . .

# Menjalankan script utama
# PYTHONUNBUFFERED=1 memastikan log langsung muncul di Portainer/Console
ENV PYTHONUNBUFFERED=1

CMD ["python", "main.py"]
# Menggunakan Python versi 3.14 dengan base image slim sebagai fondasi image aplikasi
FROM python:3.14-slim

# Mencegah Python membuat file .pyc (bytecode) agar direktori project tidak dipenuhi file cache
ENV PYTHONDONTWRITEBYTECODE=1

# Memastikan output Python langsung ditampilkan ke terminal tanpa buffering
ENV PYTHONUNBUFFERED=1

# Menentukan direktori kerja utama di dalam container
# Seluruh perintah berikutnya akan dijalankan dari direktori /app
WORKDIR /app

# Menyalin file requirements.txt dari host ke direktori /app di dalam container
COPY requirements.txt .

# Menginstal seluruh dependencies Python yang tercantum dalam requirements.txt
# --no-cache-dir mencegah pip menyimpan cache paket sehingga ukuran image lebih efisien
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh isi project dari host ke direktori /app di dalam container
# File dan folder yang tercantum dalam .dockerignore tidak ikut disalin
COPY . .

# Mendokumentasikan bahwa aplikasi menggunakan port 8000 di dalam container
EXPOSE 8000

# Menentukan perintah utama yang dijalankan ketika container dimulai
# Menjalankan development server Django pada 0.0.0.0 agar dapat diakses dari luar container
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
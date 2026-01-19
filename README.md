# Zomato Delivery Performance Dashboard 📦🚴‍♂️

## 📌 Project Overview
Project ini merupakan bagian dari **Final Project Data Analysis** selama mengikuti **Bootcamp Data Science & Data Analyst di Dibimbing.id**.  
Tujuan utama proyek ini adalah menganalisis performa operasional pengiriman Zomato dengan fokus pada **waktu pengiriman, rating pelanggan, kondisi lalu lintas, dan faktor operasional lainnya**, serta menyajikannya dalam bentuk **dashboard interaktif menggunakan Streamlit**.

Hasil analisis diharapkan dapat membantu stakeholder dalam:
- Memahami pola performa pengiriman
- Mengidentifikasi faktor yang memengaruhi kepuasan pelanggan
- Memberikan rekomendasi berbasis data untuk peningkatan layanan

---

## 🎯 Problem Statement
Bagaimana performa pengiriman Zomato berdasarkan waktu ke waktu dan faktor operasional, serta faktor apa saja yang paling memengaruhi **delivery time** dan **customer ratings**?

### Objective:
- Menganalisis tren pengiriman dari waktu ke waktu
- Mengidentifikasi hubungan antara delivery time dan rating pelanggan
- Menilai pengaruh traffic density, weather condition, dan city terhadap performa pengiriman

### Success Metrics:
- Rata-rata waktu pengiriman (Average Delivery Time)
- Rata-rata rating pelanggan
- Total delivery orders
- Distribusi delivery berdasarkan traffic, cuaca, dan kota

---

## 📊 Dataset
- **Sumber**: Kaggle – Zomato Delivery Operations Analytics Dataset  
- **Format**: CSV  
- **Periode Data**: Maret – April  
- **Jenis Data**:
  - Data numerik (delivery time, rating, usia kurir)
  - Data kategorikal (traffic density, weather, city)
  - Data waktu & tanggal

---

## 🧹 Data Processing & Cleaning
Beberapa tahapan utama data processing yang dilakukan:
- Mengganti nilai koordinat 0.0 dengan NaN
- Imputasi nilai numerik menggunakan median
- Imputasi nilai kategorikal dan waktu menggunakan modus
- Standarisasi format waktu (HH:MM)
- Konversi kolom tanggal ke format datetime
- Penghapusan outlier yang tidak realistis (usia, rating, koordinat)

Langkah ini bertujuan memastikan data **bersih, konsisten, dan siap dianalisis**.

---

## 📈 Exploratory Data Analysis (EDA)
Analisis eksploratif dilakukan untuk menemukan pola dan insight awal, meliputi:
- Tren jumlah pengiriman dari waktu ke waktu
- Distribusi delivery time
- Hubungan antara delivery time dan rating pelanggan
- Pengaruh traffic density dan weather condition terhadap waktu pengiriman

Visualisasi utama:
- Line chart
- Bar chart
- Histogram
- Scatter plot

---

## 📊 Dashboard Overview
Dashboard dibangun menggunakan **Streamlit** dan **Plotly** dengan beberapa komponen utama:
- KPI Cards (Total Orders, Average Delivery Time, Average Rating)
- Delivery Trend Over Time
- Relationship Between Delivery Time & Ratings
- Distribution by Traffic Density, Weather, and City

Dashboard dirancang agar mudah dipahami oleh stakeholder non-teknis.

---

## 💡 Key Insights
- Terdapat kecenderungan **rating pelanggan menurun seiring meningkatnya delivery time**
- Traffic density tinggi berkontribusi pada waktu pengiriman yang lebih lama
- Terjadi **penurunan jumlah pengiriman dari Maret ke April**
- Kota dengan traffic lebih padat menunjukkan rata-rata delivery time lebih tinggi

---

## ✅ Conclusion & Recommendation
**Conclusion:**
Performa pengiriman Zomato dipengaruhi secara signifikan oleh faktor operasional seperti traffic density dan delivery time, yang berdampak langsung pada kepuasan pelanggan.

**Recommendation:**
- Optimasi alokasi kurir pada area dengan traffic tinggi
- Penyesuaian estimasi waktu pengiriman saat peak hours
- Monitoring performa pengiriman secara berkala melalui dashboard interaktif

---

## 🛠 Tools & Technologies
- Python
- Pandas
- Streamlit
- Plotly
- Git & GitHub

---

## 👤 Author
Lhedya Monica Ismon

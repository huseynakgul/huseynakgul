# Berber Randevu Uygulaması (Barber Appointment App)

Bu proje, müşterilerin berberlerden randevu almasını sağlayan ve berberlerin randevularını yönetmesine olanak tanıyan modern bir web uygulamasıdır.

## 🚀 Başlangıç

Projeyi yerel ortamınızda çalıştırmak için aşağıdaki adımları takip edin.

### Ön Koşullar

- **Node.js** (v14 veya üzeri)
- **npm** (Node Package Manager)

---

### 1. Backend Kurulumu ve Çalıştırma

Backend, Node.js ve Express ile geliştirilmiştir. Veritabanı olarak SQLite kullanır (kurulum gerektirmez).

1. Terminali açın ve `barber_app/backend` klasörüne gidin:
   ```bash
   cd barber_app/backend
   ```

2. Gerekli paketleri yükleyin:
   ```bash
   npm install
   ```

3. `.env` dosyasını oluşturun (Zaten varsa bu adımı atlayabilirsiniz):
   ```bash
   echo "PORT=3000" > .env
   echo "JWT_SECRET=gizli_anahtar_buraya" >> .env
   ```

4. Sunucuyu başlatın:
   ```bash
   node server.js
   ```

   Sunucu **http://localhost:3000** adresinde çalışmaya başlayacaktır.

---

### 2. Frontend Kurulumu ve Çalıştırma

Frontend, React ve Vite ile geliştirilmiştir.

1. Yeni bir terminal penceresi açın ve `barber_app/frontend` klasörüne gidin:
   ```bash
   cd barber_app/frontend
   ```

2. Gerekli paketleri yükleyin:
   ```bash
   npm install
   ```

3. Uygulamayı geliştirme modunda başlatın:
   ```bash
   npm run dev
   ```

   Uygulama genellikle **http://localhost:5173** adresinde çalışacaktır. Terminaldeki linke tıklayarak tarayıcınızda açabilirsiniz.

---

## 🛠 Kullanım Senaryoları

### Berber Olarak
1. **Kayıt Ol** sayfasına gidin.
2. Formu doldurun ve **Hesap Türü** olarak **Berber** seçeneğini işaretleyin.
3. Giriş yaptıktan sonra **Yönetim Paneli**ne yönlendirileceksiniz.
4. Buradan **Yeni Hizmet Ekle** formunu kullanarak hizmetlerinizi (örn: Saç Kesimi, 30dk, 100TL) ekleyin.
5. Randevularınızı bu ekranda görüntüleyebilirsiniz.

### Müşteri Olarak
1. **Kayıt Ol** sayfasına gidin (Hesap Türü: Müşteri).
2. Giriş yapın.
3. Ana sayfada listelenen berberlerden birini seçin ve **Randevu Al** butonuna tıklayın.
4. **Hizmet**, **Tarih** ve **Saat** seçimi yaparak randevunuzu onaylayın.
5. **Randevularım** sayfasından geçmiş ve gelecek randevularınızı takip edebilirsiniz.

## 📂 Proje Yapısı

- `backend/`: API, Veritabanı Modelleri (Sequelize), Authentication.
- `frontend/`: React UI, Tailwind CSS, Sayfalar (Login, Dashboard, Booking).

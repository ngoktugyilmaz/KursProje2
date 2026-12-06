# 📚 KursProje2

Kurs öğrencilerinin yönetildiği, **Veli** ve **Yönetici** rollerine sahip konsol tabanlı öğrenci takip uygulaması.

![Platform](https://img.shields.io/badge/platform-konsol-informational)
![Durum](https://img.shields.io/badge/durum-aktif-brightgreen)

## 📖 Hakkında

KursProje2, kurs öğrencilerinin bilgilerini yönetmek ve velilerin öğrencilerini takip edebilmesi için geliştirilmiş bir konsol uygulamasıdır. Uygulama iki farklı kullanıcı rolü sunar:

- **Yönetici:** Öğrenci ekleme, silme ve listeleme işlemlerini yapar.
- **Veli:** Ödevleri, öğretmen notlarını ve giriş bilgilerini görüntüler.

## ✨ Özellikler

### 👨‍👩‍👧 Veli Paneli
- **Ödevler:** Öğrencinin ödevlerini görüntüleme
- **Öğretmen Notu:** Öğretmenin bıraktığı notları okuma
- **Giriş Bilgileri:** Hesap giriş bilgilerini görüntüleme

### 🛡️ Yönetici Paneli
- **Öğrenci Ekle:** Sisteme yeni öğrenci kaydetme
- **Öğrenci Sil:** Kayıtlı öğrenciyi sistemden kaldırma
- **Öğrenci Listele:** Tüm öğrencileri listeleme

## 🖼️ Ekran Görüntüleri

### Giriş Menüsü
![Giriş Menüsü](Ekran_g%C3%B6r%C3%BCnt%C3%BCs%C3%BC_2026-12-06_122459.png)

### Veli Menüsü
![Veli Menüsü](Ekran_g%C3%B6r%C3%BCnt%C3%BCs%C3%BC_2026-12-06_122522.png)

### Yönetici Menüsü
![Yönetici Menüsü](Ekran_g%C3%B6r%C3%BCnt%C3%BCs%C3%BC_2026-12-06_122550.png)

## 🧭 Menü Akışı

```
GİRİŞ MENÜ
├── 1 - Veli
│   ├── 1 - Ödevler
│   ├── 2 - Öğretmen Notu
│   └── 3 - Giriş Bilgileri
├── 2 - Yönetici
│   ├── 1 - Öğrenci Sil
│   ├── 2 - Öğrenci Ekle
│   └── 3 - Öğrenci Listele
└── 3 - Çıkış
```

## 🚀 Kurulum

```bash
git clone https://github.com/ngoktugyilmaz/KursProje2.git
cd KursProje2
```

## ▶️ Kullanım

1. Projeyi kendi geliştirme ortamında (Visual Studio, IDE vb.) açıp derleyerek çalıştır.
2. Giriş menüsünde rolüne ait numarayı yazıp **Enter**'a bas.
3. Açılan menüden yapmak istediğin işlemin numarasını seç.
4. Uygulamadan çıkmak için giriş menüsünde **3 - Çıkış** seçeneğini kullan.

## 🗺️ Yol Haritası

- [x] Giriş menüsü ve rol seçimi
- [x] Veli paneli
- [x] Yönetici paneli (öğrenci ekle / sil / listele)
- [ ] Şifreli giriş sistemi
- [ ] Öğretmen paneli
- [ ] Verilerin kalıcı olarak saklanması

## 🤝 Katkıda Bulunma

1. Repoyu fork'la
2. Yeni dal oluştur (`git checkout -b ozellik/yeni-ozellik`)
3. Değişikliklerini commit'le (`git commit -m "Yeni özellik eklendi"`)
4. Dalı push'la (`git push origin ozellik/yeni-ozellik`)
5. Pull Request aç

## 👤 Geliştirici

**Göktuğ Yılmaz**
GitHub: [@ngoktugyilmaz](https://github.com/ngoktugyilmaz)

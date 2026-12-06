# Laman Web Mr Absorber — Servis Kereta Kelantan

Laman statik (HTML/CSS/JS tanpa framework) untuk **Mr Absorber**: pusat servis kereta & pakar suspension
di Kelantan sejak 2013. Tiga cawangan: **Pasir Mas, Kota Bharu (Jalan Kuala Krai, Batu 4) dan Pengkalan Chepa**.

## Kandungan laman
- **Cover / intro** (sebelum masuk laman utama): logo Mr Absorber "melantun" seperti absorber, kilauan pada logo,
  cahaya merah/hijau, lantai grid bergerak, bar loading → butang **Masuk Website** (tirai meluncur ke atas).
  Dipaparkan **sekali setiap sesi**; dilangkau jika pelawat datang terus ke bahagian (cth. `/#cawangan`).
  Auto-masuk selepas 9 saat. Uji semula: buka tab baharu / mod incognito. Langkau terus: tambah `?nocover` pada URL.
- **Laman utama** (`index.html`): hero bento, 6 servis (checking absorber, komponen suspension, servis bengkel & minyak hitam,
  aircond, diagnose, produk suspension), tempah 3 langkah, produk & jenama, 3 cawangan (alamat, telefon, WhatsApp setiap staf,
  Google Maps, Waze, peta bertab), galeri + lightbox, artikel, Tentang + Fakta Ringkas, 11 soalan lazim, CTA.
- **Butang WhatsApp** membuka dialog *Pilih Cawangan* — pelawat pilih staf (Aidil, Naz, Zul, Firdaus, Azim, Faiz).
  Mesej WhatsApp diisi automatik mengikut servis yang ditekan.
- **3 artikel SEO** (kata kunci *Servis Kereta Kelantan*) dalam `artikel/`:
  1. `servis-kereta-kelantan-panduan-lengkap/`
  2. `tanda-absorber-kereta-rosak/`
  3. `aircond-kereta-tak-sejuk-kelantan/`

## SEO & GEO
- `<title>`, meta description, canonical, hreflang `ms-MY`, Open Graph/Twitter (`assets/img/og-image.jpg`), geo-tag `MY-03` (Kelantan).
- JSON-LD: `Organization` + 3 cawangan `AutoRepair`/`AutoPartsStore` (alamat, telefon, waktu operasi KB, katalog servis),
  `FAQPage` (teks sama dengan FAQ yang dipaparkan), `Blog`, dan setiap artikel `BlogPosting` + `BreadcrumbList` + `FAQPage`.
- GEO (ChatGPT, Gemini, Perplexity, Claude): bahagian Tentang + Fakta Ringkas, `llms.txt`, `robots.txt` yang membenarkan perayap AI.
- `sitemap.xml` (dengan gambar), `site.webmanifest`, `404.html`.

## Struktur fail
```
index.html            laman utama (DIJANA — jangan edit terus)
artikel/              3 artikel + senarai artikel (DIJANA)
css/style.css         gaya (warna jenama merah/hijau/navy)
js/main.js            cover/intro, menu, animasi, dialog WhatsApp, galeri, peta
assets/img/           gambar WebP (480/960/1600) + og-image.jpg + logo
tools/data.py         ⭐ SEMUA maklumat perniagaan: cawangan, telefon, servis, jenama, FAQ, domain
tools/articles.py     ⭐ teks 3 artikel
tools/build.py        penjana laman
llms.txt robots.txt sitemap.xml 404.html site.webmanifest   (DIJANA)
```

## Cara menukar maklumat
1. Edit `tools/data.py` (cth. nombor telefon, waktu operasi, servis, FAQ) atau `tools/articles.py` (artikel).
2. Jalankan: `python3 tools/build.py`
3. Commit & push. Naikkan `VERSION` dalam `data.py` jika CSS/JS berubah.

**Tukar gambar:** simpan WebP baharu dengan nama sama dalam `assets/img/` (`nama-480.webp`, `nama-960.webp`).

## Deploy
- **Netlify (disyorkan):** Add new site → Import dari GitHub → repo ini → publish directory `.` (tiada build command).
- **GitHub Pages:** Settings → Pages → Deploy from a branch → `main` · `/ (root)`. Fail `.nojekyll` dan `CNAME` (mrabsorberkelantan.com) sudah ada.
- Selepas domain disambung: tukar `SITE` dalam `tools/data.py` kepada domain sebenar, jalankan build semula.

## Perlu disahkan / dibuat oleh pemilik
- [x] **Domain** — `https://mrabsorberkelantan.com` (fail `CNAME`). Jika domain bertukar, kemas kini `CNAME` dan `SITE` dalam `tools/data.py`.
- [ ] **Poskod Pasir Mas** — ditulis `17000` (mesej asal tertulis "1700"). Poskod Pengkalan Chepa tidak dimasukkan.
- [ ] **Waktu operasi** — hanya Kota Bharu (setiap hari 9:30 pagi–6:00 petang, dari gambar pintu kedai). Beri waktu Pasir Mas & Pengkalan Chepa.
- [ ] **Gambar cawangan Pengkalan Chepa** — guna gambar Mr Absorber + NNS Group Autocare; sahkan ini memang cawangan Pengkalan Chepa.
- [ ] **NNS Autoparts Sdn. Bhd.** sebagai pemilik (dibaca daripada papan tanda) — sahkan.
- [ ] **Pin Google Maps / koordinat GPS** setiap cawangan — sekarang peta mencari mengikut alamat. Hantar pautan pin untuk ketepatan.
- [ ] **Snapshot daripada video** (10 gambar `assets/img/*-480/-960.webp`) — resolusi asal video (464–576 px lebar). Nombor plat kereta pelanggan kelihatan dalam beberapa gambar; beritahu jika mahu dikaburkan. Gantikan dengan foto kamera sebenar bila ada untuk kualiti lebih tajam.
- [x] **Facebook** (facebook.com/mrabsorber.kelantan), **Instagram** (@mr.absorberkelantan) & **TikTok** (@mrabsorberpasirmas) — footer, blok ikuti di galeri, `sameAs`, llms.txt. Ubah dalam `SOCIAL` di `tools/data.py`.
- [ ] **Kenali Pemilik** (`OWNER` dalam `tools/data.py`) — sahkan ejaan "Klasik Traffik" dan tajuk ijazah (bidang) jika mahu ditambah.
- [x] **Lagu tema** `assets/audio/mr-absorber-kelantan.mp3` (60 s, 128 kbps) — dimainkan bila pelawat tekan "Masuk Website"; butang Lagu (kiri bawah) untuk main/henti. Tukar lagu: ganti fail dengan nama yang sama.
- [ ] Pautan **Google Business Profile** (untuk `sameAs` dan ulasan ★).
- [ ] Selepas terbit: daftar **Google Search Console** & **Bing Webmaster Tools**, hantar `sitemap.xml`,
      letak URL laman dalam Google Business Profile setiap cawangan.

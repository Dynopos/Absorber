# -*- coding: utf-8 -*-
"""Data perniagaan Mr Absorber — SATU sumber untuk laman, JSON-LD, llms.txt & sitemap.
Tukar maklumat di sini, kemudian jalankan:  python3 tools/build.py
"""

# Domain laman (sama dengan fail CNAME untuk GitHub Pages).
SITE = "https://mrabsorberkelantan.com"
VERSION = "20261206-2"          # naikkan setiap kali CSS/JS berubah (cache-busting)
UPDATED = "2026-12-05"          # tarikh kemas kini (ISO)
UPDATED_MS = "5 Disember 2026"

NAME = "Mr Absorber"
ALT_NAMES = ["Mr. Absorber", "MR Absorber", "Mr Absorber Kelantan", "Mr Absorber Servis Kereta Kelantan"]
LEGAL = "NNS Autoparts Sdn. Bhd."   # sijil SSM (Akta Syarikat 2016), diperbadankan 22 Feb 2023
SSM = "202301006228 (1500149-P)"
SSM_NEW, SSM_OLD = "202301006228", "1500149-P"
SLOGAN = "Pandu Kereta Lama Seakan Baru"
TAGLINE = "Pakar Servis Kereta Kelantan"
SINCE = "2013"
KEYWORD = "Servis Kereta Kelantan"

# Pemilik / pengasas — dipaparkan di bahagian "Kenali Pemilik" & JSON-LD (founder)
OWNER = {
    "name": "Mohd Nazri Mohamed",
    "role": "Pemilik & Pengasas Mr Absorber Kelantan",
    "img": "pemilik-mohd-nazri",
    "img_alt": "Mohd Nazri Mohamed, pemilik Mr Absorber Kelantan, duduk di bengkel Mr Absorber",
    "edu": "Ijazah Sarjana Muda, Universiti Malaya",
    "award": "Anugerah Usahawan Bimbingan MARA 2025",
    "badge": "Usahawan Bimbingan MARA 2025",
    "creds": [
        ("Pendidikan", "Ijazah Sarjana Muda — Universiti Malaya"),
        ("Anugerah", "Anugerah Usahawan Bimbingan MARA 2025"),
        ("Pengalaman", "Lebih 10 tahun dalam industri automotif"),
        ("Kelayakan", "Lesen Kewangan (MOF) untuk tender agensi kerajaan"),
    ],
    "path": [
        "Salesman alat ganti kereta",
        "Jurujual kereta Perodua",
        "Perunding di Klasik Traffik",
        "Pengasas Mr Absorber — pakar servis kereta Kelantan",
    ],
}

# Media sosial: (nama, URL, ikon, label paparan)
SOCIAL = [
    ("Facebook", "https://www.facebook.com/mrabsorber.kelantan/", "i-fb", "mrabsorber.kelantan"),
    ("Instagram", "https://www.instagram.com/mr.absorberkelantan/", "i-ig", "@mr.absorberkelantan"),
    ("TikTok", "https://www.tiktok.com/@mrabsorberpasirmas", "i-tt", "@mrabsorberpasirmas"),
]
DEFAULT_MSG = "Salam Mr Absorber, saya nak tanya tentang servis kereta."

BRANCHES = [
    {
        "id": "pasir-mas",
        "name": "Mr Absorber Pasir Mas",
        "area": "Pasir Mas",
        "street": "Lot 12406, Kampung Kasa, Jalan Pasir Pekan",
        "postal": "17000",
        "locality": "Pasir Mas",
        "full": "Lot 12406, Kampung Kasa, Jalan Pasir Pekan, 17000 Pasir Mas, Kelantan",
        "img": "pasukan-pasir-mas",
        "img_alt": "Pasukan Mr Absorber Pasir Mas di hadapan Bengkel Pemasangan Absorber dan cawangan Mr Absorber, Kampung Kasa",
        "people": [("Aidil", "60177947866", "017-794 7866"), ("Naz", "60182414891", "018-241 4891")],
        "hours": None,
        "extra": "Di lokasi sama: Bengkel Pemasangan Absorber (Bay 1 & Bay 2), servis minyak hitam, coating lampu dan kereta sewa pandu sendiri.",
    },
    {
        "id": "kota-bharu",
        "name": "Mr Absorber Kota Bharu",
        "area": "Kota Bharu",
        "street": "Tingkat Bawah, PT1508, Jalan Kuala Krai, Batu 4, Tunjong",
        "postal": "16010",
        "locality": "Kota Bharu",
        "full": "Tingkat Bawah, PT1508, Jalan Kuala Krai, Batu 4, Tunjong, 16010 Kota Bharu, Kelantan",
        "img": "cawangan-kota-bharu", "pos": "50% 64%",
        "img_alt": "Kedai Mr Absorber Kota Bharu (Tunjong) di PT1508 Jalan Kuala Krai Batu 4",
        "people": [("Zul", "60147506537", "014-750 6537"), ("Firdaus", "60176318676", "017-631 8676")],
        "hours": "Buka setiap hari · 9:30 pagi – 6:00 petang",
        "hours_spec": {"opens": "09:30", "closes": "18:00"},
        "extra": "Bengkel pemasangan di bahagian belakang premis.",
    },
    {
        "id": "pengkalan-chepa",
        "name": "Mr Absorber Pengkalan Chepa",
        "area": "Pengkalan Chepa",
        "street": "Lot 2330, Tingkat Bawah, Bangunan Koperasi Guru, Padang Bongor, Pengkalan Chepa",
        "postal": "",
        "locality": "Kota Bharu",
        "full": "Lot 2330, Tingkat Bawah, Bangunan Koperasi Guru, Padang Bongor, Pengkalan Chepa, Kota Bharu, Kelantan",
        "img": "cawangan-nns-autocare",
        "img_alt": "Cawangan Mr Absorber bersebelahan NNS Group Autocare dengan bengkel servis berbumbung",
        "people": [("Azim", "60174159582", "017-415 9582"), ("Faiz", "60179084897", "017-908 4897")],
        "hours": None,
        "extra": "Bersebelahan NNS Group Autocare — pusat servis kenderaan & rakan rasmi minyak pelincir Mannol. Dilengkapi mesin Chassis Road Simulator.",
    },
]

BRANDS = ["ProExpert", "KYB", "FTuned Racing", "4Flex", "Greber", "Proride", "Eibach", "H&R", "Saiko", "KSW", "HUKU"]
CARS = ["Proton", "Perodua", "Honda", "Toyota", "Mitsubishi", "Naza", "Kia"]

# Servis — kad bento. kind: feature (8/12), (4/12), wide (12/12)
SERVICES = [
    {
        "id": "checking-absorber", "kind": "feature", "red": False,
        "img": "chassis-road-simulator", "img_alt": "Kereta di atas mesin Chassis Road Simulator dengan set absorber KYB dan spring FTuned Racing",
        "badge": "Kepakaran Utama", "tag": "Suspension Check", "icon": "i-shock",
        "title": "Checking Absorber",
        "desc": "Kereta melantun, bunyi “tok-tok” bila lalu lubang atau rasa goyang di selekoh? Absorber anda diperiksa oleh juruteknik berpengalaman sejak 2013.",
        "items": [
            "Semakan kebocoran & keadaan absorber depan dan belakang",
            "Mesin Chassis Road Simulator untuk bantu kesan punca bunyi & hentakan",
            "Cadangan absorber ikut bajet & gaya pemanduan — standard, heavy duty atau performance",
            "Pemasangan oleh juruteknik di bay khas",
        ],
        "msg": "Salam Mr Absorber, saya nak buat checking absorber kereta.",
        "cta": "Tempah Checking",
    },
    {
        "id": "komponen-suspension", "kind": "", "red": True, "icon": "i-gear",
        "tag": "Full Suspension", "title": "Checking Komponen Suspension",
        "desc": "Bunyi dan gegaran tak semestinya datang daripada absorber. Seluruh sistem suspension disemak supaya punca sebenar yang dibaiki.",
        "items": [
            "Coil spring & spring seat",
            "Absorber mounting, boot & bump stop",
            "Bush, link stabilizer, ball joint & tie rod end",
            "Kesan haus tayar yang tidak sekata",
        ],
        "msg": "Salam Mr Absorber, saya nak buat checking komponen suspension.",
        "cta": "Tempah Checking",
    },
    {
        "id": "servis-bengkel", "kind": "", "red": False, "icon": "i-oil",
        "img": "semakan-enjin", "pos": "50% 62%", "img_alt": "Juruteknik Mr Absorber memeriksa ruang enjin kereta",
        "tag": "Workshop Service", "title": "Servis Bengkel & Minyak Hitam",
        "desc": "Servis berkala untuk kereta harian — tukar minyak hitam & penapis dengan pelincir Mannol sambil keadaan am kereta disemak.",
        "items": [
            "Tukar minyak hitam & penapis minyak",
            "Pilihan gred ikut kereta & bajet (5W-30, 10W-30, 10W-40)",
            "Coating lampu",
        ],
        "msg": "Salam Mr Absorber, saya nak tempah servis kereta / tukar minyak hitam.",
        "cta": "Tempah Servis",
    },
    {
        "id": "aircond", "kind": "", "red": True, "icon": "i-snow",
        "img": "servis-aircond-mesin", "pos": "50% 78%", "img_alt": "Mesin servis aircond kereta disambung ke sistem aircond di bengkel Mr Absorber",
        "tag": "Aircond", "title": "Masalah Aircond Kereta",
        "desc": "Aircond tak sejuk, sejuk sekejap-sekejap, berbau atau berbunyi? Cuaca panas Kelantan memang menguji sistem aircond — kami periksa puncanya.",
        "items": [
            "Aircond tak sejuk / kurang sejuk",
            "Kebocoran gas & tekanan sistem",
            "Blower, kipas & kompresor",
            "Bau hapak & penapis kabin",
        ],
        "msg": "Salam Mr Absorber, aircond kereta saya ada masalah. Nak buat checking.",
        "cta": "Check Aircond",
    },
    {
        "id": "diagnose", "kind": "", "red": False, "icon": "i-scan",
        "img": "full-checking-bawah-kereta", "pos": "50% 30%", "img_alt": "Juruteknik membuat full checking bahagian bawah kereta dengan senarai semak",
        "tag": "Diagnose", "title": "Diagnose Masalah Kereta",
        "desc": "Lampu amaran menyala, enjin bergegar, bunyi pelik atau stereng tak lurus? Ceritakan simptomnya — kami bantu kenal pasti punca.",
        "items": [
            "Bunyi pelik ketika memandu atau lalu bonggol",
            "Stereng bergetar / kereta lari ke kiri-kanan",
            "Enjin bergegar & lampu amaran di meter",
            "Boleh hantar video bunyi melalui WhatsApp dahulu",
        ],
        "msg": "Salam Mr Absorber, kereta saya ada masalah. Nak minta diagnose.",
        "cta": "Minta Diagnose",
    },
    {
        "id": "produk-suspension", "kind": "wide", "red": True, "icon": "i-box",
        "img": "axia-suspension-set", "img_alt": "Set lengkap absorber, spring performance, mounting, boot dan bump stop ProExpert untuk Perodua Axia",
        "badge": "Stok Lengkap", "tag": "Alat Ganti", "title": "Produk Komponen Suspension",
        "desc": "Mr Absorber ialah pusat servis & pengedar alat ganti kenderaan. Semua komponen suspension tersedia — daripada absorber standard hingga set performance dan coilover.",
        "items": [
            "Absorber depan & belakang — standard, heavy duty, performance",
            "Spring performance / spring rendah & coilover boleh laras",
            "Mounting, boot, bump stop & spring seat",
            "Jenama: " + ", ".join(BRANDS),
        ],
        "msg": "Salam Mr Absorber, saya nak tanya stok komponen suspension untuk kereta saya.",
        "cta": "Tanya Stok",
        "more": ("#produk", "Lihat Produk ↓"),
    },
]

PARTS = [
    ("Absorber Depan & Belakang", "Standard, heavy duty dan performance untuk lebih 70 model kereta."),
    ("Spring / Coil Spring", "Spring standard dan spring performance yang lebih rendah & stabil."),
    ("Coilover", "Suspension boleh laras ketinggian & kekerasan untuk peminat handling."),
    ("Absorber Mounting", "Mounting & bearing — punca biasa bunyi ketuk di bahagian depan."),
    ("Boot & Bump Stop", "Lindungi rod absorber daripada habuk & hentakan keras."),
    ("Spring Seat & Pad", "Alas spring supaya senyap dan tidak berkarat."),
]

GALLERY = [
    ("hero", "Pasukan Mr Absorber di cawangan Pasir Mas"),
    ("cawangan-kota-bharu", "Mr Absorber Kota Bharu (Tunjong) — Jalan Kuala Krai, Batu 4"),
    ("chassis-road-simulator", "Mesin Chassis Road Simulator di bengkel Mr Absorber"),
    ("axia-proexpert", "Perodua Axia — set ProExpert & minyak Mannol di Bay 1"),
    ("cawangan-nns-autocare", "Cawangan Mr Absorber & NNS Group Autocare"),
    ("axia-suspension-set", "Set lengkap suspension sebelum dipasang"),
    ("booth-expo", "Booth Mr Absorber di pameran automotif"),
    ("pasukan-pasir-mas", "Bengkel Pemasangan Absorber & Mr Absorber Pasir Mas"),
    ("chassis-simulator-pengkalan-chepa", "Chassis Road Simulator di cawangan Pengkalan Chepa"),
    ("juruteknik-bay-2", "Juruteknik Mr Absorber di Bay 2"),
    ("dinding-pameran-absorber", "Ruang menunggu dengan dinding pameran absorber & spring"),
    ("roda-atas-simulator", "Roda di atas plat Chassis Road Simulator — bantu kesan bunyi & hentakan"),
    ("set-proexpert-myvi", "Set absorber, spring & mounting ProExpert sebelum dipasang"),
    ("perbandingan-absorber", "Juruteknik terangkan beza absorber standard & sport"),
    ("cawangan-pengkalan-chepa", "Mr Absorber Pengkalan Chepa, bersebelahan NNS Group Autocare"),
]

# Soalan lazim — teks ini dipaparkan DAN dimasukkan ke FAQPage JSON-LD (mesti sama).
FAQ = [
    ("Di mana bengkel Mr Absorber di Kelantan?",
     "Mr Absorber ada 3 cawangan di Kelantan: (1) Pasir Mas — Lot 12406, Kampung Kasa, Jalan Pasir Pekan, 17000 Pasir Mas; "
     "(2) Kota Bharu — Tingkat Bawah, PT1508, Jalan Kuala Krai, Batu 4, Tunjong, 16010 Kota Bharu; "
     "(3) Pengkalan Chepa — Lot 2330, Tingkat Bawah, Bangunan Koperasi Guru, Padang Bongor, Pengkalan Chepa, Kota Bharu."),
    ("Adakah Mr Absorber buat servis kereta biasa seperti tukar minyak hitam?",
     "Ya. Sebagai pakar servis kereta Kelantan, Mr Absorber menyediakan servis bengkel berkala termasuk tukar minyak hitam dan penapis minyak "
     "menggunakan pelincir Mannol, dengan pilihan gred seperti 5W-30, 10W-30 dan 10W-40 mengikut kereta dan bajet."),
    ("Bagaimana nak tahu absorber kereta saya sudah rosak?",
     "Tanda biasa: kereta melantun beberapa kali selepas lalu bonggol, bunyi ketuk (“tok-tok”) di lubang, minyak bocor pada badan absorber, "
     "kereta menyelam ketika brek, condong di selekoh dan tayar haus tidak sekata. Bawa kereta ke mana-mana cawangan Mr Absorber untuk checking absorber dan komponen suspension."),
    ("Jenama absorber dan suspension apa yang ada di Mr Absorber?",
     "Antara jenama yang dijual dan dipasang: " + ", ".join(BRANDS) + ". Pilihan merangkumi absorber standard, heavy duty, performance, spring rendah dan coilover."),
    ("Kereta apa yang boleh diservis di Mr Absorber?",
     "Mr Absorber mengendalikan lebih 70 model kereta, termasuk Proton, Perodua, Honda, Toyota, Mitsubishi, Naza dan Kia. WhatsApp model dan tahun kereta anda untuk semakan stok part."),
    ("Adakah Mr Absorber baiki masalah aircond kereta?",
     "Ya. Mr Absorber membuat checking masalah aircond kereta seperti aircond tidak sejuk, sejuk sekejap-sekejap, berbau atau berbunyi, termasuk semakan kebocoran gas, blower, kipas dan kompresor."),
    ("Boleh diagnose kereta yang ada bunyi pelik atau lampu amaran menyala?",
     "Boleh. Terangkan simptom kepada cawangan terdekat melalui WhatsApp — anda juga boleh hantar video bunyi — kemudian bawa kereta untuk diagnosis oleh juruteknik."),
    ("Perlu buat temujanji sebelum datang?",
     "Disyorkan WhatsApp cawangan dahulu supaya slot bay dan stok part untuk kereta anda dapat disediakan, terutamanya untuk penukaran absorber dan set suspension."),
    ("Apakah waktu operasi Mr Absorber?",
     "Cawangan Kota Bharu (Tunjong, Jalan Kuala Krai Batu 4) dibuka setiap hari dari 9:30 pagi hingga 6:00 petang. Untuk cawangan Pasir Mas dan Pengkalan Chepa, sila hubungi cawangan melalui WhatsApp atau telefon."),
    ("Berapa harga tukar absorber atau servis kereta?",
     "Harga bergantung pada model kereta, jenama dan jenis part yang dipilih. WhatsApp model kereta anda ke cawangan terdekat untuk mendapatkan sebut harga."),
    ("Boleh beli alat ganti suspension sahaja tanpa pasang?",
     "Mr Absorber ialah pusat servis dan pengedar alat ganti kenderaan. Tanya cawangan terdekat tentang stok dan pembelian part untuk model kereta anda."),
    ("Siapa pemilik Mr Absorber Kelantan?",
     "Mr Absorber Kelantan dimiliki oleh Mohd Nazri Mohamed, lulusan Ijazah Sarjana Muda Universiti Malaya dan penerima Anugerah Usahawan Bimbingan MARA 2025. Beliau mempunyai lebih 10 tahun pengalaman dalam industri automotif — bermula sebagai salesman alat ganti kereta dan jurujual kereta Perodua — dan memiliki Lesen Kewangan (MOF) untuk tender agensi kerajaan."),
]

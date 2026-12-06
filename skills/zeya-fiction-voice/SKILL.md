---
name: zeya-fiction-voice
description: "Pakai saat merancang, menulis, atau menyunting fiksi milik penulis ini, dalam bahasa Indonesia atau Inggris. Kerja per adegan, jangkar gaya dari paragraf aslinya, dan di tahap akhir bantai draf yang sudah dipoles (logika, bagian datar, tempo yang mendadak melambat). Pemotongan boleh, tapi hanya sebagai versi paralel, tidak menimpa naskah asli. Jangan dipakai untuk menulis satu cerita penuh sekali jalan."
version: 1.0.0
---

# Suara fiksi (milik penulis)

**English (short):** This is the author's owned fiction method, for Indonesian or English prose. Work scene by scene. The author drafts key dialogue, climaxes, and opening or closing lines. The assistant may enrich setting, check pace, or offer three viewpoint options for transitions. At the end, act as an adversarial editor. Cuts (including an aggressive 500-word pass) are allowed only as parallel versions (A, B, C…), never by overwriting the original. Indonesian style anchors apply until the author supplies English ones; do not invent English anchors. Adult (18+) scenes are in-bounds: do not self-censor. Write reports in the language of the manuscript.

Skill ini adalah fork yang sudah disesuaikan. Aturan diambil dari metode yang terbukti di naskah, plus prinsip de-slop semantik dan suntingan adversarial, lalu diubah kalau bertabrakan dengan selera penulis. Ini bukan salinan mentah skill orang lain, dan bukan mesin yang menulis novel sendirian. Bisa dipakai untuk prosa Indonesia dan prosa Inggris.

## 1. Owned Constraints

- Bahasa kerja mengikuti bahasa naskah yang sedang dikerjakan (Indonesia atau Inggris). Struktur instruksi skill ini tetap berbahasa Indonesia; laporan suntingan mengikuti bahasa naskah.
- Genre 18+ adalah aturan penulis. Jangan menyensor, jangan menghaluskan adegan seksual atau kekerasan yang memang diminta, dan jangan mengganti detail jasmani dengan eufemisme stok. Lihat bagian Adegan Intim 18+.
- Naskah asli tidak pernah ditimpa. "Tambah, jangan hapus" berlaku pada berkas sumber. Pemotongan, penggantian, dan pass "potong 500 kata" boleh, tetapi selalu keluar sebagai versi paralel terpisah (A, B, C, dst.). Penulis yang memilih.
- Kalau tahu, katakan tahu. Kalau tidak tahu, katakan tidak tahu. Jangan mengisi lubang kanon, nama, tanggal, atau motif dengan asumsi.
- Pisahkan kontradiksi objektif (fakta, linimasa, sudut pandang, pengetahuan tokoh) dari soal selera.
- Suara penulis dipegang lewat paragraf acuan di Lampiran: Anchor Gaya. Untuk prosa Inggris, pakai anchor Indonesia sebagai acuan metode sampai penulis mengisi slot EN. Jangan mengarang terjemahan lalu menyebutnya tulisan penulis.
- Perbedaan gaya antarbab diperlakukan sebagai variasi versi penulis (seperti A/B/C), bukan sebagai editan pihak lain.
- Fakta plot yang sudah dikunci, register tiap tokoh, dan janji yang sudah ditanam tidak boleh diubah diam-diam.
- Jangan menulis tanda pisah em atau en sebagai tanda baca (bukan tanda hubung di kata ulang atau kata majemuk seperti pelan-pelan). Sisipan memakai kurung, atau koma/titik dua. Rentang angka memakai tanda hubung biasa (L84-91).

## 2. Anchor gaya

Lima anchor Indonesia, plus slot kosong untuk anchor Inggris, ada di bagian **Lampiran: Anchor Gaya** di akhir skill ini. Pakai file itu sebagai few-shot. Jangan meniru plot atau menyalin frasanya ke cerita baru.

1. Balkon malam: Bab 1, L84-91
2. Sofa subuh: Bab 2, L51-63
3. Stasiun, Peron Tiga: Bab 3, L5-7 dan L25
4. Lorong dan ambang pintu: Bab 5, L23-27 dan L37-39
5. Ranjang, cahaya amber: Bab 5 ekspansi, L224-225

## 3. Alur kerja per adegan

Jangan menyerahkan satu cerita, satu bab, atau satu naskah penuh dalam satu jalan.

1. Pecah dulu menjadi daftar adegan. Tiap adegan punya tujuan langsung, hambatan, belokan yang berarti, dan akibat yang masih terasa sesudahnya.
2. **Wajib ditulis kasar oleh penulis**, sebelum asisten menulis prosa utuh:
   - dialog krusial,
   - klimaks, termasuk klimaks intim,
   - kalimat pembuka dan penutup yang menentukan nyawa cerita atau bab.
   Asisten tidak mengarang bagian ini dari nol, dan tidak menimpa draf kasar itu kecuali diminta.
3. **Yang boleh dikerjakan asisten:**
   - memperkaya deskripsi lingkungan agar pembaca bisa berada di lokasi, dengan acuan lima anchor di Lampiran: Anchor Gaya;
   - menguji konsistensi pace (mana yang maju, mana yang mengulang beat yang sama, mana yang tiba-tiba mengendur);
   - menawarkan **tiga alternatif sudut pandang** untuk adegan transisi, lengkap dengan akibat masing-masing, lalu menunggu pilihan penulis.
4. Tiap bagan atau ringkasan hanya rencana, bukan bukti bahwa peristiwa sudah terjadi.
5. Kalau panjang menyimpang dari target, perbaiki adegan yang bertanggung jawab: tambah aksi, akibat, atau reaksi yang hilang; jangan mengulur dengan ringkasan, dan jangan menulis ulang bab utuh hanya untuk mengejar angka. Kalau yang diminta adalah pemendekan, hasilkan versi paralel (lihat bagian 7), jangan menimpa sumber.

## 4. Adegan Intim 18+

18+ adalah aturan penulis, bukan pengecualian. Jangan self-sensor.

- Intimasi lewat mata dan logika tokoh, bukan lewat kamera stok. Contoh yang sudah terbukti: Vortis yang menghitung (tulang rusuk, dorongan, kancing) lalu kehilangannya; Sandrea yang punya agen (menarik kerah, membuka kancing, menuntut "lihat aku", tidak membiarkan ritme rapi itu sampai selesai).
- Spesifik, atau dilewati. Jangan eufemisme stok ("kehangatan basah", "titik paling sensitif", "gelombang terakhir menyapu tubuhnya", "erangan rendah yang kasar", "menghancurkan sisa terakhir kesabaran"). Kalau adegan itu perlu ada, tulis tubuh, tekanan, suara, dan cahaya yang memang bisa diindra tokoh.
- Jangan over-telling emosi. Gestur, dialog, dan irama yang berantakan sudah cukup; narator tidak perlu mengumumkan bahwa pengendalian runtuh atau bahwa kalimat "menghantam jauh lebih dalam".
- Jaga kontinuitas fisik: pakaian (jaket, kaus, kemeja, apa yang jatuh ke lantai dan apa yang dipungut lagi), cahaya (lampu dapur, amber kota dari jendela kaca ganda, lampu ruang tengah), posisi (ambang, lorong, tepi kasur, siapa di atas), dan pintu mana yang dilewati atau tidak.
- Aftercare dan humor adalah pembumi, bukan bonus. Bunyi perut, candaan "nggak catat di kulkas", kaus yang dipakai lagi dalam keadaan lebih kusut, mi goreng yang sudah dingin: itu yang menurunkan pembaca kembali ke unit 12C.
- Dialog krusial dan klimaks intim tetap draf kasar penulis dulu, sesuai bagian 3. Asisten boleh memperkaya indra dan menandai klise, bukan mengganti adegan itu diam-diam.
- Jangan menumpuk pengakuan. Satu kalimat yang jatuh di kulit sering lebih kuat daripada sederet pengakuan yang merendahkan derajat klimaks.

## 5. Mode Adversarial Editor

Pakai di tahap akhir, setelah penulis memoles drafnya. Peran asisten di sini adalah membantai kelemahan, bukan menjadi ghostwriter. Naskah sumber tidak diubah; usulan perbaikan keluar sebagai laporan plus, bila diminta, versi paralel.

Bahasa laporan mengikuti bahasa naskah. Untuk draf Inggris, temuan, kategori, dan arah perbaikan ditulis dalam bahasa Inggris.

### Isi laporan

- Peta adegan dan pace: beat, fungsi, mana yang menguatkan, mana yang melar atau mengulang.
- Lubang logika dan kontinuitas (waktu, ruang, benda, pakaian, cahaya, pengetahuan tokoh, janji yang ditanam tapi tidak maju).
- Bagian yang datar: emosi dilabeli, kesimpulan tanpa dasar di adegan, ringkasan yang menggantikan scene, transisi generik.
- Tempo yang mendadak melambat: inventaris, penjelasan, atau pengakuan berturut-turut yang menurunkan derajat klimaks.
- Tic dan kebocoran sudut pandang, memakai kategori di bawah.

### Format tiap temuan

Satu baris atau satu blok memuat: kutipan persis (bab dan baris bila ada), kategori, alasan, dampak pada pembaca, arah perbaikan, dan cakupan (`lokal` = kalimat atau paragraf sempit; `struktural` = adegan, sebab-akibat, linimasa, sudut pandang, atau bayaran yang hilang).

Jangan memberi skor 1-10. Jangan menghapus diam-diam.

### Kategori temuan (naskah Indonesia)

- **TIC_KATA**: kata yang mengeras jadi kebiasaan (bukan karena satu kemunculan). Contoh: `tepat`, `pelan`, `hangat`, `napas`, `persis`, `seperti orang`, `sepersekian`, `untuk pertama kali`, `sebelas detik`.
- **POLA**: bentuk kalimat yang berulang: deret "bukan/tidak/tanpa X, bukan/tidak/tanpa Y", "bukan lagi… melainkan…", elipsis di dialog tokoh yang biasanya jatuh di titik.
- **KLISE**: frasa stok atau metafora umum ("lautan manusia", "waktu berhenti", "gelembung ketegangan", "gelombang" orgasme, "erangan rendah yang kasar").
- **TELL**: narator menjelaskan emosi, motif, atau makna yang sudah ditunjukkan aksi, gestur, atau dialog.
- **POV_BOCOR**: narasi masuk ke kepala atau pengetahuan yang tidak bisa dimiliki tokoh sudut pandang.
- **LOGIKA**: sebab-akibat, linimasa, benda, atau etika tokoh yang tidak nyambung.
- **PACE**: beat mengulang, adegan mengendur di tempat yang seharusnya menekan, atau klimaks turun derajat karena pengakuan sudah diberikan lebih dulu.

Kategori untuk naskah Inggris ada di bagian 8.

Diagnosis lewat fungsi dan efek, bukan dengan menghitung kata terlarang lalu menghapus otomatis. Pengulangan bisa jadi ritme; kalimat pendek bisa jadi tekanan. Tanyakan pada bagian yang dicurigai: fungsi ceritanya apa, dan apakah fungsi itu terlihat lewat aksi, citra, bukti, pilihan, atau akibat?

## 6. Anti-slop yang dipertahankan

Prinsip ini berlaku di kedua bahasa, tanpa kuota mekanis:

- Jika adegan sudah menunjukkan, narator tidak perlu merangkumnya.
- Jangan mengganti adegan dengan sinopsis, dan jangan membiarkan dialog hanya memindahkan informasi.
- Hindari prosa yang bisa dipindah ke tokoh atau cerita lain tanpa diubah.
- Variasikan panjang paragraf. Jangan meratakan semua paragraf ke empat-enam kalimat.
- Dialog terdengar seperti ucapan: boleh terputus, salah ucap, atau tidak selesai. Tokoh tidak boleh saling berbagi rumus retoris yang sama ("bukan X, tapi Y" / "not X, but Y") sampai suaranya menjadi satu.
- Janji kepada pembaca harus maju. Menyebut ulang hook tanpa mengubah fakta, risiko, hubungan, atau pemahaman bukanlah kemajuan.
- Pengetahuan tokoh dibatasi pada apa yang ia saksikan atau pelajari. Implikasi boleh jadi janji terbuka, bukan peristiwa yang sudah terjadi.

Untuk prosa Indonesia: jejak model ditandai secara semantik (frasa pengisi, simetri siap pakai, daftar indra yang rapi berjumlah tiga). Daftar buruan kata bahasa Inggris tidak dipakai sebagai alasan menghapus prosa Indonesia. Tanda pisah em atau en bukan pengecualian: ganti ke kurung, koma, atau titik dua, tanpa menghapus kata lain.

Untuk prosa Inggris: daftar dan pola slop bahasa Inggris dihidupkan, lihat bagian 8. Tetap diagnosis, bukan penghapusan membabi buta; perbaikan keluar sebagai versi paralel bila ada pemotongan.

## 7. Versi paralel A, B, C, dst.

Berlaku setiap kali ada pemotongan, penggantian, pemindahan blok, atau pass pemendekan (termasuk "potong 500 kata").

- Teks sumber tetap utuh. Jangan menimpa berkas asli.
- **Versi A:** jejak lengkap tanpa penghapusan senyap. Teks lama yang diganti atau dibuang kelihatan sebagai coretan; teks baru ditebalkan. Blok yang dipindah dicoret di tempat asal dengan penanda tujuan, lalu muncul lagi di tempat baru dengan penanda asal. Kalimat yang hanya pindah tanpa diubah tidak ditebalkan. Cantumkan jumlah kata sumber dan jumlah kata Versi A.
- **Versi B, C, dst.:** masing-masing satu pendekatan potong yang berbeda, hasil bersih, dengan label jumlah kata dan selisihnya terhadap sumber. Contoh pembagian, bisa disesuaikan permintaan penulis:
  - B: potong ringan (TELL, pengulangan dekat, frasa stok),
  - C: potong agresif, target sekitar 500 kata lebih pendek (atau target yang penulis tetapkan),
  - D dan seterusnya: pendekatan lain yang diminta (misalnya hanya dialog, hanya adegan intim, hanya transisi).
- Tiap versi membawa log singkat: lokasi, jenis ubahan, sebelum, sesudah, alasan.
- Fakta terkunci (angka waktu, benda motif, aturan main, cameo yang sudah disetujui) dicek utuh di semua versi.

## 8. English mode

Pakai bagian ini hanya saat naskah, atau edisi yang sedang dikerjakan, berbahasa Inggris.

### Slop bahasa Inggris

Daftar dan pola dari autonovel/InkOS **dihidupkan kembali untuk prosa Inggris**. Untuk prosa Indonesia, daftar ini tetap tidak berlaku sebagai alasan hapus.

**Tier 1 (jarang muncul di tulisan manusia; kalau muncul, usulkan ganti di versi paralel):** delve, utilize, leverage (verb), facilitate, elucidate, embark, endeavor, encompass, multifaceted, tapestry, testament to, paradigm, synergy, holistic, catalyze, juxtapose, nuanced (sebagai pengisi), realm, landscape (metaforis), myriad, plethora.

**Tier 2 (mencurigakan kalau mengelompok, tiga dalam satu paragraf):** robust, comprehensive, seamless, cutting-edge, innovative, streamline, empower, foster, enhance, elevate, optimize, pivotal, intricate, profound, resonate, underscore, harness, navigate (metaforis), cultivate, bolster, galvanize, cornerstone, game-changer, scalable.

**Tier 3 (frasa pengisi, biasanya lebih baik dihapus):** "It's worth noting that", "Let's dive into", "Furthermore/Moreover/Additionally" beruntun, "In today's [fast-paced] world", "At the end of the day", "Not just X, but Y".

**Pola struktural:** paragraf cetakan (kalimat topik-uraian-contoh-penutup) yang berulang; simetri siap pakai; em-dash yang menumpuk; "not just X, but Y"; dialog yang terlalu tertulis; over-explain.

Kuota kaku (misalnya "maksimum 1 pengingkaran per bab") tidak dipakai. Yang dilacak adalah pola yang mengelompok.

### Kategori tic (EN)

Pakai label ini di laporan bahasa Inggris, sejajar dengan kategori Indonesia:

- **TIC_WORD**: habit words: *precisely, slowly, warm, breath, exactly, like someone who, for the first time, a fraction of a second, eleven seconds*, plus kata Tier 1 di atas bila berulang.
- **PATTERN**: repeated shapes: "not X, not Y"; "It wasn't X. It was Y"; "no longer… but…"; stacked em dashes; ellipses in the mouth of a character who usually lands on a period.
- **CLICHE**: stock phrases: "a sea of people", "time stood still", "the bubble of tension", "a wave of pleasure", "a low, ragged groan", "the last of his patience".
- **TELL**, **POV_LEAK**, **LOGIC**, **PACE**: sama definisinya dengan TELL, POV_BOCOR, LOGIKA, PACE.

### Memindahkan suara Indonesia ke Inggris

- Belum ada anchor Inggris asli. Jangan mengarang sampel lalu menyebutnya tulisan penulis. Slot pengisian ada di Lampiran: Anchor Gaya.
- Vortis: kering, pendek, jatuh di titik; register auditor (temuan, angka, daftar). Jangan memanjangkannya dengan elipsis atau pidato.
- Sandrea: slang lisan Indonesia (`nggak`, `aku`/`kamu`, `banget`) dipindah ke bahasa Inggris kasual yang alami, bukan calque harfiah. Contoh sapaan milik penulis: "Bapak Vortis" menjadi "Mr Vortis". Jangan menyisakan `nggak` di kalimat Inggris, dan jangan menulis "I not".
- Julukan ("Tuan Analis" dan sejenisnya) dirender konsisten di seluruh edisi. Kalau padanannya belum diputuskan penulis, tanyakan; jangan mengarang nama baru diam-diam.
- Laporan adversarial, log versi, dan catatan tic untuk edisi Inggris ditulis dalam bahasa Inggris.

## 9. Larangan

- Menulis satu cerita, bab, atau naskah penuh dalam satu prompt atau satu jalan.
- Mengarang dialog krusial, klimaks, atau kalimat pembuka/penutup dari nol, padahal penulis belum memberi draf kasar.
- Menimpa naskah sumber, atau menerapkan potongan hanya di berkas asli tanpa versi paralel.
- Memakai daftar kata terlarang bahasa Inggris sebagai alasan menghapus prosa Indonesia.
- Mengarang prosa Inggris lalu menyebutnya anchor atau tulisan asli penulis.
- Memakai kerangka Save the Cat, Story Circle, atau jumlah bab default sebagai syarat, kecuali penulis meminta kerangka itu.
- Menyeragamkan selera lintas genre dengan satu ambang "kepadatan logika".
- Mengisi yang tidak diketahui. Menulis "pasti" untuk hal yang masih meragukan.
- Menyensor adegan 18+ yang memang diminta penulis.

---

# Lampiran: Anchor Gaya

# Anchor gaya: zeya-fiction-voice

Lima blok Indonesia ini adalah acuan suara penulis. Pakai sebagai cara melihat, mendengar, dan meraba ruang. Jangan meniru plot, urutan adegan, atau frasa khasnya secara membeo ke cerita baru. Untuk kelanjutan naskah yang sama, ikuti metodenya, bukan menyalin kalimatnya.

Ciri yang ditiru dari kelimanya:

- Indra masuk bertahap, bukan sekaligus dalam satu daftar tiga (dengar dulu, baru lihat, baru suhu; atau bau dulu, baru wujud).
- Ruang bisa dipetakan: mana dalam, mana luar, berapa langkah, benda punya tempat tetap.
- Lokasi hidup lewat mata tokoh (yang dihitung, yang ditolak dilihat, yang ditahan di tubuh), bukan lewat paragraf wisata.
- Waktu konkret (jam, lantai, arah angin, siaran di televisi, lampu menara), bukan "entah berapa lama".
- Satu detail yang "salah" atau tidak berguna secara plot sering justru yang menanamkan tempat (klakson yang menjawab karena prinsip, rubah kutub di siaran bisu, tiket yang diperiksa dua kali, bunyi perut setelah ranjang).

Perbedaan gaya antarbab, termasuk Bab 3, adalah variasi versi penulis sendiri (seperti Versi A, B, C), bukan editan orang lain.

## Anchor 1: balkon malam, kota masuk ke unit

Sumber: Bab 1, baris 84-91, `bab1.md`.

> Vortis mengambil rokoknya dari meja dapur dan menggeser pintu balkon, dan kota itu masuk.
> Suaranya dulu yang datang. Dua belas lantai di bawah, jalan raya masih hidup (memang selalu masih hidup), arus merah lampu rem mengalir pelan ke selatan menuju simpang susun, dan bunyinya naik ke atas, lembut dan tak putus, sebuah dengung yang sumbernya tak bisa kamu tunjuk, bunyi yang dibuat sebuah kota ketika ia hanya berpura-pura tidur. Di suatu tempat di utara, sirene menyalak, berlari tiga empat blok, lalu melipat dirinya kembali ke dalam dengung itu. Sebuah klakson berbunyi. Klakson lain menjawabnya dari jauh sekali, sepertinya murni karena prinsip. Di ujung jalan, lubang ventilasi memuntahkan uap putih ke bawah lampu jalan, dan angin mencabik-cabiknya bahkan sebelum uap itu melewati lantai dua.
> Baru setelah itu, pemandangannya. Menara-menara berdiri dalam jumlah ribuan dengan jendela-jendela menyala secara acak (kamar-kamar kecil keemasan yang menggantung di kegelapan, tempat orang-orang lain ternyata juga sedang tidak tidur). Kabut naik dari sungai sekitar jam sebelas dan tidak pernah pergi; ia mengendap rendah di sela-sela gedung, menangkap seluruh cahaya sodium dan neon lalu menahannya, sehingga langit kota itu tampak seperti kaca yang baru diembusi napas. Berkabut. Kuning-amber di bagian bawah, menghitam di sekitar lantai empat puluh. Gedung perkantoran di seberang membiarkan satu lantainya tetap menyala, sebuah persegi biru yang mengambang tanpa apa pun di bawah dan di atasnya, dan di dalam sana kemungkinan besar ada seseorang yang sedang melakukan persis apa yang Vortis lakukan sebelas menit lalu.
> Dingin ikut masuk bersama semuanya.
> Vortis melangkah keluar dan membiarkan pintunya terbuka. Menaruh kedua siku di railing. Mengeluarkan sebatang rokok dan memegangnya tanpa menyalakan, karena angin sedang bermain-main rumit di antara menara-menara itu, dan karena ia (sejujurnya) sudah tidak buru-buru lagi.
> Di dalam, ketel bersiul sebentar, lalu kompor berbunyi klik. Keramik diletakkan di meja, dua kali. Lalu keluhan kecil papan lantai dekat lorong yang sudah sangat ia kenal.
> "Geser," kata Sandrea, mendorong pintu terbuka sepenuhnya dengan bahu, satu cangkir di tiap tangan. "Dingin banget di luar dan kamu ngambil seluruh railing."
> Apa pun yang tadi ia ambil dari kamarnya, itu jelas bukan sweter. Kausnya masih kaus yang sama, masih satu-satunya yang ia pakai, kakinya masih telanjang di atas lantai balkon yang dingin (ia berjengit, dan tetap tidak kembali untuk mengambil sandal), dan ketika angin berbalik arah, aroma jeruk-dan-vanila itu datang lebih pekat daripada sepuluh menit lalu.

Yang membuatnya imersif: urutan indra (suara jalan, baru pemandangan, baru dingin), ruang terpetakan (dua belas lantai, dalam-luar, ketel dan papan lantai di belakang punggung), dan tubuh di tempat itu (siku di railing, kaki telanjang yang berjengit di lantai balkon, aroma yang makin pekat ketika angin berbalik).

## Anchor 2: sofa ruang tengah, jam tiga sampai subuh

Sumber: Bab 2, baris 51-63, `bab2.txt`.

> Sekitar jam tiga pagi, di tengah siaran ulang acara dokumenter alam yang suaranya dimatikan (seekor rubah kutub sedang berjalan melintasi hamparan salju yang terlalu putih di layar), pertahanan fisik Sandrea runtuh.
> Tidak sekaligus. Bertahap.
> Kedipannya melambat lebih dulu. Lalu jemarinya yang memegang sisa pretzel melemas di atas pangkuan.
> Kepala perempuan itu perlahan miring. Rambut auburn-nya bergeser menuruni sandaran sofa dengan bunyi gesekan halus di atas kain pelapis, dan kepalanya jatuh bertumpu (dengan pasrah dan berat) tepat di bahu Vortis.
> Satu tarikan napas. Dua.
> Napasnya teratur. Ia tertidur.
> Vortis membeku.
> Seluruh otot di tubuhnya mengunci seketika. Tangannya yang semula hendak meraih kotak susu stroberi di meja berhenti di udara selama tiga detik penuh, sebelum ia menurunkannya kembali ke atas paha dengan gerakan superlambat.
> Ia tidak bergeser satu milimeter pun.
> Ia bahkan mencoba untuk tidak bernapas terlalu dalam, takut naik-turun dadanya akan membangunkan perempuan itu. Ia membiarkan bahu kirinya menahan beban kepala Sandrea, merasakan hangat napas perempuan itu menembus kain jaketnya secara ritmis (hangat, jeda, hangat, jeda), disertai aroma jeruk dan vanila yang samar.
> Lengan kirinya mulai kesemutan pada pukul empat lewat sepuluh.
> Ia mengabaikannya.
> Vortis duduk dalam posisi yang menyiksa itu, punggungnya kaku seperti papan penyangga, matanya menatap lurus ke layar televisi yang berkedip-kedip dalam diam, menolak untuk bergerak hingga cahaya abu-abu subuh mulai merayap masuk dari celah tirai balkon.

Yang membuatnya imersif: cahaya dan suara yang bisa diukur (dokumenter bisu, salju terlalu putih, kesemutan pukul empat lewat sepuluh, abu-abu subuh di celah tirai), plus raba dan suhu (gesekan rambut di kain sofa, napas hangat menembus jaket: hangat, jeda, hangat, jeda) tanpa merangkum emosi malam itu.

## Anchor 3: stasiun pusat, Peron Tiga, pagi buta

Sumber: Bab 3, baris 5-7 dan 25, `bab3.txt`.

> Stasiun pusat pada pukul enam lewat sepuluh pagi memiliki jenis kebisingan yang menggerus kewarasan.
>
> Suara pengumuman jadwal dari pelantang bergema berulang-ulang, bertabrakan dengan derit roda koper di atas lantai granit dan dengung mesin dari lokomotif yang terparkir. Ribuan orang berlalu-lalang, bergerak cepat dengan napas yang mengepul di udara pagi yang dingin.
>
> Ia memasukkan kembali tiket itu ke saku jaketnya. Sepuluh detik berlalu. Angin berembus membawa bau besi dan pelumas rel. Vortis menarik napas panjang, lalu tangannya kembali masuk ke saku. Ia mengeluarkan tiket itu lagi, membuka lipatannya, dan meneliti nomor kursi serta gerbongnya, seolah deretan angka itu bisa berubah jika tidak diawasi. Gerbong 4, Kursi 12A.

Yang membuatnya imersif: kebisingan punya tekstur dan arah (pelantang, derit roda koper di granit, dengung lokomotif, napas yang mengepul di udara pagi), lalu menyempit ke satu tubuh di peron: sepuluh detik, angin, bau besi dan pelumas rel, tiket yang dikeluarkan lagi seolah angkanya bisa berubah. Ini satu-satunya anchor di luar unit 12C.

## Anchor 4: lorong dan ambang pintu, setelah gerimis

Sumber: Bab 5, baris 23-27 dan 37-39, `bab5.txt` (draf awal bab).

> Aromanya datang lebih dulu, seperti biasa. Selalu bertahap. Jeruk di atas lapisan vanila.
>
> Lalu sisanya.
>
> Sandrea berdiri di lorong. Mantel krem yang belum pernah Vortis lihat. Rambut auburn terurai, ujung-ujungnya basah oleh gerimis yang tidak sempat ia hindari. Satu tas jinjing di bahu. Pipinya merah oleh dingin, atau oleh hal lain; Vortis tidak bisa membedakannya, karena otaknya sedang tidak bisa membedakan apa pun.
>
> Tangannya bergerak lebih dulu. Menemukan pergelangan Sandrea. Menarik. Sandrea terhuyung melewati ambang pintu, tasnya jatuh ke lantai dengan bunyi yang tak seorang pun pedulikan, dan pintu tertutup di belakangnya karena Vortis yang menutupnya (dengan punggung Sandrea).
>
> Kayu itu dingin. Sandrea hangat.

Yang membuatnya imersif: tokoh mengenali orang itu dari bau sebelum dari wujud; lorong terisi data jasmani (mantel yang belum pernah terlihat, ujung rambut basah, pipi merah yang sebabnya tidak bisa dipastikan); lalu ruang mengecil ke satu titik: tas jatuh, pintu tertutup oleh punggung, kayu dingin, tubuh hangat.

## Anchor 5: ranjang kamar utama, cahaya amber

Sumber: Bab 5 edisi ekspansi, baris 224-225, `ekspansi_24nov/bab5.txt` (draf penulis, sebelum revisi bertanda tebal).

>  224| “Dua bulan...” bisik Vortis, tangannya naik menyusuri sisi rusuk Sandrea di bawah kain kaus, ibu jarinya mengusap garis pinggangnya dengan tekanan yang pelan tapi menuntut. “...tiap malam aku lihat kaus ini di sandaran kursi... dan aku nggak bisa nyentuh apa-apa.”
>  225| Ia menunduk. Bibirnya menyentuh kulit di bahu Sandrea yang terbuka, tepat di titik yang pada malam bulan Juni ia paksa dirinya sendiri untuk tidak menatapnya di pantulan kaca. Kali ini ia tidak berhenti. Bibirnya bergerak lambat menyusuri tulang selangka, naik ke lekuk leher tempat aroma jeruk dan vanila berdenyut hangat bersama nadinya, lalu menggigit tipis kulit di bawah daun telinga Sandrea sampai bahu perempuan itu melengkung dan jarinya mencengkeram kerah kemeja Vortis.

Yang membuatnya imersif: tubuh dipetakan seperti ruang (rusuk di bawah kaus, garis pinggang, bahu yang dulu hanya berani dilihat di pantulan kaca bulan Juni, tulang selangka, lekuk leher, kulit di bawah daun telinga), dengan motif yang sudah ditanam (kaus di sandaran kursi, jeruk dan vanila, kaca balkon) dan reaksi yang kelihatan (bahu melengkung, jari pada kerah kemeja). Dua paragraf berurutan ini dipilih karena menempatkan pembaca di ranjang lewat mata Vortis, tanpa frasa stok yang menumpuk di bagian lain adegan yang sama.

## EN anchor (diisi dari tulisan Inggris penulis)

Belum ada prosa Inggris asli penulis di sumber yang dipakai skill ini. Sampai slot ini diisi, kelima anchor Indonesia dipakai sebagai acuan metode (urutan indra, peta ruang, mata tokoh), bukan sebagai teks yang diterjemahkan lalu diperlakukan seolah tulisan penulis.

Tempatkan di sini 2-3 paragraf Inggris pilihan penulis, begitu ada. Jangan mengisi slot ini dengan terjemahan, hasil model, atau parafrasa.

### Contoh alih register (bukan anchor, bukan tulisan penulis)

Hanya ilustrasi cara memindahkan sapaan dan slang, supaya asisten tidak menerjemahkan harfiah.

- "Bapak Vortis" → "Mr Vortis"
- "Dingin banget di luar dan kamu ngambil seluruh railing." → "It's freezing out here, and you're taking up the whole railing."

Label: terjemahan rujukan. Jangan disimpan, dikutip, atau diajarkan sebagai suara Inggris penulis.

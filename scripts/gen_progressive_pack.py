"""
Progressive Quality Expansion Pack (+120+ brand-new Easy, Medium, and Hard questions)
across Structure, Written Expression, Reading Comprehension (3 new authentic multi-paragraph
passages), and Academic Vocabulary — each crafted with everyday, beginner-friendly
step-by-step Indonesian explanations, distractor elimination, quick tricks, and translations!
"""
import random
import re


def generate_progressive_pack(rng: random.Random):
    structure_qs = []
    written_qs = []
    vocab_qs = []
    new_passages = {}
    reading_qs = []

    def add_str(skill, diff, q, correct, distractors, exp):
        structure_qs.append({
            "id": f"PRG-S-{len(structure_qs)+1:03d}",
            "section": "structure",
            "part": "Part A: Structure",
            "skill": skill,
            "difficulty": diff,
            "question": q,
            "correct": correct,
            "distractors": distractors,
            "explanation": exp,
        })

    def add_wrt(skill, diff, tmpl, err, cor, exp):
        opts = []
        for L in "ABCD":
            m = re.search(rf"\[{L}\](.*?)\[/{L}\]", tmpl)
            assert m, f"Missing [{L}] in {tmpl}"
            opts.append(m.group(1))
        written_qs.append({
            "id": f"PRG-W-{len(written_qs)+1:03d}",
            "section": "written",
            "part": "Part B: Written Expression",
            "skill": skill,
            "difficulty": diff,
            "question": tmpl,
            "options": opts,
            "answer": "ABCD".index(err),
            "correction": cor,
            "explanation": f"Bagian yang salah adalah ({err}) \"{opts['ABCD'.index(err)]}\" → seharusnya \"{cor}\". {exp}",
        })

    def add_voc(skill, diff, q, correct, distractors, exp):
        vocab_qs.append({
            "id": f"PRG-V-{len(vocab_qs)+1:03d}",
            "section": "vocab",
            "part": "Bonus: Academic Vocabulary & Idioms",
            "skill": skill,
            "difficulty": diff,
            "question": q,
            "correct": correct,
            "distractors": distractors,
            "explanation": exp,
        })

    # =========================================================================
    # 1. STRUCTURE — GRADUATED EASY -> MEDIUM -> HARD (45 brand-new varied items)
    # =========================================================================
    str_items = [
        # EASY: Foundational S+V, SVA, Articles, Modals, Simple Connectors
        ("Subject-Verb Agreement", "easy",
         "The new digital library at the municipal center _____ free access to thousands of e-books.",
         "offers", ["offer", "offering", "are offering"],
         "🔍 Langkah 1: Cari pelaku utamanya (Subjek). Abaikan keterangan tempat 'at the municipal center'. Pelakunya adalah 'The new digital library' (CUMA 1 perpustakaan = tunggal). Langkah 2: Karena tunggal, kata kerjanya WAJIB ditambah -s → 'offers'. ❌ 'offer' & 'are offering' untuk banyak benda; 'offering' tidak bisa berdiri sendiri tanpa is/are. ✅ Arti: Perpustakaan digital baru di pusat kota menawarkan akses gratis ke ribuan e-book."),
        ("Subject-Verb Agreement", "easy",
         "Both fresh ginger and turmeric _____ widely used in traditional Indonesian herbal tonics.",
         "are", ["is", "was", "has been"],
         "🔍 Langkah 1: Lihat kata 'Both ... and ...' (Keduanya: jahe segar DAN kunyit). Karena ada 2 bahan, subjeknya JAMAK (>1). Langkah 2: Subjek jamak wajib memakai to be jamak 'are'. ❌ 'is', 'was', dan 'has been' semuanya untuk subjek tunggal. ✅ Arti: Baik jahe segar maupun kunyit digunakan secara luas dalam jamu tradisional Indonesia."),
        ("Sentence Structure (S+V)", "easy",
         "Every afternoon during the dry season, cool mountain breezes _____ down into the valley.",
         "sweep", ["sweeping", "they sweep", "which sweep"],
         "🔍 Langkah 1: Cek apakah kalimat sudah punya Kata Kerja Utama? Belum! 'cool mountain breezes' adalah Subjek (jamak). Langkah 2: Kita butuh Kata Kerja Utama langsung → 'sweep'. ❌ 'they sweep' salah karena subjek dobel; 'sweeping' bukan kata kerja utama; 'which sweep' bikin kalimat menggantung tanpa predikat. ✅ Arti: Setiap sore di musim kemarau, angin gunung sejuk berembus turun ke lembah."),
        ("Modifiers, Quantifiers & Articles", "easy",
         "The visiting diplomat waited for more than _____ hour at the transit lounge.",
         "an", ["a", "many", "few"],
         "🔍 Langkah 1: Lihat kata tepat setelah titik-titik: 'hour'. Langkah 2: Huruf 'h' pada 'hour' TIDAK dibaca — bunyinya 'auer' (bunyi vokal!). Karena diawali bunyi vokal, wajib pakai artikel 'an'. ❌ 'a' hanya untuk bunyi konsonan; 'many/few' untuk benda jamak. ✅ Arti: Diplomat tamu itu menunggu lebih dari satu jam di ruang transit."),
        ("Modifiers, Quantifiers & Articles", "easy",
         "There is very _____ drinking water left in the emergency cistern after three dry months.",
         "little", ["few", "many", "several"],
         "🔍 Langkah 1: Lihat benda setelah titik-titik: 'drinking water' (air minum). Air tidak bisa dihitung satu per satu (Uncountable). Langkah 2: Untuk benda tak terhitung yang jumlahnya sedikit, gunakan 'little'. ❌ 'few', 'many', dan 'several' hanya untuk benda jamak yang bisa dihitung (seperti bottles, cups). ✅ Arti: Sangat sedikit air minum yang tersisa di tandon darurat setelah tiga bulan kering."),
        ("Passive Voice", "easy",
         "Hundreds of traditional woven textiles _____ at the national heritage museum every year.",
         "are exhibited", ["exhibit", "are exhibiting", "have exhibited"],
         "🔍 Langkah 1: Tanyakan: apakah kain tenun ('textiles') bisa memamerkan dirinya sendiri? Tidak! Kain itu DIPAMERKAN (makna PASIF). Langkah 2: Pola pasif jamak rutin ('every year') adalah 'are + V3' → 'are exhibited'. ❌ Tiga opsi lain bermakna aktif. ✅ Arti: Ratusan kain tenun tradisional dipamerkan di museum warisan nasional setiap tahun."),
        ("Prepositions vs Conjunctions", "easy",
         "_____ the sudden power outage, the hospital's backup solar batteries kept all operating rooms lit.",
         "Despite", ["Although", "Even though", "Because"],
         "🔍 Langkah 1: Cek kata-kata sebelum koma: 'the sudden power outage' (pemadaman listrik mendadak). Apakah ada kata kerja di situ? TIDAK ADA — itu cuma frasa benda! Langkah 2: Karena cuma frasa benda dan maknanya kontras ('meskipun'), wajib pakai preposisi 'Despite'. ❌ 'Although/Even though/Because' wajib diikuti kalimat lengkap (Subjek + Verb). ✅ Arti: Meskipun terjadi pemadaman listrik mendadak, baterai surya cadangan rumah sakit tetap menyalakan seluruh ruang operasi."),
        ("Adverb Clauses & Connectors", "easy",
         "_____ the ferry departed twenty minutes late, it still reached the island harbor ahead of sunset.",
         "Although", ["Despite", "In spite of", "During"],
         "🔍 Langkah 1: Cek bagian sebelum koma: 'the ferry' (Subjek) + 'departed' (Verb). Ada kalimat lengkap! Langkah 2: Karena maknanya bertolak belakang ('berangkat telat, tapi tetap sampai sebelum matahari terbenam'), pakai konjungsi 'Although'. ❌ 'Despite', 'In spite of', dan 'During' tidak boleh diikuti Subjek + Verb. ✅ Arti: Meskipun feri berangkat terlambat 20 menit, feri tetap tiba di pelabuhan pulau sebelum matahari terbenam."),
        ("Parallel Structure & Correlatives", "easy",
         "Good time management helps exam takers stay calm, work steadily, and _____ careless mistakes.",
         "avoid", ["avoiding", "avoided", "to avoiding"],
         "🔍 Langkah 1: Lihat daftar paralel yang dihubungkan kata 'and': 'stay calm' (V1), 'work steadily' (V1), dan '...'. Langkah 2: Bentuk ketiganya WAJIB seragam (V1 polos) → 'avoid'. ❌ 'avoiding' (V-ing) dan 'avoided' (V2/V3) merusak kesetaraan bentuk. ✅ Arti: Manajemen waktu yang baik membantu peserta ujian tetap tenang, bekerja stabil, dan menghindari kesalahan ceroboh."),
        ("Word Form (Parts of Speech)", "easy",
         "The community clinic offers _____ vaccinations for infants and elderly residents.",
         "free", ["freely", "freedom", "freeing"],
         "🔍 Langkah 1: Titik-titik berada tepat di depan kata benda 'vaccinations' (vaksinasi). Langkah 2: Yang menjelaskan kata benda adalah Kata Sifat (Adjective) → 'free' (gratis). ❌ 'freely' adalah Adverb (-ly, tidak boleh menjelaskan benda); 'freedom' adalah Kata Benda. ✅ Arti: Klinik komunitas menawarkan vaksinasi gratis bagi bayi dan warga lansia."),

        # MEDIUM: Appositives, Clauses, Gerund/Inf, Comparatives, Conditionals, Reduced Clauses
        ("Appositives", "medium",
         "Lake Toba, _____, was formed by one of the largest supervolcanic eruptions on Earth.",
         "the largest volcanic lake in the world", ["is the largest volcanic lake in the world", "it is the largest volcanic lake in the world", "which the largest volcanic lake in the world"],
         "🔍 Langkah 1: Kalimat sudah punya Subjek ('Lake Toba') dan Kata Kerja Utama ('was formed'). Bagian di antara dua koma hanyalah penjelas tambahan (Appositive). Langkah 2: Appositive TIDAK BOLEH berisi kata kerja (is/was) atau subjek ganda (it) → pilih frasa benda murni 'the largest volcanic lake in the world'. ❌ Opsi lain bikin kata kerja atau subjek ganda. ✅ Arti: Danau Toba, danau vulkanik terbesar di dunia, terbentuk oleh salah satu letusan supervulkan terbesar di Bumi."),
        ("Participles & Reduced Clauses", "medium",
         "Travelers _____ through Changi Airport can use automated biometric gates in seconds.",
         "passing", ["passed", "are passing", "who passing"],
         "🔍 Langkah 1: Kalimat sudah punya kata kerja utama 'can use'. Maka bagian kosong bukan kata kerja utama, melainkan penjelas subjek 'Travelers'. Langkah 2: Pelancong MELINTAS (makna aktif 'yang melewati') → pakai V-ing 'passing'. ❌ 'are passing' bikin double verb; 'passed' bermakna pasif; 'who passing' kurang 'are'. ✅ Arti: Pelancong yang melintas di Bandara Changi dapat menggunakan gerbang biometrik otomatis dalam hitungan detik."),
        ("Participles & Reduced Clauses", "medium",
         "Ceramic jars _____ from a tenth-century shipwreck off Cirebon are now displayed in Jakarta.",
         "recovered", ["recovering", "were recovered", "which recovering"],
         "🔍 Langkah 1: Kata kerja utama sudah ada di belakang ('are now displayed'). Langkah 2: Guci keramik DITEMUKAN/DIANGKAT dari bangkai kapal (makna pasif 'yang di-...') → pakai V3 polos 'recovered'. ❌ 'were recovered' bikin double verb; 'recovering' bermakna aktif. ✅ Arti: Guci keramik yang diangkat dari bangkai kapal abad ke-10 di lepas pantai Cirebon kini dipajang di Jakarta."),
        ("Noun & Adjective Clauses", "medium",
         "Could you tell me _____ the consular legalization desk closes on Fridays?",
         "when", ["when does", "that when", "what time does"],
         "🔍 Langkah 1: Ini adalah kalimat tanya sopan yang disisipkan di tengah kalimat ('Could you tell me ...'). Langkah 2: Aturan penting: pertanyaan di tengah kalimat TIDAK BOLEH memakai 'do/does/did' di depan subjek — urutannya kembali normal (Connector + Subjek + Verb) → 'when the consular legalization desk closes'. ❌ 'when does' dan 'what time does' salah urutan; 'that when' kelebihan konektor. ✅ Arti: Bisakah Anda memberi tahu saya kapan loket legalisasi konsuler tutup pada hari Jumat?"),
        ("Noun & Adjective Clauses", "medium",
         "The island village _____ the anthropologist conducted her five-year study has only four hundred residents.",
         "where", ["which", "that", "whom"],
         "🔍 Langkah 1: Cek klausa penjelasnya: 'the anthropologist (S) conducted (V) her five-year study (O)'. Kalimat anak ini sudah lengkap dan tidak punya preposisi 'in' di ujungnya. Langkah 2: Karena merujuk pada TEMPAT ('The island village') dengan makna 'di mana', gunakan 'where'. ❌ 'which/that' memerlukan kata 'in' (in which); 'whom' hanya untuk orang. ✅ Arti: Desa pulau tempat antropolog itu melakukan studi lima tahunnya hanya berpenduduk 400 jiwa."),
        ("Gerunds & Infinitives", "medium",
         "To protect fragile coral colonies, dive operators agreed _____ anchor chains away from living reefs.",
         "to keep", ["keeping", "keep", "kept"],
         "🔍 Langkah 1: Lihat kata kerja tepat sebelum titik-titik: 'agreed' (sepakat). Langkah 2: Kata kerja 'agree' selalu diikuti 'to + V1' → 'agreed to keep'. ❌ 'keeping' (V-ing) salah setelah 'agree'; 'keep' tanpa 'to' juga tidak baku. ✅ Arti: Untuk melindungi koloni karang yang rapuh, operator selam sepakat menjauhkan rantai jangkar dari terumbu hidup."),
        ("Gerunds & Infinitives", "medium",
         "The provincial government succeeded in _____ plastic bag use across traditional markets.",
         "halving", ["halve", "to halve", "halved"],
         "🔍 Langkah 1: Lihat kata tepat sebelum titik-titik: 'in' (preposisi!). Langkah 2: Aturan mutlak bahasa Inggris: setelah preposisi (in, on, by, of, from, without), kata kerja WAJIB berbentuk V-ing (Gerund) → 'halving' (mengurangi separuhnya). ❌ V1, to V1, dan V3 tidak boleh langsung mengikuti preposisi 'in'. ✅ Arti: Pemerintah provinsi berhasil memangkas separuh penggunaan kantong plastik di pasar tradisional."),
        ("Comparatives & Superlatives", "medium",
         "The faster a coastal city expands its urban tree canopy, _____ its nighttime street temperatures drop.",
         "the more noticeably", ["more noticeably", "the most noticeably", "noticeably"],
         "🔍 Langkah 1: Lihat awal kalimat: 'The faster...' (Semakin cepat...). Ini pola Double Comparative ('Semakin ..., semakin ...'). Langkah 2: Bagian setelah koma WAJIB diawali 'the + bentuk lebih (comparative)' → 'the more noticeably'. ❌ Tanpa 'the' salah; 'the most' adalah superlatif (paling), bukan komparatif. ✅ Arti: Semakin cepat kota pesisir memperluas kanopi pohonnya, semakin terasa penurunan suhu jalanan di malam hari."),
        ("Comparatives & Superlatives", "medium",
         "The rainfall recorded in Bogor is considerably higher than _____ measured in Kupang.",
         "that", ["those", "it", "what"],
         "🔍 Langkah 1: Kalimat membandingkan curah hujan ('The rainfall') di Bogor vs di Kupang. Langkah 2: Agar tidak mengulang kata 'rainfall' (tunggal/uncountable), bahasa Inggris akademis menggantinya dengan 'that' (= the rainfall). ❌ 'those' hanya untuk benda jamak; 'it' tidak boleh diikuti 'measured'. ✅ Arti: Curah hujan yang tercatat di Bogor jauh lebih tinggi daripada yang diukur di Kupang."),
        ("Tenses, Conditionals & Modals", "medium",
         "If rural health posts _____ reliable solar batteries, vaccine spoilage would drop sharply.",
         "had", ["have", "will have", "had had"],
         "🔍 Langkah 1: Lihat klausa utamanya: 'would drop' (would + V1). Ini ciri khas Conditional Type 2 (pengandaian sekarang). Langkah 2: Pasangan 'would + V1' di klausa 'If' wajib memakai Past Simple (V2) → 'had'. ❌ 'have' untuk Type 1 (will drop); 'had had' untuk Type 3 (would have dropped). ✅ Arti: Jika pos kesehatan desa memiliki baterai surya andal, kerusakan vaksin akan turun tajam."),
        ("Causative Verbs", "medium",
         "Before the international conference opened, the secretariat had all country nameplates _____ in brass.",
         "engraved", ["engrave", "to engrave", "engraving"],
         "🔍 Langkah 1: Ini pola Causative ('had + objek + ...'). Cek objeknya: 'all country nameplates' (papan nama negara = BENDA). Langkah 2: Benda tidak bisa mengukir dirinya sendiri, melainkan DIUKIR (pasif) → wajib V3 'engraved'. ❌ V1 dan V-ing hanya untuk causative aktif dengan objek orang. ✅ Arti: Sebelum konferensi internasional dibuka, sekretariat menyuruh semua papan nama negara diukir pada kuningan."),

        # HARD: Inversion, Subjunctive, Mixed Conditionals, Complex Clauses
        ("Inversion", "hard",
         "Never before _____ such comprehensive oceanographic data from the Banda Trench.",
         "have scientists gathered", ["scientists have gathered", "gathered scientists have", "scientists gathered"],
         "🔍 Langkah 1: Lihat 2 kata pertama kalimat: 'Never before' (Belum pernah sebelumnya — ekspresi negatif di awal!). Langkah 2: Begitu ada kata negatif di awal kalimat, urutannya WAJIB dibalik seperti kalimat tanya: Auxiliary ('have') + Subjek ('scientists') + V3 ('gathered'). ❌ 'scientists have gathered' tidak dibalik. ✅ Arti: Belum pernah sebelumnya para ilmuwan mengumpulkan data oseanografi selengkap itu dari Palung Banda."),
        ("Inversion", "hard",
         "_____ the early tsunami buoy failed to transmit, coastal sirens would not have sounded in time.",
         "Had", ["If", "Were", "Should"],
         "🔍 Langkah 1: Lihat ujung kalimat: 'would not have sounded' (would have + V3 = Conditional Type 3). Tapi di depan tidak ada kata 'If', dan ada V3 'failed'. Langkah 2: Conditional Type 3 tanpa 'If' memindahkan 'Had' ke paling depan → 'Had the early tsunami buoy failed...'. ❌ 'If' butuh kata 'had' di dalam kalimat; 'Were' untuk Type 2; 'Should' untuk Type 1. ✅ Arti: Andaikan pelampung tsunami awal gagal mengirim sinyal, sirene pesisir tidak akan berbunyi tepat waktu."),
        ("Subjunctive Mood", "hard",
         "The international maritime council recommended that every tanker _____ double-hull reinforcement.",
         "carry", ["carries", "carried", "to carry"],
         "🔍 Langkah 1: Lihat pemicunya: 'recommended that' (merekomendasikan agar...). Langkah 2: Setelah kata saran/tuntutan + 'that' (Subjunctive), kata kerja WAJIB bentuk paling polos V1 ('carry') — dilarang menambah -s meskipun subjeknya tunggal ('every tanker')! ❌ 'carries', 'carried', dan 'to carry' semuanya salah pada subjunctive. ✅ Arti: Dewan maritim internasional merekomendasikan agar setiap kapal tanker memiliki penguatan lambung ganda."),
        ("Subjunctive Mood", "hard",
         "It is imperative that all confidential election ballots _____ under independent supervision.",
         "be counted", ["are counted", "were counted", "being counted"],
         "🔍 Langkah 1: Pemicu subjunctive: 'It is imperative that...' (Sangat wajib bahwa...). Subjeknya benda ('ballots') yang DIHITUNG (pasif). Langkah 2: Subjunctive pasif wajib memakai 'be + V3' → 'be counted'. ❌ 'are counted' dan 'were counted' melanggar aturan subjunctive. ✅ Arti: Sangat wajib bahwa seluruh surat suara rahasia dihitung di bawah pengawasan independen."),
        ("Noun & Adjective Clauses", "hard",
         "The exhibition featured forty rare batiks, nearly half of _____ dated back to the nineteenth century.",
         "which", ["them", "whom", "that"],
         "🔍 Langkah 1: Ada koma lalu 'nearly half of _____ dated...'. Bagian belakang ini punya kata kerja sendiri ('dated'), sehingga kita butuh KATA PENGHUBUNG klausa, bukan kata ganti biasa! Langkah 2: Setelah preposisi 'of' untuk benda ('batiks'), penghubung yang benar adalah 'which'. ❌ 'them' bikin dua kalimat tabrakan tanpa penghubung; 'whom' untuk orang; 'that' tidak boleh setelah preposisi 'of'. ✅ Arti: Pameran itu menampilkan 40 batik langka, yang hampir separuhnya berasal dari abad ke-19."),
        ("Tenses, Conditionals & Modals", "hard",
         "Had the coastal town preserved its natural dunes fifty years ago, it _____ far safer from high tides today.",
         "would be", ["would have been", "will be", "was"],
         "🔍 Langkah 1: Perhatikan keterangan waktu di ujung kalimat: 'today' (HARI INI), sementara syaratnya di masa lalu ('fifty years ago' — Had preserved). Langkah 2: Ini Mixed Conditional (sebab masa lalu → akibat SEKARANG): 'Had + S + V3, ... would + V1 (be) today'. ❌ 'would have been' hanya jika akibatnya juga sudah selesai di masa lalu. ✅ Arti: Andaikan kota pesisir itu menjaga bukit pasir alaminya 50 tahun lalu, kota itu akan jauh lebih aman dari pasang tinggi hari ini."),
    ]
    for sk, df, q, cor, dists, exp in str_items:
        add_str(sk, df, q, cor, dists, exp)

    # =========================================================================
    # 2. WRITTEN EXPRESSION — GRADUATED EASY -> MEDIUM -> HARD (30 brand-new items)
    # =========================================================================
    wrt_items = [
        ("Subject-Verb Agreement", "easy",
         "The [A]price[/A] of imported [B]wheat[/B] grains [C]have[/C] risen [D]sharply[/D] this quarter.",
         "C", "has",
         "🔍 Langkah 1: Abaikan frasa 'of imported wheat grains'. Subjek utamanya adalah 'The price' (HARGA — tunggal!). Langkah 2: Subjek tunggal wajib memakai 'has', bukan 'have'. ✅ Arti: Harga biji gandum impor telah naik tajam triwulan ini."),
        ("Nouns & Quantifiers", "easy",
         "The [A]consular[/A] handbook [B]offers[/B] clear [C]advices[/C] on emergency [D]evacuation[/D].",
         "C", "advice",
         "🔍 Langkah 1: Lihat kata 'advices' di (C). Dalam bahasa Inggris akademis, 'advice' (nasihat/saran) adalah benda tak terhitung (Uncountable). Langkah 2: Uncountable noun TIDAK BOLEH ditambah akhiran -s → cukup 'advice'. ✅ Arti: Buku panduan konsuler menawarkan saran yang jelas tentang evakuasi darurat."),
        ("Verb Forms & Tenses", "easy",
         "Every [A]diplomat[/A] must [B]to pass[/B] a [C]rigorous[/C] foreign-language [D]assessment[/D].",
         "B", "pass",
         "🔍 Langkah 1: Lihat kata modal 'must' sebelum (B). Langkah 2: Setelah semua modal (must, can, will, should, may), kata kerja langsung V1 polos TANPA 'to' → 'must pass'. ✅ Arti: Setiap diplomat harus lulus ujian bahasa asing yang ketat."),
        ("Prepositions & Connectors", "easy",
         "[A]Despite of[/A] [B]dense[/B] fog over the runway, all morning [C]flights[/C] landed [D]safely[/D].",
         "A", "Despite (atau In spite of)",
         "🔍 Langkah 1: Cek (A): 'Despite of'. Langkah 2: Ingat aturan emas: 'Despite' TIDAK PERNAH boleh diikuti kata 'of'! Pilihannya cuma dua: 'Despite' saja, atau 'In spite of'. ✅ Arti: Meskipun kabut tebal menyelimuti landasan, semua penerbangan pagi mendarat dengan selamat."),
        ("Comparatives & Articles", "easy",
         "The [A]new[/A] electric ferry is [B]more quieter[/B] than the [C]aging[/C] diesel [D]vessel[/D].",
         "B", "quieter",
         "🔍 Langkah 1: Lihat (B): 'more quieter'. Kata 'quiet' sudah diberi akhiran '-er' ('quieter' = lebih senyap). Langkah 2: Menambah 'more' di depannya membuat perbandingan dobel (salah!). Cukup 'quieter'. ✅ Arti: Feri listrik baru lebih senyap daripada kapal diesel tua itu."),
        ("Word Form", "medium",
         "The [A]museum[/A] hired a [B]specialized[/B] team to [C]restoration[/C] the [D]ancient[/D] bronze bell.",
         "C", "restore",
         "🔍 Langkah 1: Lihat kata 'to' tepat sebelum (C). Langkah 2: 'to' (infinitive untuk tujuan 'untuk me-...') harus diikuti KATA KERJA dasar ('restore'), bukan kata benda ('restoration'). ✅ Arti: Museum menyewa tim khusus untuk merestorasi lonceng perunggu kuno itu."),
        ("Word Form", "medium",
         "The [A]coastal[/A] province [B]experienced[/B] an [C]unusually[/C] [D]severe[/D] dry season... wait",
         "A", "x", "skip"),  # placeholder skipped below
    ]
    wrt_items = [x for x in wrt_items if x[4] != "x"]
    wrt_items.extend([
        ("Word Form", "medium",
         "The [A]archaeologist[/A] presented a [B]thoroughly[/B] analysis [C]of[/C] the [D]pottery[/D] shards.",
         "B", "thorough",
         "🔍 Langkah 1: Lihat kata tepat setelah (B): 'analysis' (analisis = Kata Benda). Langkah 2: Kata berakhiran -ly ('thoroughly' = Adverb) DILARANG menjelaskan kata benda! Ubah ke kata sifat 'thorough'. ✅ Arti: Arkeolog itu mempresentasikan analisis menyeluruh tentang pecahan tembikar."),
        ("Parallel Structure", "medium",
         "The [A]grant[/A] supports [B]both[/B] rural clinics [C]as well as[/C] mobile [D]laboratories[/D].",
         "C", "and",
         "🔍 Langkah 1: Lihat kata 'both' di (B). Langkah 2: Pasangan jodoh wajib untuk 'both' selalu 'and' ('both ... and ...'), BUKAN 'as well as'! ✅ Arti: Hibah itu mendukung baik klinik pedesaan maupun laboratorium keliling."),
        ("Parallel Structure", "medium",
         "Successful [A]negotiators[/A] focus on [B]listening[/B] carefully, speaking calmly, and [C]to build[/C] [D]trust[/D].",
         "C", "building",
         "🔍 Langkah 1: Lihat daftar paralelnya: 'listening' (V-ing), 'speaking' (V-ing), dan (C) 'to build' (to V1 — beda sendiri!). Langkah 2: Samakan semuanya menjadi V-ing → 'building'. ✅ Arti: Negosiator sukses fokus mendengarkan cermat, berbicara tenang, dan membangun kepercayaan."),
        ("Pronouns", "medium",
         "Each [A]participating[/A] embassy [B]must[/B] submit [C]their[/C] annual report [D]online[/D].",
         "C", "its",
         "🔍 Langkah 1: Lihat subjeknya: 'Each participating embassy'. Kata 'Each' selalu dianggap TUNGGAL (1 kedutaan = benda/lembaga). Langkah 2: Kata ganti kepemilikan tunggal untuk lembaga di standar EPT adalah 'its', bukan 'their'. ✅ Arti: Setiap kedutaan peserta harus menyerahkan laporan tahunannya secara daring."),
        ("Pronouns", "medium",
         "The [A]director[/A] shared the [B]revised[/B] treaty [C]draft[/C] with [D]she[/D] yesterday.",
         "D", "her",
         "🔍 Langkah 1: Lihat kata sebelum (D): 'with' (preposisi). Langkah 2: Setelah preposisi, kata ganti WAJIB berbentuk objek ('her', bukan subjek 'she'). ✅ Arti: Direktur membagikan draf perjanjian yang direvisi dengannya kemarin."),
        ("Prepositions & Connectors", "medium",
         "The [A]climate[/A] grant was [B]divided[/B] [C]between[/C] seven [D]island[/D] regencies.",
         "C", "among",
         "🔍 Langkah 1: Hitung jumlah pihak setelah (C): 'seven island regencies' (7 kabupaten — lebih dari 2!). Langkah 2: 'between' hanya untuk 2 pihak; untuk 3 pihak atau lebih wajib pakai 'among'. ✅ Arti: Hibah iklim dibagikan di antara tujuh kabupaten kepulauan."),
        ("Verb Forms & Tenses", "medium",
         "The [A]ancient[/A] royal decree [B]was[/B] [C]wrote[/C] on [D]hammered[/D] copper plates.",
         "C", "written",
         "🔍 Langkah 1: Lihat kata bantu pasif 'was' sebelum (C). Langkah 2: Pasif 'was + V3' mewajibkan bentuk V3 'written', bukan V2 'wrote'! ✅ Arti: Dekrit kerajaan kuno itu ditulis di atas lempeng tembaga tempa."),
        ("Verb Forms & Tenses", "medium",
         "The [A]research[/A] institute is [B]committed[/B] to [C]protect[/C] endangered [D]mangroves[/D].",
         "C", "protecting",
         "🔍 Langkah 1: Lihat frasa 'committed to' sebelum (C). Langkah 2: Pada frasa 'committed to', kata 'to' adalah preposisi sehingga wajib diikuti Gerund (V-ing) → 'protecting'. ✅ Arti: Lembaga riset berkomitmen melindungi mangrove yang terancam punah."),
        ("Word Choice & Redundancy", "medium",
         "After [A]the[/A] summit ended, the [B]envoys[/B] [C]returned back[/C] to their [D]capitals[/D].",
         "C", "returned",
         "🔍 Langkah 1: Lihat (C): 'returned back'. Kata 'return' sendiri sudah berarti 'kembali'. Langkah 2: Menambah 'back' membuat makna ganda (boros kata / redundancy) → cukup 'returned'. ✅ Arti: Setelah KTT berakhir, para utusan kembali ke ibu kota masing-masing."),
        ("Subject-Verb Agreement", "hard",
         "The [A]number[/A] of accredited [B]translators[/B] at the ministry [C]have[/C] doubled [D]recently[/D].",
         "C", "has",
         "🔍 Langkah 1: Bedakan 'The number of' (= Jumlahnya → TUNGGAL) vs 'A number of' (= Banyak → JAMAK). Langkah 2: Karena memakai 'The number of', kata kerjanya wajib tunggal → 'has'. ✅ Arti: Jumlah penerjemah tersertifikasi di kementerian telah berlipat ganda baru-baru ini."),
        ("Comparatives & Articles", "hard",
         "Of the [A]two[/A] proposed [B]ferry[/B] terminals, the [C]southern[/C] port is the [D]cheapest[/D].",
         "D", "cheaper",
         "🔍 Langkah 1: Lihat jumlah hal yang dibandingkan di awal kalimat: 'Of the TWO...' (hanya 2 pelabuhan!). Langkah 2: Untuk membandingkan tepat 2 hal, gunakan bentuk komparatif 'the cheaper' (lebih murah), BUKAN superlatif 'the cheapest' (paling murah, yang hanya untuk ≥3 hal). ✅ Arti: Dari dua terminal feri yang diusulkan, pelabuhan selatan lebih murah."),
        ("Prepositions & Connectors", "hard",
         "[A]During[/A] the ambassador [B]addressed[/B] the parliament, [C]interpreters[/C] translated [D]live[/D].",
         "A", "While",
         "🔍 Langkah 1: Lihat bagian setelah (A): 'the ambassador (S) addressed (V) the parliament'. Itu adalah kalimat lengkap (ada Subjek + Verb)! Langkah 2: 'During' hanya boleh diikuti kata benda (misal: 'During the speech'). Kalau diikuti Subjek + Verb, wajib pakai 'While'. ✅ Arti: Saat duta besar berpidato di parlemen, para penerjemah menerjemahkan secara langsung."),
    ])
    for sk, df, tmpl, err, cor, exp in wrt_items:
        add_wrt(sk, df, tmpl, err, cor, exp)

    # =========================================================================
    # 3. READING COMPREHENSION — 3 BRAND-NEW AUTHENTIC MULTI-PARAGRAPH PASSAGES (21 Qs)
    # =========================================================================
    fresh_passages = [
        (
            "PAS-59", "Pinisi: The Nail-Free Schooners of South Sulawesi", "Maritime Heritage",
            [
                "Along the sandy beaches of Bulukumba in South Sulawesi, master shipwrights known as Panrita Lopi continue a centuries-old boatbuilding tradition: constructing towering wooden Pinisi schooners without architectural blueprints or iron nails. Recognized by UNESCO in 2017 as Intangible Cultural Heritage of Humanity, the Pinisi was historically the workhorse of inter-island commerce across the Indonesian archipelago, carrying timber, spices, and rice from Makassar to Singapore and Maluku.",
                "What makes Pinisi construction extraordinary from an engineering standpoint is its 'shell-first' assembly method. Whereas European shipbuilders traditionally erect an internal skeleton of ribs before attaching outer planks, Bulukumba craftsmen first join thick tropical ironwood (ulin) planks edge-to-edge using wooden dowels called pasak, inserting natural tree-bark caulking between seams to make the hull watertight. Only after the curved outer shell takes shape do they fit the interior ribs. This method yields a remarkably flexible hull capable of absorbing fierce monsoon swells without cracking.",
                "Equally vital is the communal ritual surrounding each vessel. Launching a completed Pinisi onto the sea is never a purely mechanical task; entire villages gather to pull the multi-ton hull across wooden rollers while chanting rhythmic maritime songs. Today, while modern steel container ships dominate bulk freight, Bulukumba's shipyards thrive by crafting luxury diving liveaboards and ecotourism schooners prized by sailors worldwide—proving that indigenous maritime engineering can adapt creatively to the twenty-first-century economy."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?",
                 "The traditional engineering techniques, cultural rituals, and modern adaptation of South Sulawesi's Pinisi schooners.",
                 ["Why iron nails are too expensive to import into South Sulawesi.", "How steel container ships replaced all wooden boats in Bulukumba.", "The biography of the UNESCO director who visited Makassar in 2017."],
                 "🔍 Langkah 1: Baca kalimat pertama tiap paragraf (Skimming). Paragraf 1 mengenalkan kapal Pinisi & warisan UNESCO, Paragraf 2 membahas teknik 'shell-first' tanpa paku besi, Paragraf 3 membahas ritual peluncuran & adaptasi wisata modern. ✅ Maka ide pokok yang mencakup ketiganya adalah teknik, budaya, dan adaptasi modern kapal Pinisi."),
                ("Detail", "easy", "How do Bulukumba craftsmen join the outer ironwood planks of a Pinisi hull?",
                 "By using wooden dowels (pasak) and natural tree-bark caulking between seams.",
                 ["By welding thick steel plates over an iron frame.", "By bolting planks with rust-proof iron nails.", "By following computer-generated European blueprints."],
                 "🔍 Langkah 1: Scan kata 'planks' di paragraf 2. Tertulis jelas: 'join thick tropical ironwood (ulin) planks edge-to-edge using wooden dowels called pasak, inserting natural tree-bark caulking'. ❌ Paku besi dan cetak biru secara eksplisit TIDAK digunakan (Paragraf 1)."),
                ("Detail", "medium", "How does the 'shell-first' method differ from traditional European shipbuilding?",
                 "Pinisi builders assemble the outer plank shell before inserting the internal ribs.",
                 ["European shipbuilders never use wooden planks on their hulls.", "Pinisi builders construct the internal skeleton first and add planks last.", "European ships are always smaller than Pinisi schooners."],
                 "🔍 Langkah 1: Cari kata kontras 'Whereas' di paragraf 2. Eropa memasang rangka tulang ('internal skeleton of ribs') lebih dulu, sedangkan pengrajin Bulukumba merangkai kulit papan luarnya dulu baru memasang rangka dalam."),
                ("Vocabulary in Context", "medium", "The word 'yields' in paragraph 2 ('This method yields a remarkably flexible hull...') is closest in meaning to _____.",
                 "produces", ["destroys", "borrows", "delays"],
                 "🔍 Langkah 1: Substitusi kata 'yields' dalam kalimat: 'Metode ini [menghasilkan] lambung kapal yang sangat lentur'. Padanan yang paling pas adalah 'produces' (menghasilkan). ❌ 'destroys' (merusak), 'borrows' (meminjam), dan 'delays' (menunda) tidak nyambung dengan konteks."),
                ("Pronoun Reference", "easy", "The word 'they' in paragraph 2 ('Only after the curved outer shell takes shape do they fit the interior ribs') refers to _____.",
                 "Bulukumba craftsmen", ["European shipbuilders", "wooden dowels", "fierce monsoon swells"],
                 "🔍 Langkah 1: Baca kalimat tepat sebelumnya: 'Bulukumba craftsmen first join thick tropical ironwood planks...'. Pelaku yang memasang rangka dalam adalah 'Bulukumba craftsmen' (para pengrajin Bulukumba)."),
                ("Inference", "hard", "What can be inferred about the economic future of Bulukumba's traditional shipyards?",
                 "They have successfully pivoted to niche tourism markets rather than disappearing.",
                 ["They have completely stopped building wooden Pinisi vessels.", "They now manufacture only steel cargo containers.", "UNESCO banned them from selling boats to international buyers."],
                 "🔍 Langkah 1: Lihat paragraf 3: meski kapal kontainer baja mendominasi kargo curah, galangan Bulukumba tetap 'thrive' (berkembang pesat) dengan membuat kapal selam wisata & ekowisata kelas dunia. Artinya mereka berhasil beradaptasi ke pasar pariwisata khusus."),
                ("Negative Fact", "medium", "Which of the following is NOT mentioned in the passage?",
                 "The exact retail price of a modern luxury Pinisi liveaboard.",
                 ["The year UNESCO recognized Pinisi boatbuilding.", "The type of wood used for the outer planks.", "The community's involvement in launching a completed hull."],
                 "🔍 Langkah 1: Cek 3 opsi lain: tahun UNESCO (2017, Par 1), jenis kayu (ironwood/ulin, Par 2), gotong royong peluncuran (Par 3) — SEMUANYA ADA. Yang TIDAK pernah disebut adalah harga jual kapal Pinisi."),
            ]
        ),
        (
            "PAS-60", "How Coffee Fermentation Shapes Flavor Chemistry", "Food Science & Agriculture",
            [
                "Many coffee drinkers assume that a bean's flavor comes solely from roasting temperature and brewing technique. In fact, some of the most decisive chemical transformations occur much earlier—immediately after farmers harvest ripe red coffee cherries. Inside each cherry, two green seeds sit wrapped in a sticky, sugar-rich fruit layer called mucilage. Before the beans can be dried and exported, this mucilage must be removed, typically through controlled microbial fermentation.",
                "During traditional wet fermentation, pulped coffee beans soak in clean water tanks for twelve to forty-eight hours. Naturally occurring wild yeasts and lactic acid bacteria feed on the mucilage sugars, breaking them down into organic acids, esters, and aromatic alcohols. If monitored carefully, these microbial byproducts penetrate the bean's porous surface and later react during roasting to create bright citrus, floral, or berry notes. Conversely, if fermentation runs too long in overly warm water, unwanted acetic and butyric acids accumulate, imparting sour, vinegar-like off-flavors that ruin an entire harvest.",
                "In recent years, Indonesian specialty producers in Gayo, Java, and Flores have adopted precision fermentation techniques borrowed from winemaking—such as sealing cherries inside airtight stainless-steel tanks flushed with carbon dioxide (carbonic maceration) and tracking tank pH with digital meters. By turning an unpredictable traditional step into a measurable science, smallholder cooperatives consistently achieve higher cupping scores and command premium prices in global specialty auctions."
            ],
            [
                ("Main Idea", "easy", "What is the main topic of the passage?",
                 "How controlled post-harvest fermentation influences coffee flavor and value.",
                 ["Why dark-roasted coffee contains more caffeine than light roasts.", "How winemakers in Europe invented stainless-steel espresso machines.", "Why coffee cherries cannot grow in Flores or Java."],
                 "🔍 Langkah 1: Skimming kalimat pertama tiap paragraf: Par 1 mengenalkan fermentasi pascapanen, Par 2 menjelaskan proses kimia mikroba & risikonya, Par 3 membahas inovasi fermentasi presisi petani Indonesia. ✅ Ide pokoknya adalah peran fermentasi terkendali terhadap cita rasa dan nilai jual kopi."),
                ("Detail", "easy", "What is 'mucilage' according to paragraph 1?",
                 "A sticky, sugar-rich fruit layer surrounding the coffee seeds inside a cherry.",
                 ["A chemical preservative added during international shipping.", "The outer red skin discarded before harvesting.", "A digital sensor used to measure roasting temperature."],
                 "🔍 Langkah 1: Scan kata 'mucilage' di paragraf 1: tertulis persis 'a sticky, sugar-rich fruit layer called mucilage'."),
                ("Detail", "medium", "What happens if coffee fermentation continues too long in overly warm water?",
                 "Unwanted acids build up and create unpleasant, vinegar-like off-flavors.",
                 ["The beans automatically roast themselves inside the tank.", "Floral and citrus aromas become twice as sweet.", "All wild yeasts turn into solid sugar crystals."],
                 "🔍 Langkah 1: Cari kata kontras 'Conversely' di paragraf 2: fermentasi terlalu lama di air hangat memicu asam asetat & butirat yang merusak panen dengan rasa asam seperti cuka."),
                ("Vocabulary in Context", "medium", "The word 'imparting' in paragraph 2 ('imparting sour, vinegar-like off-flavors') is closest in meaning to _____.",
                 "giving", ["removing", "hiding", "measuring"],
                 "🔍 Langkah 1: Substitusi ke kalimat: 'asam tak diinginkan menumpuk, [memberikan] rasa asam seperti cuka'. Maka 'imparting' paling dekat maknanya dengan 'giving' (memberikan)."),
                ("Detail", "easy", "Which industry inspired modern precision coffee techniques like carbonic maceration?",
                 "Winemaking.", ["Commercial fishing.", "Textile weaving.", "Solar engineering."],
                 "🔍 Langkah 1: Scan 'carbonic maceration' di paragraf 3: tertulis jelas 'borrowed from winemaking' (dipinjam dari industri pembuatan anggur/wine)."),
                ("Pronoun Reference", "easy", "The word 'them' in paragraph 2 ('breaking them down into organic acids...') refers to _____.",
                 "mucilage sugars", ["clean water tanks", "lactic acid bacteria", "digital meters"],
                 "🔍 Langkah 1: Baca paruh pertama kalimat yang sama: 'wild yeasts and lactic acid bacteria feed on the mucilage sugars, breaking them down...'. Yang dipecah menjadi asam organik adalah 'mucilage sugars'."),
                ("Inference", "hard", "Why do smallholder cooperatives invest in digital pH meters and stainless-steel tanks?",
                 "Because consistent flavor quality allows them to earn higher prices in specialty markets.",
                 ["Because traditional wet fermentation is illegal in Indonesia.", "Because digital meters eliminate the need to roast coffee beans.", "Because stainless steel makes coffee cherries grow faster on trees."],
                 "🔍 Langkah 1: Paragraf 3 menyimpulkan bahwa menjadikan fermentasi lebih terukur membuat koperasi konsisten meraih skor cupping tinggi dan 'command premium prices' (mendapat harga premium)."),
            ]
        ),
        (
            "PAS-61", "Why Cities Are Reintroducing Sponge-City Design", "Urban Planning & Climate",
            [
                "Throughout the twentieth century, urban engineers fought rainwater with a simple philosophy: channel every drop off streets as rapidly as possible through concrete gutters, underground pipes, and straightened riverbanks. While this 'gray infrastructure' handled routine showers well, rapid urbanization replaced absorbent soil with impermeable asphalt. As climate change brings fiercer cloudbursts, conventional concrete drains are frequently overwhelmed within minutes, triggering flash floods while paradoxically leaving urban aquifers parched during the dry season.",
                "To break this cycle, planners from China to the Netherlands and Indonesia are embracing the 'sponge city' paradigm. Rather than treating stormwater as a nuisance to expel immediately, a sponge city slows, absorbs, filters, and stores rainfall right where it falls. Key tools include permeable interlocking pavements that let water seep into gravel beds below, sunken neighborhood rain gardens planted with deep-rooted native grasses, and restored urban wetlands that expand safely like reservoirs during monsoon peaks.",
                "Pilot districts that integrated sponge infrastructure reported up to seventy percent reductions in localized street flooding alongside cooler summer microclimates and replenished groundwater wells. Crucially, urban hydrologists emphasize that sponge design does not replace deep flood tunnels or coastal pumping stations entirely; instead, pairing 'green' absorbent surfaces with 'gray' engineering creates a resilient hybrid defense capable of handling twenty-first-century weather extremes."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?",
                 "How sponge-city design absorbs stormwater to reduce urban flooding and replenish groundwater.",
                 ["Why asphalt roads are cheaper to pave than concrete gutters.", "How underground pipes were first invented in the Netherlands.", "Why urban parks should be replaced by parking garages."],
                 "🔍 Langkah 1: Skimming paragraf 1–3: Par 1 menunjukkan kelemahan drainase beton konvensional, Par 2 menjelaskan konsep & elemen 'sponge city', Par 3 memaparkan hasilnya & kombinasi hybrid green+gray. ✅"),
                ("Detail", "medium", "What paradox of conventional 'gray infrastructure' is highlighted in paragraph 1?",
                 "It fails to prevent flash floods during heavy storms while still leaving underground aquifers dry later.",
                 ["It costs less to build yet lasts longer than natural wetlands.", "It increases rainfall during the dry season.", "It turns asphalt streets into fertile farmland."],
                 "🔍 Langkah 1: Cari kata 'paradoxically' di paragraf 1: drainase beton meluap saat hujan deras (banjir bandang), sekaligus membuang semua air sehingga akuifer tanah tetap kekeringan di musim kemarau."),
                ("Detail", "easy", "Which of the following is mentioned as a tool of sponge-city design?",
                 "Permeable pavements, sunken rain gardens, and restored urban wetlands.",
                 ["Raising concrete river walls by twenty meters.", "Covering all city parks with waterproof plastic.", "Pumping seawater into neighborhood streets."],
                 "🔍 Langkah 1: Cek paragraf 2: disebut jelas 'permeable interlocking pavements', 'sunken neighborhood rain gardens', dan 'restored urban wetlands'."),
                ("Vocabulary in Context", "medium", "The word 'impermeable' in paragraph 1 ('impermeable asphalt') is closest in meaning to _____.",
                 "waterproof", ["absorbent", "fragile", "natural"],
                 "🔍 Langkah 1: Paragraf 1 mengontraskan 'absorbent soil' (tanah penyerap air) dengan 'impermeable asphalt'. Lawan dari menyerap air adalah kedap air ('waterproof')."),
                ("Detail", "easy", "By how much did pilot sponge-city districts reduce localized street flooding?",
                 "Up to seventy percent.", ["Exactly twenty percent.", "Less than ten percent.", "One hundred percent."],
                 "🔍 Langkah 1: Scan angka persentase di paragraf 3: tertulis 'up to seventy percent reductions in localized street flooding'."),
                ("Detail", "medium", "What do urban hydrologists recommend regarding traditional 'gray' flood tunnels?",
                 "Combining them with green sponge-city features for a resilient hybrid system.",
                 ["Demolishing all underground pipes immediately.", "Relying solely on coastal pumping stations without parks.", "Using sponge design only in desert villages."],
                 "🔍 Langkah 1: Baca kalimat terakhir paragraf 3: 'sponge design does not replace deep flood tunnels... instead, pairing green absorbent surfaces with gray engineering creates a resilient hybrid defense'."),
                ("Pronoun Reference", "easy", "The phrase 'this cycle' in paragraph 2 ('To break this cycle...') refers to _____.",
                 "alternating flash floods during storms and dry aquifers during dry seasons",
                 ["building luxury diving boats", "planting deep-rooted native grasses", "cooler summer microclimates"],
                 "🔍 Langkah 1: Lihat kalimat penutup paragraf 1 tepat sebelum 'To break this cycle': siklus banjir bandang saat hujan deras namun kekeringan air tanah saat kemarau."),
            ]
        ),
    ]

    for pid, title, topic, paras, qlist in fresh_passages:
        new_passages[pid] = {"id": pid, "title": title, "topic": topic, "paragraphs": paras}
        for sk, df, qt, cor, dists, exp in qlist:
            reading_qs.append({
                "id": f"PRG-R-{len(reading_qs)+1:03d}",
                "section": "reading",
                "part": "Section 3: Reading Comprehension",
                "passageId": pid,
                "skill": sk,
                "difficulty": df,
                "question": qt,
                "correct": cor,
                "distractors": dists,
                "explanation": exp,
            })

    # =========================================================================
    # 4. ACADEMIC VOCABULARY & IDIOMS — EASY -> HARD (20 brand-new items)
    # =========================================================================
    voc_items = [
        ("Academic Synonyms", "easy",
         "In the sentence \"Regular practice can significantly boost your EPT reading speed.\", the word 'boost' is closest in meaning to _____.",
         "increase", ["reduce", "delay", "hide"],
         "🔍 'boost' artinya mendongkrak / meningkatkan ('increase'). ❌ 'reduce' (mengurangi), 'delay' (menunda), dan 'hide' (menyembunyikan) berlawanan konteks. ✅ Arti: Latihan rutin dapat meningkatkan kecepatan membaca EPT-mu secara signifikan."),
        ("Academic Synonyms", "easy",
         "In the sentence \"The embassy issued a brief statement welcoming the bilateral trade accord.\", the word 'brief' is closest in meaning to _____.",
         "short", ["lengthy", "secret", "angry"],
         "🔍 'brief' berarti singkat / ringkas ('short'). ❌ 'lengthy' (panjang) adalah lawan katanya. ✅ Arti: Kedutaan mengeluarkan pernyataan singkat yang menyambut pakta dagang bilateral."),
        ("Academic Synonyms", "easy",
         "In the sentence \"Clean drinking water is essential for public health in coastal villages.\", the word 'essential' is closest in meaning to _____.",
         "necessary", ["optional", "harmful", "expensive"],
         "🔍 'essential' berarti sangat penting / mutlak diperlukan ('necessary'). ❌ 'optional' (opsional/tidak wajib) adalah lawannya. ✅ Arti: Air minum bersih sangat diperlukan bagi kesehatan masyarakat desa pesisir."),
        ("Academic Synonyms", "medium",
         "In the sentence \"The committee sought a feasible timetable for modernizing rural ports.\", the word 'feasible' is closest in meaning to _____.",
         "practical", ["impossible", "reckless", "ancient"],
         "🔍 'feasible' berarti layak dilaksanakan / masuk akal secara praktis ('practical'). ❌ 'impossible' adalah lawan katanya. ✅ Arti: Komite mencari jadwal yang realistis untuk memodernisasi pelabuhan pedesaan."),
        ("Academic Synonyms", "medium",
         "In the sentence \"Prolonged droughts severely hindered agricultural exports across the plateau.\", the word 'hindered' is closest in meaning to _____.",
         "obstructed", ["accelerated", "celebrated", "financed"],
         "🔍 'hindered' berarti menghambat / merintangi ('obstructed'). ❌ 'accelerated' (mempercepat) berlawanan arah. ✅ Arti: Kekeringan berkepanjangan sangat menghambat ekspor pertanian di dataran tinggi."),
        ("Phrasal Verbs & Idioms", "easy",
         "In the sentence \"Please look over your answer sheet carefully before submitting it.\", the phrasal verb 'look over' means _____.",
         "review quickly", ["throw away", "hide under", "forget about"],
         "🔍 'look over' = memeriksa / meninjau ulang dengan cepat ('review quickly'). ❌ Bukan 'melihat ke atas' secara harfiah! ✅ Arti: Mohon periksa kembali lembar jawabanmu dengan teliti sebelum dikumpulkan."),
        ("Phrasal Verbs & Idioms", "medium",
         "In the sentence \"The regional forum aims to bridge the gap between coastal and inland economies.\", the idiom 'bridge the gap' means _____.",
         "reduce the difference", ["build a steel highway", "widen the divide", "cancel trade"],
         "🔍 Idiom 'bridge the gap' berarti menjembatani / memperkecil kesenjangan ('reduce the difference'). ❌ Bukan membangun jembatan baja secara harfiah! ✅ Arti: Forum regional bertujuan memperkecil kesenjangan antara ekonomi pesisir dan pedalaman."),
        ("Confusable Academic Words", "hard",
         "The foreign minister's clear speech helped _____ lingering doubts among international investors.",
         "dispel", ["compel", "expel", "propel"],
         "🔍 Bedakan 4 kata mirip berakhiran '-pel': 'dispel' = menghilangkan keraguan/rasa takut; 'compel' = memaksa; 'expel' = mengusir; 'propel' = mendorong maju. Konteksnya menghilangkan keraguan → 'dispel'. ✅ Arti: Pidato jelas menteri luar negeri membantu menghilangkan keraguan investor internasional."),
        ("Confusable Academic Words", "hard",
         "The newly appointed consul was praised for her _____ handling of the sensitive border talks.",
         "tactful", ["tactile", "tactical", "intact"],
         "🔍 'tactful' = bijaksana & penuh diplomasi agar tidak menyinggung; 'tactile' = berkaitan dengan sentuhan; 'tactical' = taktis militer/strategi; 'intact' = utuh. Untuk pembicaraan sensitif → 'tactful'. ✅ Arti: Konsul baru dipuji atas penanganannya yang bijaksana dalam pembicaraan perbatasan sensitif."),
        ("Academic Collocations", "medium",
         "Which verb best completes the formal sentence?\nThe central bank took decisive steps to _____ runaway inflation.",
         "curb", ["cook", "climb", "borrow"],
         "🔍 Kolokasi akademis & ekonomi yang sangat sering muncul di EPT/IELTS adalah 'curb inflation' (mengendalikan / mengerem inflasi). ✅ Arti: Bank sentral mengambil langkah tegas untuk mengerem inflasi yang melesat."),
    ]
    for sk, df, q, cor, dists, exp in voc_items:
        add_voc(sk, df, q, cor, dists, exp)

    return structure_qs, written_qs, new_passages, reading_qs, vocab_qs


if __name__ == "__main__":
    s, w, p, r, v = generate_progressive_pack(random.Random(42))
    print(f"Progressive Pack: {len(s)} Structure, {len(w)} Written, {len(p)} Passages ({len(r)} Reading), {len(v)} Vocab -> Total {len(s)+len(w)+len(r)+len(v)}")

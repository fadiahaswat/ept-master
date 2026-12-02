"""
Generates data/lessons.js (window.EPT_LESSONS) — a complete, beginner-friendly,
plain-Indonesian EPT curriculum with 100% coverage of EVERY skill across all
2,858 questions (Structure, Written Expression, Listening, Reading, Vocab).
"""
import json
import os


LESSONS = [
    # =========================================================================
    # SECTION 2A: STRUCTURE (Covers ALL 18 Structure skills!)
    # =========================================================================
    {
        "id": "LES-STR-01",
        "section": "structure",
        "skills": ["Subject-Verb Agreement"],
        "title": "Subject-Verb Agreement (Kesesuaian Pelaku & Kata Kerja)",
        "simple": "Kalau pelakunya CUMA SATU (tunggal), kata kerjanya ditambah -s (is / has / indicates). Kalau pelakunya BANYAK (jamak), kata kerjanya tanpa -s (are / have / indicate). Abaikan keterangan panjang setelah kata of, in, on, from, along with!",
        "formula": "Subjek Tunggal → Verb + s/es (is/has) | Subjek Jamak → Verb polos (are/have) | The number of = Tunggal | A number of = Jamak",
        "wrong": "The report (on international tariffs) indicate a shift.",
        "right": "The report (on international tariffs) indicates a shift. (Artinya: Laporan tentang tarif internasional itu menunjukkan perubahan.)",
        "tip": "Coret semua kata di dalam frasa preposisi (of/in/on/from) agar subjek aslinya langsung kelihatan!"
    },
    {
        "id": "LES-STR-02",
        "section": "structure",
        "skills": ["Sentence Structure (S+V)"],
        "title": "Kalimat Lengkap Wajib Punya 1 Subjek + 1 Kata Kerja Utama",
        "simple": "Setiap kalimat bahasa Inggris wajib punya Pelaku (Subjek) dan Aksi (Kata Kerja Utama). Jangan pilih jawaban yang menambah subjek ganda (it/they) atau kata kerja V-ing sendirian tanpa to be!",
        "formula": "Subjek + Kata Kerja Utama (tanpa 'it/they' ganda dan tanpa 'which/who' yang bikin kalimat menggantung)",
        "wrong": "Geothermal plants in Sumatra they supply clean electricity.",
        "right": "Geothermal plants in Sumatra supply clean electricity. (Artinya: Pembangkit panas bumi di Sumatra memasok listrik bersih.)",
        "tip": "Cek dulu: kalimat sudah punya Subjek belum? Sudah punya Kata Kerja Utama belum?"
    },
    {
        "id": "LES-STR-03",
        "section": "structure",
        "skills": ["Appositives"],
        "title": "Appositives (Frasa Penjelas di Antara Dua Koma)",
        "simple": "Appositive adalah keterangan tambahan tentang subjek yang diapit dua koma, misalnya 'Marie Curie, seorang ilmuwan fisika, memenangkan Nobel'. Karena cuma keterangan tambahan, isinya TIDAK BOLEH pakai kata kerja (is/was) atau subjek ganda (he/she/it)!",
        "formula": "Subjek, [Frasa Benda Penjelas tanpa is/was], Kata Kerja Utama...",
        "wrong": "Borobudur, is the largest Buddhist temple, was built in Java.",
        "right": "Borobudur, the largest Buddhist temple, was built in Java. (Artinya: Borobudur, candi Buddha terbesar, dibangun di Jawa.)",
        "tip": "Kalau melihat pola 'Nama, _____, Verb...', langsung buang opsi yang ada 'is/was/it/he/she/which'!"
    },
    {
        "id": "LES-STR-04",
        "section": "structure",
        "skills": ["Participles & Reduced Clauses"],
        "title": "Participles & Reduced Clauses (V-ing Aktif vs V3 Pasif)",
        "simple": "Kalau kalimat sudah punya kata kerja utama di belakang, bagian penjelasnya cukup memakai V-ing (artinya 'yang me-...') atau V3 (artinya 'yang di-...'). Jangan masukkan 'is/was/were' lagi!",
        "formula": "Makna Aktif ('yang me-...') → V-ing | Makna Pasif ('yang di-... oleh') → V3 (Past Participle)",
        "wrong": "The documents were reviewed by the officer must be signed.",
        "right": "The documents reviewed by the officer must be signed. (Artinya: Dokumen yang ditinjau petugas itu harus ditandatangani.)",
        "tip": "Ada kata 'by ...' setelah titik-titik? 90% jawabannya V3 (pasif)!"
    },
    {
        "id": "LES-STR-05",
        "section": "structure",
        "skills": ["Adverb Clauses & Connectors", "Prepositions vs Conjunctions"],
        "title": "Preposisi vs Konjungsi (Despite vs Although, Because of vs Because)",
        "simple": "Cukup cek apakah setelah titik-titik ada KATA KERJA (kalimat lengkap) atau hanya KATA BENDA saja. Tidak perlu menerjemahkan seluruh kalimat!",
        "formula": "Cuma Benda (tanpa Verb) → Despite / In spite of / Because of / Due to / During | Ada S + Verb → Although / Even though / Because / Since / While / Whereas / Unless / Provided that",
        "wrong": "Despite of the heavy rain, the summit continued. / Although the heavy rain...",
        "right": "Despite the heavy rain, the summit continued. (Artinya: Meskipun hujan deras, KTT tetap berlanjut.)",
        "tip": "'Despite of' SELALU SALAH di ujian EPT/TOEFL!"
    },
    {
        "id": "LES-STR-06",
        "section": "structure",
        "skills": ["Noun & Adjective Clauses"],
        "title": "Noun & Adjective Clauses (Who, Whom, Whose, Which, Where, What, That)",
        "simple": "Kata penghubung klausa dipakai untuk menyambung keterangan tentang orang/benda (who/whom/whose/which/where) atau kalimat tanya tidak langsung (how/when/why/whether). Ingat: di tengah kalimat, urutan kata TIDAK dibalik seperti kalimat tanya!",
        "formula": "Orang (Subjek) → who | Orang (Objek) → whom | Kepemilikan → whose + Noun | Benda → which/that | Tempat → where | Kalimat tanya di tengah → Connector + S + V (bukan did/will + S)",
        "wrong": "Do you know when will the keynote address begin?",
        "right": "Do you know when the keynote address will begin? (Artinya: Apakah kamu tahu kapan pidato utama akan dimulai?)",
        "tip": "Setelah preposisi (in/to/of/before) untuk benda, selalu pakai 'which' (bukan 'that' atau 'where')!"
    },
    {
        "id": "LES-STR-07",
        "section": "structure",
        "skills": ["Inversion"],
        "title": "Inversi (Urutan Kata Dibalik Seperti Kalimat Tanya)",
        "simple": "Kalau kalimat diawali kata bermakna negatif/jarang (Rarely, Never, Seldom, Not only, Little, Hardly, No sooner, Only after, Under no circumstances) atau keterangan tempat, urutannya dibalik: Kata Bantu + Subjek + Verb!",
        "formula": "Kata Negatif + Auxiliary (do/did/have/had/can/was/were) + Subjek + Verb | Conditional tanpa 'If': Had + S + V3 | Were + S + to V1 | Should + S + V1",
        "wrong": "Rarely diplomats have encountered such a complex impasse.",
        "right": "Rarely have diplomats encountered such a complex impasse. (Artinya: Jarang sekali para diplomat menghadapi kebuntuan serumit itu.)",
        "tip": "Lihat awal kalimat! Begitu ketemu Rarely/Never/Not only/Seldom/Little/No sooner → langsung cari opsi yang dibalik!"
    },
    {
        "id": "LES-STR-08",
        "section": "structure",
        "skills": ["Parallel Structure & Correlatives"],
        "title": "Parallel Structure & Pasangan Wajib (Correlative Conjunctions)",
        "simple": "Daftar yang dihubungkan 'and / or' harus punya bentuk kata yang seragam (sama-sama kata benda, sama-sama V-ing, atau sama-sama V1). Hafalkan juga 4 pasangan jodoh yang tidak boleh tertukar!",
        "formula": "both ... and | either ... or | neither ... nor | not only ... but also | A, B, and C (bentuk harus sama!)",
        "wrong": "The project aims to stabilize walls, repair roofs, and preserving murals.",
        "right": "The project aims to stabilize walls, repair roofs, and preserve murals. (Artinya: Proyek ini bertujuan menstabilkan dinding, memperbaiki atap, dan melestarikan mural.)",
        "tip": "Cek kata persis sebelum 'and' — jawaban setelah 'and' harus sejenis dengan kata sebelumnya!"
    },
    {
        "id": "LES-STR-09",
        "section": "structure",
        "skills": ["Comparatives & Superlatives"],
        "title": "Perbandingan (Comparatives, Superlatives & Double Comparatives)",
        "simple": "Untuk pola 'Semakin ..., semakin ...' selalu pakai 'The + lebih..., the + lebih...'. Untuk membandingkan tanpa mengulang kata benda, gunakan 'that of' (tunggal) atau 'those of' (jamak).",
        "formula": "The + comparative ..., the + comparative ... | 2 hal → the + lebih (-er/more) | ≥3 hal → the + paling (-est/most) | Tunggal → that of | Jamak → those of | different from",
        "wrong": "The higher the altitude, lower the air pressure becomes.",
        "right": "The higher the altitude, the lower the air pressure becomes. (Artinya: Semakin tinggi ketinggian, semakin rendah tekanan udaranya.)",
        "tip": "Jangan lupa kata 'the' di kedua sisi pada pola 'The more..., the more...'!"
    },
    {
        "id": "LES-STR-10",
        "section": "structure",
        "skills": ["Subjunctive Mood"],
        "title": "Subjunctive Mood (Kata Saran/Perintah + that + V1 Polos)",
        "simple": "Setelah kata kerja atau sifat bermakna saran/tuntutan/keharusan (recommend, insist, demand, require, propose, suggest, essential, imperative, vital + that), kata kerja setelahnya WAJIB bentuk paling polos (V1 tanpa -s/-ed, atau 'be + V3' untuk pasif)!",
        "formula": "recommend / insist / demand / essential + that + Subjek + V1 polos (atau 'be + V3' / 'not + V1')",
        "wrong": "The panel insisted that the agency publishes all data transparently.",
        "right": "The panel insisted that the agency publish all data transparently. (Artinya: Panel menuntut agar lembaga tersebut memublikasikan semua data secara transparan.)",
        "tip": "Meski subjeknya tunggal (she / the agency / every candidate), tetap pakai V1 tanpa -s!"
    },
    {
        "id": "LES-STR-11",
        "section": "structure",
        "skills": ["Causative Verbs"],
        "title": "Causative Verbs (Menyuruh / Meminta Orang Lain Mengerjakan)",
        "simple": "Kata kerja causative (have, get, make, let) dipakai saat kita meminta orang lain melakukan sesuatu atau membuat suatu benda dikerjakan (pasif).",
        "formula": "have / make / let + ORANG + V1 polos | get + ORANG + to V1 | have / get + BENDA + V3 (pasif)",
        "wrong": "The embassy had a translator to render the accord. / had all folders print.",
        "right": "The embassy had a translator render the accord. / had all folders printed. (Artinya: Kedutaan meminta penerjemah menerjemahkan / menyuruh semua map dicetak.)",
        "tip": "Cek objeknya ORANG (aktif) atau BENDA (pasif → selalu V3)!"
    },
    {
        "id": "LES-STR-12",
        "section": "structure",
        "skills": ["Gerunds & Infinitives"],
        "title": "Gerund (V-ing) vs To-Infinitive (to V1)",
        "simple": "Beberapa kata kerja wajib diikuti V-ing (avoid, postpone, consider, suggest, deny, finish), sedangkan yang lain wajib diikuti to + V1 (decide, refuse, agree, manage, intend, offer, pledge). Setelah preposisi (in, of, from, committed to, look forward to) SELALU V-ing!",
        "formula": "avoid / postpone / consider / suggest + V-ing | decide / agree / refuse / manage + to V1 | Preposisi (in/by/from/committed to/look forward to) + V-ing",
        "wrong": "We look forward to welcome the delegates. / They postponed to sign the pact.",
        "right": "We look forward to welcoming the delegates. / They postponed signing the pact.",
        "tip": "Hati-hati jebakan 'to' yang sebenarnya preposisi: committed to, accustomed to, look forward to, object to → SEMUANYA diikuti V-ing!"
    },
    {
        "id": "LES-STR-13",
        "section": "structure",
        "skills": ["Tenses, Conditionals & Modals"],
        "title": "Tenses, Pengandaian (Conditionals) & Modal Perfect",
        "simple": "Cocokkan keterangan waktu dengan tensenya: 'Since + tahun lalu' pakai Present Perfect (have/has V3), 'Before + lampau' pakai Past Perfect (had V3), 'By + masa depan' pakai Future Perfect. Untuk Conditional, cocokkan pasangan If dan klausa utamanya!",
        "formula": "Type 1: If + V1, will + V1 | Type 2: If + V2/were, would + V1 | Type 3: If + had V3, would have + V3 | Kesimpulan lampau: must/should have + V3",
        "wrong": "If the wetlands had been preserved, the surge will cause less damage.",
        "right": "If the wetlands had been preserved, the surge would have caused less damage. (Artinya: Jika lahan basah dijaga, gelombang tidak akan menimbulkan kerusakan separah itu.)",
        "tip": "Di klausa waktu masa depan (Once/When/Before + nanti), pakai Present Simple — JANGAN pakai 'will'!"
    },
    {
        "id": "LES-STR-14",
        "section": "structure",
        "skills": ["Passive Voice"],
        "title": "Kalimat Pasif (be + V3)",
        "simple": "Kalau subjeknya adalah benda/dokumen/aturan yang 'di-...' (menerima tindakan, bukan melakukan tindakan), wajib gunakan pola pasif: to be (is/are/was/were/been/be) + V3!",
        "formula": "Subjek Penerima Aksi + be (sesuai tense) + V3 (Past Participle) [+ by pelaku]",
        "wrong": "All diplomatic passports issue by the Ministry of Foreign Affairs.",
        "right": "All diplomatic passports are issued by the Ministry of Foreign Affairs. (Artinya: Semua paspor diplomatik diterbitkan oleh Kementerian Luar Negeri.)",
        "tip": "Tanyakan: 'Apakah subjek ini bisa melakukan aksinya sendiri?' Paspor tidak bisa menerbitkan dirinya sendiri → berarti Pasif!"
    },
    {
        "id": "LES-STR-15",
        "section": "structure",
        "skills": ["Modifiers, Quantifiers & Articles"],
        "title": "So...that vs Such...that, Quantifiers & Artikel (a / an)",
        "simple": "Gunakan 'so' sebelum kata sifat saja atau many/much/few/little, dan 'such' sebelum frasa benda. Artikel 'a' vs 'an' ditentukan oleh BUNYI pengucapan (bukan huruf tulisan!): 'an hour' (bunyi auer), 'a European / a university' (bunyi yu-).",
        "formula": "so + Adj/Adv/many/much + that | such + (a/an) + Adj + Noun + that | too + Adj + to V1 | Adj + enough + to V1",
        "wrong": "It was so an intricate issue that talks lasted months. / an European university",
        "right": "It was such an intricate issue that talks lasted months. / a European university",
        "tip": "Ada kata 'many/much/few/little'? Pasti pakai 'so', bukan 'such'!"
    },
    {
        "id": "LES-STR-16",
        "section": "structure",
        "skills": ["Word Form (Parts of Speech)"],
        "title": "Word Form (Memilih Noun, Verb, Adjective, atau Adverb)",
        "simple": "Lihat posisi titik-titik terhadap kata di kiri dan kanannya: sebelum Kata Benda → butuh Adjective; menjelaskan Kata Kerja/Sifat → butuh Adverb (-ly); setelah 'the/a/its' → butuh Noun; setelah 'must/will/can/to' → butuh Verb dasar.",
        "formula": "the/a + [Adj] + Noun | Verb + Adverb (-ly) | Adverb (-ly) + Adj | modal/to + Verb (V1)",
        "wrong": "The delegation responded favorable to the proposal.",
        "right": "The delegation responded favorably to the proposal. (Artinya: Delegasi merespons positif terhadap usulan tersebut.)",
        "tip": "Cek akhiran kata: -tion/-ment/-ity/-ance = Noun; -al/-ive/-ous/-able = Adj; -ly = Adverb!"
    },
    {
        "id": "LES-STR-17",
        "section": "structure",
        "skills": ["Prepositions & Collocations"],
        "title": "Preposisi Pasangan Baku (Collocations)",
        "simple": "Dalam bahasa Inggris akademis, banyak kata sifat dan kata kerja punya pasangan preposisi tetap yang tidak bisa diterjemahkan mentah-mentah dari bahasa Indonesia.",
        "formula": "consistent WITH | reliant/based ON | proficient/specialize IN | vulnerable/superior/accessible TO | renowned/vital FOR | abstain/stem FROM | consist OF | aimed AT",
        "wrong": "The new design is superior than earlier models. / proficient at French",
        "right": "The new design is superior to earlier models. / proficient in French",
        "tip": "Hafalkan pasangan favorit EPT: 'different FROM', 'superior TO', 'consistent WITH', 'consist OF', 'rely ON'!"
    },

    # =========================================================================
    # SECTION 2B: WRITTEN EXPRESSION (Covers ALL 9 Written Expression skills!)
    # =========================================================================
    {
        "id": "LES-WRT-01",
        "section": "written",
        "skills": ["Word Form"],
        "title": "Deteksi Kesalahan Jenis Kata (Word Form) — Jebakan #1!",
        "simple": "Di soal cari kesalahan [A]–[D], cek apakah kata berakhiran -ly salah nempel di depan kata benda, atau kata sifat salah dipakai untuk menjelaskan kata kerja!",
        "formula": "Adverb (-ly) TIDAK BOLEH menjelaskan Kata Benda | Adjective TIDAK BOLEH menjelaskan Kata Kerja atau Kata Sifat lain",
        "wrong": "Volcanic soil is [extreme] fertile. / A [rapidly] expansion occurred.",
        "right": "Volcanic soil is extremely fertile. / A rapid expansion occurred.",
        "tip": "Kalau melihat kata sifat & adverb digarisbawahi, langsung cek kata yang dijelaskan tepat di sebelahnya!"
    },
    {
        "id": "LES-WRT-02",
        "section": "written",
        "skills": ["Verb Forms & Tenses"],
        "title": "Deteksi Kesalahan Bentuk Kata Kerja (Modal, Pasif, V2 vs V3)",
        "simple": "Periksa 4 jebakan verb paling sering muncul: (1) Modal + to V1 (harus tanpa 'to'), (2) Pasif 'be + V1' (harus V3), (3) 'has/have/was + V2' (seperti 'has began / were wrote' — harus V3 'begun/written'!), (4) Preposisi + V1 (harus V-ing).",
        "formula": "must/can/will + V1 polos | be/have/has/had + V3 | by/in/committed to/accustomed to + V-ing",
        "wrong": "Applicants must [to submit] forms. / The treaty was [wrote] in English.",
        "right": "Applicants must submit forms. / The treaty was written in English.",
        "tip": "Hafalkan V3 tak beraturan favorit EPT: begun, written, spoken, chosen, driven, taken, fallen, risen, known!"
    },
    {
        "id": "LES-WRT-03",
        "section": "written",
        "skills": ["Prepositions & Connectors"],
        "title": "Deteksi Kesalahan Preposisi & Konektor",
        "simple": "Waspadai 5 kesalahan klasik: 'Despite of' (salah, buang 'of'), 'Because + benda' (harus 'Because of'), 'During + kalimat' (harus 'While'), 'between' untuk 3+ pihak (harus 'among'), dan 'different than' (harus 'different from').",
        "formula": "Despite (tanpa of) | Because of + Benda | While + S+V | between (2 pihak) vs among (≥3 pihak) | different FROM",
        "wrong": "[Despite of] the rain... / divided [between] the five universities.",
        "right": "Despite the rain... / divided among the five universities.",
        "tip": "Kalau melihat 'Despite of' digarisbawahi, langsung pilih itu tanpa ragu!"
    },
    {
        "id": "LES-WRT-04",
        "section": "written",
        "skills": ["Subject-Verb Agreement"],
        "title": "Deteksi Kesalahan Tunggal vs Jamak (SVA)",
        "simple": "Cek kesesuaian Subjek Inti dengan Kata Kerja atau Auxiliary (do/does, is/are, has/have). Jangan tertipu kata benda di dalam frasa 'of/in/from'!",
        "formula": "Subjek Tunggal (Each/Every/The number of) → Verb tunggal (is/has/does/V+s) | Subjek Jamak (A number of/Both/Results) → Verb jamak (are/have/do/V polos)",
        "wrong": "The results of the study [indicates] warming. / Solar panels [does not].",
        "right": "The results of the study indicate warming. / Solar panels do not.",
        "tip": "Periksa juga akhir kalimat kontras 'whereas X does not / do not' — sesuaikan dengan subjek X!"
    },
    {
        "id": "LES-WRT-05",
        "section": "written",
        "skills": ["Parallel Structure"],
        "title": "Deteksi Kesalahan Kesetaraan (Parallel Structure)",
        "simple": "Dalam daftar A, B, and C, kalau salah satu bentuknya beda sendiri (misal: planning, executing, and to evaluate), itulah yang SALAH! Cek juga pasangan korelatif yang tertukar.",
        "formula": "V-ing, V-ing, and V-ing | not only ... BUT also (bukan and) | neither ... NOR (bukan or) | both ... AND (bukan as well as)",
        "wrong": "responsible for planning, executing, and [to evaluate] programs.",
        "right": "responsible for planning, executing, and evaluating programs.",
        "tip": "Begitu melihat 'not only / neither / both' atau daftar koma + 'and', langsung cek paralelismenya!"
    },
    {
        "id": "LES-WRT-06",
        "section": "written",
        "skills": ["Nouns & Quantifiers"],
        "title": "Deteksi Kesalahan Kata Benda (Uncountable & Angka Jamak)",
        "simple": "Jangan pernah tambah -s pada kata benda tak terhitung (information, equipment, research, advice, evidence, furniture, luggage). Sebaliknya, setelah angka jamak (three, five, ten) kata benda terhitung WAJIB pakai -s!",
        "formula": "Uncountable (tanpa -s): information, equipment, research, evidence + much/little/less | Countable jamak (+s): three years, five days + many/few/fewer/other",
        "wrong": "useful [informations] / [much] factors / for three [year].",
        "right": "useful information / many factors / for three years.",
        "tip": "Ingat juga: 'another' hanya untuk tunggal, 'other' untuk jamak!"
    },
    {
        "id": "LES-WRT-07",
        "section": "written",
        "skills": ["Comparatives & Articles"],
        "title": "Deteksi Kesalahan Perbandingan Ganda & Artikel (a / an)",
        "simple": "Hindari perbandingan dobel ('more cheaper', 'most highest'), pasangan perbandingan salah ('larger as' → harus 'larger than'), dan artikel 'a/an' yang salah bunyi ('an European' → harus 'a European').",
        "formula": "cheaper (bukan more cheaper) | the highest (bukan most highest) | lebih + THAN (bukan as) | a European/university | an hour/honest",
        "wrong": "The plant is [more cheaper] than before. / [an] European university.",
        "right": "The plant is cheaper than before. / a European university.",
        "tip": "Kalau melihat 'more + kata berakhiran -er' atau 'most + -est', itu pasti salah!"
    },
    {
        "id": "LES-WRT-08",
        "section": "written",
        "skills": ["Pronouns"],
        "title": "Deteksi Kesalahan Kata Ganti (Pronouns)",
        "simple": "Cek 4 hal: (1) Each/Every + singular → kata gantinya 'its / his or her' (bukan 'their'), (2) Orang pakai 'who/whom' (bukan 'which'), (3) Setelah preposisi/verb pakai objek 'me/us/him/her/them' (bukan 'I/we/he/she/they'), (4) 'its' (milik) vs 'it's' (it is).",
        "formula": "Each state → its | Each diplomat → his or her | to my colleague and ME (bukan I) | diplomat WHO (bukan which)",
        "wrong": "Each member state must submit [their] report. / sent to my colleague and [I].",
        "right": "Each member state must submit its report. / sent to my colleague and me.",
        "tip": "Coba hilangkan kata sebelum 'and': 'sent to I' terdengar aneh kan? Yang benar 'sent to me'!"
    },
    {
        "id": "LES-WRT-09",
        "section": "written",
        "skills": ["Word Choice & Redundancy"],
        "title": "Deteksi Kata Boros (Redundancy) & Salah Pilih Kata",
        "simple": "Dalam bahasa Inggris formal, dua kata yang maknanya sama tidak boleh digabung (pleonasme), misalnya 'return back' (kembali kembali) atau 'repeat again' (ulang lagi).",
        "formula": "return (tanpa back) | repeat (tanpa again) | cooperate/merge (tanpa together) | sufficient (tanpa enough) | summary (tanpa brief)",
        "wrong": "The delegation [returned back] to Jakarta yesterday.",
        "right": "The delegation returned to Jakarta yesterday.",
        "tip": "Hati-hati juga bedakan: 'do/conduct research' (bukan make), 'tell someone' vs 'say to someone'!"
    },

    # =========================================================================
    # SECTION 1: LISTENING COMPREHENSION (Covers ALL 14 Listening skills!)
    # =========================================================================
    {
        "id": "LES-LIS-01",
        "section": "listening",
        "skills": ["Idioms & Expressions"],
        "title": "Listening Part A: Idiom & Ungkapan Sehari-hari",
        "simple": "Jangan terjemahkan idiom kata per kata! Fokus pada makna kiasannya di ucapan Pembicara Kedua, dan hindari jawaban yang memakai kata persis sama tapi makna harfiah.",
        "formula": "burn the midnight oil = begadang belajar | on the fence = masih ragu | under the weather = kurang sehat | put on the back burner = ditunda | a piece of cake = sangat mudah | not see eye to eye = tidak setuju",
        "wrong": "Audio: 'I had to burn the midnight oil.' → Pilih: 'She damaged her lamp.' (SALAH!)",
        "right": "Pilih: 'She stayed up very late working.' (Artinya: Ia begadang bekerja sampai larut malam.)",
        "tip": "Kalau di opsi ada kata yang bunyinya/bentuknya persis sama dengan idiomnya (lamp/oil/cake/fence), hampir pasti jebakan!"
    },
    {
        "id": "LES-LIS-02",
        "section": "listening",
        "skills": ["Implied Meaning", "Inference"],
        "title": "Listening: Makna Tersirat (Implied Meaning & Inference)",
        "simple": "Pembicara sering menjawab secara tidak langsung (sopan/menyindir). Kamu harus menyimpulkan maksud sebenarnya dari petunjuk kalimat Pembicara Kedua.",
        "formula": "'I wish I could, but...' = Menolak karena sibuk | 'It closes Saturday and reopens Monday' = Tutup hari Minggu | 'Checking their watches' = Bosan",
        "wrong": "Audio: 'I'd love to go, if I didn't have an essay due tomorrow.' → Pilih: 'She will attend.' (SALAH!)",
        "right": "Pilih: 'She cannot attend because of her assignment.' (Artinya: Ia tidak bisa hadir karena tugas esai.)",
        "tip": "Perhatikan kalimat pengandaian ('if I didn't have...') — faktanya selalu KEBALIKAN dari pengandaiannya!"
    },
    {
        "id": "LES-LIS-03",
        "section": "listening",
        "skills": ["Negatives & Comparisons"],
        "title": "Listening: Negatif Ganda & Perbandingan",
        "simple": "Dua kata negatif yang bertemu menjadi POSITIF! Kalimat seperti 'I couldn't be more pleased' artinya justru 'Sangat puas sekali'.",
        "formula": "not unheard of = mungkin terjadi | couldn't be more pleased = sangat puas | hardly anyone = hampir tak ada | far from it = sama sekali tidak (kebalikannya)",
        "wrong": "Audio: 'It wasn't nearly as tough as Reading.' → Pilih: 'Reading was easy.' (SALAH!)",
        "right": "Pilih: 'Reading was more difficult.' (Artinya: Bagian Reading jauh lebih sulit.)",
        "tip": "Dengar baik-baik kata semi-negatif: hardly, barely, scarcely, seldom, nowhere!"
    },
    {
        "id": "LES-LIS-04",
        "section": "listening",
        "skills": ["Suggestions & Advice", "Suggestions & Assumptions", "Assumptions & Corrections"],
        "title": "Listening: Saran, Persetujuan & Koreksi Jadwal",
        "simple": "Kenali pola saran ('Why don't you...?', 'How about...?', 'Let's...'), persetujuan kuat ('You can say that again!'), dan koreksi jadwal ('It was, but... moved it to...').",
        "formula": "Why don't you / How about / What if → Saran | You can say that again! → Sangat setuju | Oh, so ... after all! → Sebelumnya mengira tidak terjadi",
        "wrong": "Audio: 'You can say that again!' → Pilih: 'She didn't hear what he said.' (SALAH!)",
        "right": "Pilih: 'She strongly agrees with him.' (Artinya: Ia sangat setuju dengannya.)",
        "tip": "Pada soal koreksi jadwal/ruangan, abaikan jadwal lama dari Pembicara 1 — jawab dengan jadwal BARU dari Pembicara 2!"
    },
    {
        "id": "LES-LIS-05",
        "section": "listening",
        "skills": ["Who / What / Where", "Next Action & Details", "Next Action"],
        "title": "Listening: Menebak Lokasi, Profesi & Langkah Berikutnya",
        "simple": "Kumpulkan 2–3 kata kunci profesi/lokasi dari dialog untuk menyimpulkan siapa pembicaranya, di mana lokasinya, atau apa yang akan dilakukan selanjutnya.",
        "formula": "check out journals / student ID → Perpustakaan | Terminal / boarding gate → Bandara | thesis / footnotes → Dosen Pembimbing | legalization / diploma → Loket Konsuler",
        "wrong": "Audio menyebut 'check out journals for 7 days' → Pilih: 'At a bookstore.' (SALAH!)",
        "right": "Pilih: 'At a university library.' (Toko buku untuk membeli, perpustakaan untuk meminjam 7 hari.)",
        "tip": "Untuk 'What will X probably do next?', fokus pada arahan terakhir Pembicara Kedua!"
    },
    {
        "id": "LES-LIS-06",
        "section": "listening",
        "skills": ["Main Idea", "Detail", "Purpose", "Application"],
        "title": "Listening Part B & C: Ide Pokok, Detail & Kuliah Akademik",
        "simple": "Di rekaman panjang (Part B & C), pertanyaan SELALU berurutan dari awal sampai akhir audio! Kalimat pertama hampir selalu menjawab Main Idea.",
        "formula": "Kalimat 1–2 → Main Idea | Angka / Alasan (because/since) / Kontras (unlike/whereas) → Detail & Purpose",
        "wrong": "Bingung mencatat semua kata hingga ketinggalan informasi penting di akhir audio.",
        "right": "Catat poin singkat saja: Topik Utama, Angka/Persentase, Penyebab (Why), dan Solusi/Kesimpulan.",
        "tip": "Sebelum menekan Putar Audio, baca cepat pertanyaannya dulu agar telingamu langsung 'nangkap' kata kuncinya!"
    },

    # =========================================================================
    # SECTION 3: READING COMPREHENSION (Covers ALL 8 Reading skills!)
    # =========================================================================
    {
        "id": "LES-RDG-01",
        "section": "reading",
        "skills": ["Main Idea"],
        "title": "Reading: Menemukan Ide Pokok (Main Idea)",
        "simple": "Jangan baca seluruh teks untuk soal Main Idea! Cukup baca Judul + Kalimat Pertama di tiap paragraf (Skimming 30 detik), lalu pilih jawaban yang merangkum keseluruhan teks (tidak terlalu sempit dan tidak melenceng).",
        "formula": "Main Idea = Judul + Kalimat Pertama Paragraf 1, 2, 3 (harus mencakup semua paragraf!)",
        "wrong": "Memilih opsi yang hanya membahas 1 contoh kecil di paragraf 3.",
        "right": "Memilih opsi yang merangkum topik utama dari paragraf 1 hingga paragraf terakhir.",
        "tip": "Opsi yang terlalu spesifik (hanya menyebut 1 contoh/angka) biasanya adalah detail, bukan Main Idea!"
    },
    {
        "id": "LES-RDG-02",
        "section": "reading",
        "skills": ["Detail", "Negative Fact"],
        "title": "Reading: Detail Tersurat & Fakta Negatif (NOT Mentioned)",
        "simple": "Gunakan teknik Scanning: ambil 1 kata unik dari pertanyaan (tahun, nama tempat, istilah), cari cepat posisi kata itu di teks, lalu baca 1–2 kalimat di sekitarnya. Untuk soal 'NOT mentioned / NOT supported', eliminasi 3 opsi yang ADA di teks!",
        "formula": "Stated Detail → Cari parafrase yang maknanya sama dengan teks | Negative Fact (NOT) → 3 opsi BENAR ada di teks, 1 opsi SALAH/TIDAK ADA (itulah jawabannya!)",
        "wrong": "Membaca ulang seluruh teks dari awal untuk setiap soal detail.",
        "right": "Langsung loncat ke paragraf yang disebut soal (misal: 'According to paragraph 2...').",
        "tip": "Perhatikan kata huruf besar 'NOT' atau 'EXCEPT' di pertanyaan agar tidak terbalik memilih!"
    },
    {
        "id": "LES-RDG-03",
        "section": "reading",
        "skills": ["Vocabulary in Context"],
        "title": "Reading: Kosakata dalam Konteks (Closest in Meaning)",
        "simple": "Meski kamu belum tahu arti kata yang ditanyakan, baca kalimat sebelum dan sesudahnya! Biasanya ada petunjuk sinonim, contoh, atau kontras ('however', 'unlike') yang membocorkan maknanya.",
        "formula": "Coba masukkan setiap pilihan jawaban (A–D) menggantikan kata yang ditanyakan → pilih yang paling nyambung dengan alur kalimat!",
        "wrong": "Menebak asal tanpa membaca kalimat tempat kata itu berada.",
        "right": "Substitusi pilihan ke dalam kalimat asli untuk memastikan nuansa positif/negatifnya cocok.",
        "tip": "Kerjakan soal Vocabulary & Pronoun Reference paling awal karena paling cepat dan hemat waktu!"
    },
    {
        "id": "LES-RDG-04",
        "section": "reading",
        "skills": ["Pronoun Reference"],
        "title": "Reading: Rujukan Kata Ganti (It / They / Their / These)",
        "simple": "Jawaban kata ganti ('The word They/These refers to...') hampir selalu berada di KALIMAT YANG SAMA (sebelum kata ganti) atau 1 KALIMAT TEPAT SEBELUMNYA! Cocokkan tunggal vs jamaknya.",
        "formula": "it / its / this → cari kata benda TUNGGAL sebelumnya | they / their / these → cari kata benda JAMAK sebelumnya",
        "wrong": "Mencari jawaban di paragraf lain yang jauh setelah kata ganti tersebut.",
        "right": "Baca 1 kalimat tepat sebelum kata ganti, lalu ganti pronoun itu dengan pilihan jawaban untuk mengecek kelogisannya.",
        "tip": "Kalau kata gantinya 'These advances / They' (jamak), langsung coret semua pilihan yang tunggal!"
    },
    {
        "id": "LES-RDG-05",
        "section": "reading",
        "skills": ["Inference", "Purpose", "Tone"],
        "title": "Reading: Kesimpulan Tersirat (Inference), Tujuan & Nada Penulis",
        "simple": "Inference menanyakan kesimpulan logis yang tidak ditulis mentah-mentah tapi pasti benar berdasarkan fakta di teks. Tone/Purpose melihat sikap penulis (objektif/optimistis/kritis) atau alasan ia menyebut suatu contoh.",
        "formula": "Inference = Fakta di Teks + Logika Sederhana (hindari opsi ekstrem seperti 'always / never / completely impossible')",
        "wrong": "Memilih kesimpulan yang terlalu ekstrem atau berdasar opini pribadi di luar teks.",
        "right": "Memilih kesimpulan yang paling dekat dan langsung didukung oleh bukti kalimat di paragraf terkait.",
        "tip": "Nada artikel akademik EPT/TOEFL hampir selalu objektif, informatif, atau optimistis-seimbang (jarang sekali marah/sarkastik)!"
    },

    # =========================================================================
    # BONUS: ACADEMIC VOCABULARY & IDIOMS (Covers ALL 5 Vocab skills!)
    # =========================================================================
    {
        "id": "LES-VOC-01",
        "section": "vocab",
        "skills": ["Academic Synonyms", "Contextual Vocabulary"],
        "title": "Academic Word List (AWL) & Sinonim Akademis",
        "simple": "Kata-kata akademis (seperti ubiquitous, mitigate, pragmatic, unprecedented, corroborate, alleviate, stringent) sangat sering muncul di teks Reading EPT & TOEFL. Pelajari maknanya lewat konteks kalimat + Flashcard SRS!",
        "formula": "Baca kalimat utuh → tentukan apakah kata yang dicari bernuansa POSITIF, NEGATIF, atau NETRAL → eliminasi opsi yang berlawanan!",
        "wrong": "Menghafal daftar kata terpisah tanpa tahu contoh kalimatnya.",
        "right": "Latih rutin 15 kartu/hari di menu '🃏 Flashcard Vocab' agar langsung nempel di memori jangka panjang.",
        "tip": "Kenali awalan/akhiran: un-/in-/im- (tidak), re- (ulang), pre- (sebelum), -less (tanpa)!"
    },
    {
        "id": "LES-VOC-02",
        "section": "vocab",
        "skills": ["Phrasal Verbs & Idioms"],
        "title": "Phrasal Verbs & Idiom Akademis",
        "simple": "Phrasal verb adalah gabungan Kata Kerja + Preposisi (seperti carry out, bring about, account for, call off, put off, phase out, stem from) yang membentuk makna baru.",
        "formula": "carry out = melaksanakan | bring about = menyebabkan | call off = membatalkan | put off = menunda | turn down = menolak | stem from = berasal dari",
        "wrong": "Mengartikan 'call off' sebagai 'menelepon keluar'.",
        "right": "'call off' = membatalkan (cancel); 'put off' = menunda (postpone).",
        "tip": "Gunakan filter 'Phrasal Verbs' di menu Flashcard Vocab untuk menghafal 40 phrasal verb terpopuler!"
    },
    {
        "id": "LES-VOC-03",
        "section": "vocab",
        "skills": ["Confusable Academic Words", "Academic Collocations"],
        "title": "Kata Mirip yang Sering Tertukar & Kolokasi Formal",
        "simple": "Banyak pasangan kata bahasa Inggris bunyinya mirip sekali tapi beda arti (affect vs effect, principal vs principle, adapt vs adopt, eminent vs imminent, infer vs imply). Di teks formal, pasangan kata kerja + benda (kolokasi) juga baku.",
        "formula": "affect (Verb: memengaruhi) vs effect (Noun: dampak) | adapt (menyesuaikan) vs adopt (mengadopsi) | conduct research | ratify a treaty | reach a consensus",
        "wrong": "Rising temperatures can [effect] coral reefs. / [make] a survey.",
        "right": "Rising temperatures can affect coral reefs. / conduct a survey.",
        "tip": "Ingat trik cepat: Affect = Action (Kata Kerja), Effect = End result (Hasil/Kata Benda)!"
    },
]


def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    data_dir = os.path.join(base_dir, "data")

    # Verify 100% coverage against all 5 question banks!
    banks = [
        ("listening", "listening.js", False),
        ("structure", "structure.js", False),
        ("written", "written.js", False),
        ("reading", "reading.js", True),
        ("vocab", "vocab.js", False),
    ]

    skill_map = {}
    for les in LESSONS:
        for sk in les["skills"]:
            skill_map[(les["section"], sk)] = les["id"]

    total_qs = 0
    covered_qs = 0
    missing_pairs = set()

    for sec, fname, is_read in banks:
        raw = open(os.path.join(data_dir, fname), encoding="utf-8").read().strip()
        data = json.loads(raw[raw.index("=") + 1 :].rstrip(";"))
        qs = data["questions"] if is_read else data
        for q in qs:
            total_qs += 1
            pair = (sec, q["skill"])
            if pair in skill_map:
                covered_qs += 1
            else:
                missing_pairs.add(pair)

    assert not missing_pairs, f"UNCOVERED SKILLS: {missing_pairs}"

    out_path = os.path.join(data_dir, "lessons.js")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("window.EPT_LESSONS = ")
        json.dump(LESSONS, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(f"[OK] Generated {len(LESSONS)} comprehensive Materi lessons -> {out_path}")
    print(f"[OK] Verified 100% Materi coverage: {covered_qs:,}/{total_qs:,} questions mapped (0 uncovered skills)!")


if __name__ == "__main__":
    main()

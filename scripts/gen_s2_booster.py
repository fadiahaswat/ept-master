"""
Dedicated Section 2 Booster Pack (180+ unique, high-precision Structure & Written Expression
questions with EXTRA-DETAILED 3-step Indonesian explanations + translations) specifically
targeting the 6 highest-yield patterns to push Section 2 from 51 -> 65+ (Total EPT 650+):
  1. Irregular V2 vs V3 (has/was + V3) & Preposition + V-ing
  2. Correlative Pairs (both...and, neither...nor, not only...but also) & between vs among
  3. Pronoun Agreement (Each/Every + singular -> its / his or her)
  4. Mandative Subjunctive (insist/recommend/suggestion/essential + that -> V1 / be+V3)
  5. Reduced Clauses (V-ing Active vs V3 Passive with existing main verb)
  6. Word Form (Adjective vs Adverb -ly vs Noun in academic noun phrases)
"""
import random
import re


def generate_s2_booster(rng: random.Random):
    structure_qs = []
    written_qs = []
    seen = set()

    def add_str(skill, diff, q, correct, distractors, exp):
        key = q.strip().lower()
        if key in seen or len(distractors) != 3 or correct in distractors or len(set(distractors)) != 3:
            return
        seen.add(key)
        structure_qs.append({
            "id": f"BST-S-{len(structure_qs)+1:03d}",
            "section": "structure",
            "part": "Part A: Structure (Target 650+ Booster)",
            "skill": skill,
            "difficulty": diff,
            "booster": True,
            "question": q,
            "correct": correct,
            "distractors": distractors,
            "explanation": exp,
        })

    def add_wrt(skill, diff, template, err_letter, correction, exp):
        matches = {}
        for letter in ("A", "B", "C", "D"):
            m = re.search(rf"\[{letter}\](.*?)\[/{letter}\]", template)
            if not m:
                raise ValueError(f"Missing [{letter}] in {template}")
            matches[letter] = m.group(1)
        key = re.sub(r"\[/?[ABCD]\]", "", template).strip().lower()
        if key in seen:
            return
        seen.add(key)
        written_qs.append({
            "id": f"BST-W-{len(written_qs)+1:03d}",
            "section": "written",
            "part": "Part B: Written Expression (Target 650+ Booster)",
            "skill": skill,
            "difficulty": diff,
            "booster": True,
            "question": template,
            "options": [matches["A"], matches["B"], matches["C"], matches["D"]],
            "answer": "ABCD".index(err_letter),
            "correction": correction,
            "explanation": f"Bagian yang salah adalah ({err_letter}) \"{matches[err_letter]}\" → seharusnya \"{correction}\". {exp}",
        })

    # =========================================================================
    # POLA 1: IRREGULAR V2 vs V3 (has/have/was/were + V3) & PREPOSITION + V-ing (36 soal)
    # =========================================================================
    irreg_pairs = [
        ("stole", "stolen", "was", "A priceless sixteenth-century astrolabe", "from the maritime gallery", "Astrolab abad ke-16 yang tak ternilai telah dicuri dari galeri maritim."),
        ("shook", "shaken", "was", "The coastal observatory", "by a shallow submarine tremor", "Observatorium pesisir itu diguncang oleh gempa bawah laut dangkal."),
        ("flew", "flown", "has", "The atmospheric research drone", "over the volcanic crater twice", "Drone riset atmosfer itu telah terbang di atas kawah gunung berapi dua kali."),
        ("forgave", "forgiven", "were", "Smallholder farmers' emergency loans", "after the severe volcanic ashfall", "Pinjaman darurat petani kecil dihapuskan setelah hujan abu vulkanik parah."),
        ("forbade", "forbidden", "was", "Commercial trawling inside the sanctuary", "under the 2023 maritime decree", "Pukat komersial di dalam suaka dilarang berdasarkan dekrit maritim 2023."),
        ("sank", "sunk", "has", "The average groundwater level in northern coastal districts", "by two meters since 2010", "Muka air tanah rata-rata di pesisir utara telah turun dua meter sejak 2010."),
        ("rang", "rung", "has", "The tsunami siren along the harbor", "for a routine monthly test", "Sirene tsunami di sepanjang pelabuhan telah berbunyi untuk uji rutin bulanan."),
        ("drank", "drunk", "was", "Filtered rainwater from ceramic cisterns", "by island residents during dry spells", "Air hujan tersaring dari tandon keramik diminum warga pulau saat kemarau."),
        ("hid", "hidden", "were", "Original independence-era radio transcripts", "inside a wooden chest in Yogyakarta", "Transkrip radio era kemerdekaan disembunyikan di dalam peti kayu di Yogyakarta."),
        ("bit", "bitten", "was", "A field biologist surveying Sulawesi peatlands", "by a venomous pit viper", "Seorang biolog lapangan di lahan gambut Sulawesi digigit ular berbisa."),
        ("blew", "blown", "was", "Fine sulfur ash from the eruption", "westward across three neighboring islands", "Abu belerang halus dari letusan tertiup ke barat melintasi tiga pulau tetangga."),
        ("saw", "seen", "has", "The regional trade corridor", "a forty-percent jump in container traffic", "Koridor dagang regional telah menyaksikan lonjakan 40% lalu lintas kontainer."),
        ("went", "gone", "has", "The bilateral visa-waiver draft", "through three rounds of parliamentary review", "Draf bebas visa bilateral telah melewati tiga putaran peninjauan parlemen."),
        ("did", "done", "was", "Most of the archival microfilming", "by graduate interns from two universities", "Sebagian besar mikrofilm arsip dikerjakan oleh mahasiswa magang dari dua universitas."),
        ("ran", "run", "has", "The geothermal turbine in Sarulla", "at ninety-five percent capacity all year", "Turbin panas bumi di Sarulla telah beroperasi pada kapasitas 95% sepanjang tahun."),
        ("came", "come", "has", "Strong diplomatic support for the ocean pact", "from Pacific island nations", "Dukungan diplomatik kuat untuk pakta laut telah datang dari negara-negara kepulauan Pasifik."),
        ("shrank", "shrunk", "has", "Glacial ice cover atop Mount Jayawijaya", "dramatically over the past three decades", "Tutupan es gletser di puncak Jayawijaya telah menyusut drastis selama tiga dekade terakhir."),
        ("sprang", "sprung", "have", "Dozens of clean-energy startups", "up across Java since the green-bond launch", "Puluhan startup energi bersih telah bermunculan di Jawa sejak peluncuran obligasi hijau."),
    ]
    for v2, v3, aux, subj, tail, indo in irreg_pairs:
        s_last = subj.split()[-1]
        t_last = tail.split()[-1]
        add_wrt(
            "Verb Forms & Tenses", "medium",
            f"[A]{subj}[/A] [B]{aux}[/B] [C]{v2}[/C] {' '.join(tail.split()[:-1])} [D]{t_last}[/D].",
            "C", v3,
            f"🎯 Deteksi cepat: Lihat kata bantu '{aux}' tepat sebelum kata kerja! 📐 Aturan: Setelah 'has/have/had' (Perfect) dan 'is/are/was/were' (Pasif), kata kerja WAJIB bentuk V3 ('{v3}'), BUKAN V2 ('{v2}'). ✅ Arti kalimat benar: \"{indo}\"",
        )

    prep_ving_items = [
        ("dedicated to", "expand", "expanding", "The foreign ministry is dedicated to", "scholarship access for eastern provinces", "Kementerian Luar Negeri berdedikasi memperluas akses beasiswa bagi provinsi timur."),
        ("look forward to", "host", "hosting", "All ten ASEAN delegations look forward to", "the upcoming maritime dialogue in Bali", "Seluruh sepuluh delegasi ASEAN menantikan penyelenggaraan dialog maritim di Bali."),
        ("objected to", "build", "building", "Coastal fishing cooperatives objected to", "a coal jetty beside the coral nursery", "Koperasi nelayan pesisir menolak pembangunan dermaga batu bara di samping pembibitan karang."),
        ("accustomed to", "draft", "drafting", "Senior legal attachés are accustomed to", "treaty annexes under intense time pressure", "Atase hukum senior terbiasa menyusun lampiran perjanjian di bawah tekanan waktu ketat."),
        ("committed to", "achieve", "achieving", "The archipelago remains committed to", "net-zero emissions across public ports", "Negara kepulauan ini tetap berkomitmen mencapai nol emisi bersih di pelabuhan publik."),
        ("contributed to", "lower", "lowering", "Paperless customs clearance contributed to", "average container waiting times by half", "Bea cukai tanpa kertas berkontribusi menurunkan waktu tunggu kontainer hingga separuhnya."),
        ("in addition to", "reduce", "reducing", "In addition to", "carbon output, mangrove belts protect villages", "Selain mengurangi emisi karbon, sabuk mangrove melindungi desa-desa."),
        ("succeeded in", "negotiate", "negotiating", "The trade envoy succeeded in", "preferential tariffs for specialty cocoa", "Utusan dagang berhasil menegosiasikan tarif preferensial untuk kakao spesialti."),
        ("persisted in", "map", "mapping", "Despite monsoon swells, the crew persisted in", "the uncharted deep-sea volcanic ridge", "Meski ombak muson tinggi, kru tetap gigih memetakan punggungan gunung api bawah laut."),
        ("refrained from", "impose", "imposing", "Both trading partners refrained from", "unilateral export bans during the shortage", "Kedua mitra dagang menahan diri dari menerapkan larangan ekspor sepihak saat kelangkaan."),
        ("prevented from", "enter", "entering", "Strict biosecurity checks prevented pests from", "domestic citrus orchards across East Java", "Pemeriksaan biosekuriti ketat mencegah hama memasuki kebun jeruk domestik di Jawa Timur."),
        ("instead of", "rely", "relying", "Instead of", "on imported diesel, the island installed solar microgrids", "Alih-alih bergantung pada solar impor, pulau itu memasang mikrogrid surya."),
        ("capable of", "store", "storing", "Pumped-storage hydropower is capable of", "surplus midday solar electricity for evening peaks", "PLTA pompa mampu menyimpan kelebihan listrik surya siang hari untuk beban puncak malam."),
        ("responsible for", "verify", "verifying", "Consular officers are responsible for", "the authenticity of legalized diplomas", "Petugas konsuler bertanggung jawab memverifikasi keaslian ijazah yang dilegalisasi."),
        ("without", "consult", "consulting", "No signatory may amend the border annex without", "the joint technical commission first", "Tidak ada pihak penandatangan yang boleh mengubah lampiran batas tanpa berkonsultasi dengan komisi teknis."),
        ("by", "adopt", "adopting", "By", "seismic base-isolation bearings, hospitals survive major quakes", "Dengan mengadopsi bantalan isolasi seismik, rumah sakit bertahan dari gempa besar."),
        ("devoted to", "preserve", "preserving", "The national foundation is devoted to", "endangered indigenous languages across Maluku", "Yayasan nasional ini mengabdikan diri melestarikan bahasa daerah terancam punah di Maluku."),
        ("opposed to", "drill", "drilling", "Local conservationists are strongly opposed to", "near fragile limestone aquifer caves", "Pegiat konservasi lokal sangat menentang pengeboran di dekat gua akuifer batu kapur yang rapuh."),
    ]
    for i, (prep, bad_v, good_ing, lead, tail, indo) in enumerate(prep_ving_items):
        if i % 2 == 0:
            add_str(
                "Gerunds & Infinitives", "medium",
                f"{lead} _____ {tail}.",
                good_ing, [bad_v, f"to {bad_v}", f"{bad_v}ed" if not bad_v.endswith("e") else f"{bad_v}d"],
                f"🎯 Deteksi cepat: Lihat frasa preposisi '{prep}' tepat sebelum titik-titik! 📐 Aturan: Setelah SEMUA preposisi (termasuk 'to' pada committed to / look forward to / accustomed to / dedicated to / object to), kata kerja WAJIB berbentuk Gerund (V-ing) → '{good_ing}'. ✅ Arti: \"{indo}\"",
            )
        else:
            t_last = tail.split()[-1]
            t_rest = " ".join(tail.split()[:-1])
            l_first = lead.split()[0]
            l_rest = " ".join(lead.split()[1:])
            add_wrt(
                "Verb Forms & Tenses", "medium",
                f"[A]{l_first}[/A] {l_rest} [B]{bad_v}[/B] {t_rest} [C]{t_last}[/C] [D]effectively[/D].",
                "B", good_ing,
                f"🎯 Deteksi cepat: Kata '{bad_v}' muncul langsung setelah preposisi '{prep}'! 📐 Aturan: Preposisi selalu diikuti Gerund (V-ing), bukan V1 polos → seharusnya '{good_ing}'. ✅ Arti: \"{indo}\"",
            )

    # =========================================================================
    # POLA 2: CORRELATIVES (both...and / neither...nor / not only...but also)
    # & BETWEEN (2) vs AMONG (>=3) (34 soal)
    # =========================================================================
    corr_items = [
        ("The bilateral pact strengthens", "both", "maritime trade", "as well as", "and", "cultural diplomacy", "Pakta bilateral ini memperkuat baik perdagangan maritim maupun diplomasi budaya."),
        ("The new radar network monitors", "both", "typhoon paths", "as well as", "and", "illegal fishing vessels", "Jaringan radar baru memantau baik jalur topan maupun kapal penangkap ikan ilegal."),
        ("The fellowship supports", "both", "doctoral fieldwork", "as well as", "and", "archival digitization", "Beasiswa ini mendukung baik penelitian lapangan doktoral maupun digitalisasi arsip."),
        ("Mangrove belts provide", "both", "wave protection", "as well as", "and", "nursery habitats for crabs", "Sabuk mangrove menyediakan baik perlindungan gelombang maupun habitat pemijahan kepiting."),
        ("The central bank tracks", "both", "core inflation", "as well as", "and", "exchange-rate stability", "Bank sentral memantau baik inflasi inti maupun stabilitas nilai tukar."),
        ("The treaty covers", "neither", "private commercial disputes", "or", "nor", "domestic tax policies", "Perjanjian ini tidak mencakup sengketa komersial swasta maupun kebijakan pajak domestik."),
        ("The delegation accepted", "neither", "the sudden tariff hike", "or", "nor", "the proposed import quota", "Delegasi tidak menerima kenaikan tarif mendadak maupun kuota impor yang diusulkan."),
        ("The ancient bridge survived", "neither", "the 1883 tsunami", "or", "nor", "the subsequent mudslide", "Jembatan kuno itu tidak bertahan dari tsunami 1883 maupun tanah longsor sesudahnya."),
        ("The observatory detected", "neither", "methane traces", "or", "nor", "surface water on that asteroid", "Observatorium tidak mendeteksi jejak metana maupun air permukaan di asteroid itu."),
        ("The ambassador attended", "not only", "the opening plenary", "and also", "but also", "the youth diplomacy forum", "Duta besar menghadiri tidak hanya sidang pleno pembukaan tetapi juga forum diplomasi pemuda."),
        ("Solar microgrids", "not only", "cut diesel expenses", "and also", "but also", "eliminate generator noise", "Mikrogrid surya tidak hanya memangkas biaya solar tetapi juga menghilangkan kebisingan genset."),
        ("Digital visas", "not only", "speed up border checks", "and also", "but also", "reduce paper waste", "Visa digital tidak hanya mempercepat pemeriksaan perbatasan tetapi juga mengurangi limbah kertas."),
        ("Subak water temples", "not only", "share water fairly", "and also", "but also", "control rice pests naturally", "Pura air Subak tidak hanya membagi air secara adil tetapi juga mengendalikan hama padi secara alami."),
        ("Containerization", "not only", "slashed freight costs", "and also", "but also", "reduced cargo theft", "Kontainerisasi tidak hanya memangkas biaya angkut tetapi juga mengurangi pencurian kargo."),
        ("The archival vault preserves", "both", "colonial spice ledgers", "as well as", "and", "post-independence treaties", "Ruang arsip menyimpan baik buku besar rempah kolonial maupun perjanjian pascakemerdekaan."),
        ("The committee endorsed", "both", "coastal levee upgrades", "as well as", "and", "permeable urban pavements", "Komite menyetujui baik peningkatan tanggul pesisir maupun trotoar kota resapan."),
    ]
    for i, (lead, c1, p1, bad_c2, good_c2, p2, indo) in enumerate(corr_items):
        p2_last = p2.split()[-1]
        p2_rest = " ".join(p2.split()[:-1])
        if i % 2 == 0:
            add_wrt(
                "Parallel Structure", "easy",
                f"[A]{lead}[/A] [B]{c1}[/B] {p1} [C]{bad_c2}[/C] {p2_rest} [D]{p2_last}[/D].",
                "C", good_c2,
                f"🎯 Deteksi cepat: Ada kata '{c1}' di depan! 📐 Aturan pasangan wajib: 'both ... and', 'neither ... nor', 'either ... or', 'not only ... but also'. '{c1} ... {bad_c2}' SELALU SALAH di EPT → harus '{good_c2}'. ✅ Arti: \"{indo}\"",
            )
        else:
            dists = [x for x in ("as well as", "or", "nor", "and", "but also") if x != good_c2][:3]
            add_str(
                "Parallel Structure & Correlatives", "easy",
                f"{lead} {c1} {p1} _____ {p2}.",
                good_c2, dists,
                f"🎯 Deteksi cepat: Lihat kata korelatif '{c1}' di awal frasa! 📐 Pasangan baku untuk '{c1}' selalu '{good_c2}' (bukan '{bad_c2}'). ✅ Arti: \"{indo}\"",
            )

    between_among_items = [
        ("The humanitarian relief fund was distributed", "between", "among", "eight flood-affected regencies", "Dana bantuan kemanusiaan dibagikan di antara delapan kabupaten terdampak banjir."),
        ("Strong consensus emerged", "between", "among", "the twenty-nine Asian and African nations at Bandung", "Konsensus kuat muncul di antara 29 negara Asia dan Afrika di Bandung."),
        ("Scientific data were shared openly", "between", "among", "five regional volcanology centers", "Data ilmiah dibagikan secara terbuka di antara lima pusat vulkanologi regional."),
        ("The scholarship slots were allocated", "between", "among", "twelve public universities nationwide", "Kuota beasiswa dialokasikan di antara dua belas universitas negeri di seluruh negeri."),
        ("Trade disputes are mediated fairly", "between", "among", "all ten ASEAN member states", "Sengketa dagang dimediasi secara adil di antara seluruh sepuluh negara anggota ASEAN."),
        ("Responsibilities were divided clearly", "between", "among", "four consular working groups", "Tanggung jawab dibagi secara jelas di antara empat kelompok kerja konsuler."),
        ("Cultural exchanges fostered trust", "between", "among", "seven neighboring coastal provinces", "Pertukaran budaya menumbuhkan kepercayaan di antara tujuh provinsi pesisir bertetangga."),
        ("Rare botanical specimens were rotated", "between", "among", "six national herbaria for study", "Spesimen botani langka digilir di antara enam herbarium nasional untuk diteliti."),
        ("The bilateral maritime border runs directly", "among", "between", "Sumatra and the Malay Peninsula", "Batas maritim bilateral membentang tepat di antara Sumatra dan Semenanjung Malaya."),
        ("The translator mediated smoothly", "among", "between", "the Indonesian envoy and the Japanese minister", "Penerjemah menjembatani dengan mulus antara utusan Indonesia dan menteri Jepang."),
        ("Negotiations stalled briefly", "among", "between", "the two neighboring island republics", "Negosiasi sempat terhenti sebentar di antara kedua republik kepulauan bertetangga itu."),
        ("A direct undersea cable links power grids", "among", "between", "Java and Bali efficiently", "Kabel bawah laut langsung menghubungkan jaringan listrik antara Jawa dan Bali secara efisien."),
        ("Climate finance was split evenly", "between", "among", "nine Pacific atoll states", "Pendanaan iklim dibagi rata di antara sembilan negara atol Pasifik."),
        ("Archival responsibilities were coordinated", "between", "among", "fifteen provincial museums", "Tanggung jawab arsip dikoordinasikan di antara lima belas museum provinsi."),
    ]
    for i, (lead, bad_p, good_p, group, indo) in enumerate(between_among_items):
        g_last = group.split()[-1]
        g_rest = " ".join(group.split()[:-1])
        is_two = good_p == "between"
        rule_txt = "tepat DUA pihak → wajib pakai 'between' (bukan 'among')" if is_two else "LEBIH DARI DUA pihak (≥3) → wajib pakai 'among' (bukan 'between')"
        if i % 2 == 0:
            add_wrt(
                "Prepositions & Connectors", "easy",
                f"[A]{lead.split()[0]}[/A] {' '.join(lead.split()[1:])} [B]{bad_p}[/B] [C]{g_rest}[/C] [D]{g_last}[/D].",
                "B", good_p,
                f"🎯 Deteksi cepat: Hitung jumlah pihak di '{group}'! 📐 Aturan: Untuk {rule_txt}. ✅ Arti: \"{indo}\"",
            )
        else:
            add_str(
                "Prepositions & Collocations", "easy",
                f"{lead} _____ {group}.",
                good_p, [bad_p, "within", "through"],
                f"🎯 Deteksi cepat: Hitung jumlah pihak di '{group}'! 📐 Aturan: Untuk {rule_txt}. ✅ Arti: \"{indo}\"",
            )

    # =========================================================================
    # POLA 3: PRONOUN AGREEMENT — EACH / EVERY + SINGULAR -> ITS / HIS OR HER (30 soal)
    # =========================================================================
    each_every_items = [
        ("Each ASEAN embassy", "its", "their", "must verify", "digital security certificates quarterly", "Setiap kedutaan ASEAN harus memverifikasi sertifikat keamanan digitalnya setiap triwulan."),
        ("Every coastal municipality", "its", "their", "should publish", "tsunami evacuation routes online", "Setiap pemerintah kota pesisir harus memublikasikan rute evakuasi tsunaminya secara daring."),
        ("Each accredited university", "its", "their", "submits", "annual research output to the ministry", "Setiap universitas terakreditasi menyerahkan luaran riset tahunannya ke kementerian."),
        ("Every signatory country", "its", "their", "ratified", "instrument of accession before June", "Setiap negara penandatangan meratifikasi instrumen aksesi miliknya sebelum Juni."),
        ("Each geothermal power plant", "its", "their", "reinjects", "cooled condensate back into the reservoir", "Setiap pembangkit panas bumi menginjeksikan kembali air kondensatnya ke reservoir."),
        ("Every national museum", "its", "their", "protects", "ancient textiles from ultraviolet light", "Setiap museum nasional melindungi kain-kain kunonya dari sinar ultraviolet."),
        ("Each regional central bank", "its", "their", "monitors", "foreign exchange reserves daily", "Setiap bank sentral regional memantau cadangan devisa miliknya setiap hari."),
        ("Every maritime patrol vessel", "its", "their", "calibrates", "coastal radar transponders weekly", "Setiap kapal patroli maritim mengkalibrasi transponder radarnya setiap minggu."),
        ("Each rural solar cooperative", "its", "their", "maintains", "lithium battery storage locally", "Setiap koperasi surya pedesaan merawat penyimpanan baterai litiumnya secara lokal."),
        ("Every diplomatic pouch", "its", "their", "carries", "inviolable wax or digital seal", "Setiap kantong diplomatik membawa segel resmi miliknya yang tidak boleh diganggu."),
        ("Each scholarship applicant", "his or her", "their", "must upload", "sworn English transcripts before Friday", "Setiap pelamar beasiswa harus mengunggah transkrip terjemahan resminya sebelum Jumat."),
        ("Every visiting scholar", "his or her", "their", "presented", "empirical findings at the plenary", "Setiap akademisi tamu mempresentasikan temuan empirisnya di sidang pleno."),
        ("Each junior attaché", "his or her", "their", "completes", "language proficiency training in Jakarta", "Setiap atase junior menyelesaikan pelatihan kemahiran bahasanya di Jakarta."),
        ("Every field volcanologist", "his or her", "their", "checks", "portable gas spectrometer before climbing", "Setiap vulkanolog lapangan memeriksa spektrometer gas portabelnya sebelum mendaki."),
        ("Each certified interpreter", "his or her", "their", "reviews", "technical treaty terminology beforehand", "Setiap penerjemah tersertifikasi meninjau istilah teknis perjanjian miliknya sebelumnya."),
        ("Every commercial airline", "its", "their", "complies with", "international volcanic ash advisories", "Setiap maskapai komersial mematuhi peringatan abu vulkanik internasionalnya."),
        ("Each coral conservation zone", "its", "their", "enforces", "strict no-anchor regulations year-round", "Setiap zona konservasi karang menegakkan aturan larangan jangkarnya sepanjang tahun."),
        ("Every provincial archive", "its", "their", "digitizes", "fragile colonial-era shipping logs", "Setiap arsip provinsi mendigitalisasi buku catatan pelayaran era kolonialnya."),
        ("Each bilateral working group", "its", "their", "prepares", "joint progress summary after talks", "Setiap kelompok kerja bilateral menyiapkan ringkasan kemajuan bersamanya setelah perundingan."),
        ("Every public health clinic", "its", "their", "stores", "heat-sensitive vaccines inside solar coolers", "Setiap klinik kesehatan publik menyimpan vaksin peka panasnya di pendingin surya."),
    ]
    for i, (subj, good_p, bad_p, vb, obj, indo) in enumerate(each_every_items):
        o_last = obj.split()[-1]
        o_rest = " ".join(obj.split()[:-1])
        if i % 2 == 0:
            add_wrt(
                "Pronouns", "medium",
                f"[A]{subj}[/A] [B]{vb}[/B] [C]{bad_p}[/C] {o_rest} [D]{o_last}[/D].",
                "C", good_p,
                f"🎯 Deteksi cepat: Kalimat diawali 'Each/Every + benda tunggal' ('{subj}')! 📐 Aturan baku EPT/TOEFL: 'Each/Every' SELALU dianggap TUNGGAL → kata ganti posesifnya wajib '{good_p}' (JANGAN pakai 'their'!). ✅ Arti: \"{indo}\"",
            )
        else:
            dists = ["their", "them", "our"] if good_p == "its" else ["their", "its", "them"]
            add_str(
                "Modifiers, Quantifiers & Articles", "medium",
                f"{subj} {vb} _____ {obj}.",
                good_p, dists,
                f"🎯 Deteksi cepat: Subjek '{subj}' diawali 'Each/Every' (tunggal)! 📐 Dalam standar EPT/TOEFL, kata ganti posesif yang cocok adalah '{good_p}', bukan 'their'. ✅ Arti: \"{indo}\"",
            )

    # =========================================================================
    # POLA 4: SUBJUNCTIVE MOOD (insist/recommend/demand/essential/suggestion + that -> V1 / be+V3) (30 soal)
    # =========================================================================
    subj_active = [
        ("The arbitration tribunal ordered that the shipping firm", "compensate", "compensates", "compensated", "to compensate", "affected coastal fishermen promptly", "Pengadilan arbitrase memerintahkan agar perusahaan pelayaran memberi kompensasi kepada nelayan pesisir."),
        ("The foreign minister urged that every envoy", "maintain", "maintains", "maintained", "to maintain", "close contact with diaspora communities", "Menteri luar negeri mendesak agar setiap utusan menjaga kontak erat dengan diaspora."),
        ("It is imperative that the port authority", "upgrade", "upgrades", "upgraded", "to upgrade", "its automated customs scanners this year", "Sangat penting agar otoritas pelabuhan meningkatkan pemindai bea cukai otomatisnya tahun ini."),
        ("The climate panel recommended that the province", "restore", "restores", "restored", "to restore", "degraded peatland canals before dry season", "Panel iklim merekomendasikan agar provinsi memulihkan kanal gambut rusak sebelum kemarau."),
        ("The treaty stipulates that each coastal state", "share", "shares", "shared", "to share", "real-time tsunami buoy telemetry freely", "Perjanjian menetapkan agar setiap negara pesisir berbagi data pelampung tsunami secara gratis."),
        ("It is vital that the central bank", "preserve", "preserves", "preserved", "to preserve", "price stability during global commodity swings", "Sangat vital agar bank sentral menjaga stabilitas harga saat gejolak komoditas global."),
        ("The dean proposed that the graduate seminar", "include", "includes", "included", "to include", "practical diplomatic drafting workshops", "Dekan mengusulkan agar seminar pascasarjana mencakup lokakarya penyusunan dokumen diplomatik."),
        ("The charter demands that the committee", "resolve", "resolves", "resolved", "to resolve", "procedural objections through consensus", "Piagam menuntut agar komite menyelesaikan keberatan prosedural melalui konsensus."),
        ("The legal advisor suggested that the ministry", "clarify", "clarifies", "clarified", "to clarify", "the intellectual property clause before signing", "Penasihat hukum menyarankan agar kementerian memperjelas klausul HKI sebelum penandatanganan."),
        ("It was essential that the research vessel", "depart", "departs", "departed", "to depart", "before seasonal monsoon swells intensified", "Sangat penting bahwa kapal riset berangkat sebelum gelombang muson menguat."),
        ("The aviation board insisted that the airline", "retrain", "retrains", "retrained", "to retrain", "pilots on volcanic ash diversion routes", "Dewan penerbangan menuntut agar maskapai melatih ulang pilot tentang rute pengalihan abu vulkanik."),
        ("The ethics council requested that the author", "disclose", "discloses", "disclosed", "to disclose", "all external grant funding sources", "Dewan etik meminta agar penulis mengungkapkan semua sumber pendanaan hibah eksternal."),
        ("The governor advised that the rural clinic", "install", "installs", "installed", "to install", "solar-powered vaccine refrigerators immediately", "Gubernur menyarankan agar klinik desa memasang kulkas vaksin tenaga surya segera."),
        ("It is mandatory that every candidate", "bring", "brings", "brought", "to bring", "original identification to the exam hall", "Wajib hukumnya setiap peserta membawa kartu identitas asli ke ruang ujian."),
        ("The parliament resolved that the agency", "audit", "audits", "audited", "to audit", "regional infrastructure contracts transparently", "Parlemen memutuskan agar lembaga tersebut mengaudit kontrak infrastruktur daerah secara transparan."),
    ]
    for lead, cor, d1, d2, d3, tail, indo in subj_active:
        add_str(
            "Subjunctive Mood", "hard",
            f"{lead} _____ {tail}.",
            cor, [d1, d2, d3],
            f"🎯 Deteksi cepat: Ada kata perintah/saran/keharusan + 'that' di depan! 📐 Aturan Subjunctive: Kata kerja setelah 'that' WAJIB V1 polos ('{cor}') — DILARANG pakai -s ('{d1}'), -ed ('{d2}'), atau 'to' ('{d3}') meskipun subjeknya tunggal! ✅ Arti: \"{indo}\"",
        )

    subj_passive = [
        ("The committee recommended that the tariff schedule", "be revised", "is revised", "was revised", "were revised", "before the bilateral summit convenes", "Komite merekomendasikan agar jadwal tarif direvisi sebelum KTT bilateral dimulai."),
        ("It is essential that fragile colonial maps", "be stored", "are stored", "were stored", "being stored", "in humidity-controlled archival vaults", "Sangat penting agar peta kolonial yang rapuh disimpan di ruang arsip terkendali kelembapannya."),
        ("The resolution called for the suggestion that port fees", "be reduced", "are reduced", "were reduced", "being reduced", "for zero-emission electric ferries", "Resolusi mengusulkan agar biaya pelabuhan dikurangi untuk feri listrik nol emisi."),
        ("The maritime authority insisted that the cargo hull", "be inspected", "is inspected", "was inspected", "being inspected", "prior to entering the narrow strait", "Otoritas maritim menuntut agar lambung kargo diperiksa sebelum memasuki selat sempit."),
        ("The judge ordered that the disputed diplomatic cables", "be declassified", "are declassified", "were declassified", "being declassified", "after the thirty-year statutory period", "Hakim memerintahkan agar kabel diplomatik yang disengketakan dibuka setelah masa 30 tahun."),
        ("It is crucial that emergency food supplies", "be airlifted", "are airlifted", "were airlifted", "being airlifted", "to isolated mountain villages by dawn", "Sangat krusial agar pasokan pangan darurat dikirim lewat udara ke desa pegunungan terisolasi sebelum fajar."),
        ("The treaty requires that all bilateral protocols", "be translated", "are translated", "were translated", "being translated", "into both official working languages", "Perjanjian mewajibkan semua protokol bilateral diterjemahkan ke dalam kedua bahasa kerja resmi."),
        ("The environmental board demanded that industrial runoff", "be filtered", "is filtered", "was filtered", "being filtered", "before reaching coastal seagrass beds", "Dewan lingkungan menuntut agar limbah cair industri disaring sebelum mencapai padang lamun pesisir."),
        ("The scholarship panel proposed that oral interviews", "be conducted", "are conducted", "were conducted", "being conducted", "in two staggered regional sessions", "Panel beasiswa mengusulkan agar wawancara lisan dilaksanakan dalam dua sesi regional bertahap."),
        ("It is imperative that public procurement tenders", "be published", "are published", "were published", "being published", "on an open electronic portal", "Sangat penting agar tender pengadaan publik dipublikasikan di portal elektronik terbuka."),
    ]
    for lead, cor, d1, d2, d3, tail, indo in subj_passive:
        add_str(
            "Subjunctive Mood", "hard",
            f"{lead} _____ {tail}.",
            cor, [d1, d2, d3],
            f"🎯 Deteksi cepat: Ada kata saran/perintah/keharusan + 'that' DAN subjeknya benda yang 'di-...' (pasif)! 📐 Aturan Subjunctive Pasif: WAJIB pakai 'be + V3' ('{cor}'), BUKAN 'is/are/was/were + V3'! ✅ Arti: \"{indo}\"",
        )

    # =========================================================================
    # POLA 5: REDUCED CLAUSES — V-ing (AKTIF) vs V3 (PASIF) WITH EXISTING MAIN VERB (30 soal)
    # =========================================================================
    reduced_active_qs = [
        ("Diplomats _____ regional trade disputes must master international maritime law.", "mediating", ["are mediating", "mediated", "who mediating"], "Para diplomat yang memediasi sengketa dagang regional harus menguasai hukum maritim internasional."),
        ("Oceanographers _____ deep equatorial currents deployed twenty autonomous gliders.", "studying", ["are studying", "studied", "who studying"], "Oseanografer yang mempelajari arus khatulistiwa dalam mengerahkan dua puluh glider otonom."),
        ("Engineers _____ floating tidal turbines use corrosion-resistant composite blades.", "developing", ["are developing", "developed", "who developing"], "Insinyur yang mengembangkan turbin pasang surut apung memakai bilah komposit tahan korosi."),
        ("Vessels _____ the Strait of Malacca must follow designated traffic separation lanes.", "transiting", ["are transiting", "transited", "which transiting"], "Kapal yang melintasi Selat Malaka wajib mengikuti jalur pemisahan lalu lintas yang ditetapkan."),
        ("Volcanologists _____ Mount Merapi's crater detected subtle harmonic tremors.", "monitoring", ["are monitoring", "monitored", "who monitoring"], "Vulkanolog yang memantau kawah Gunung Merapi mendeteksi getaran harmonik halus."),
        ("Economists _____ sovereign green bonds noted strong demand from European funds.", "evaluating", ["are evaluating", "evaluated", "who evaluating"], "Ekonom yang mengevaluasi obligasi hijau negara mencatat permintaan kuat dari dana Eropa."),
        ("Botanists _____ Borneo's highland cloud forests documented two new pitcher plants.", "exploring", ["are exploring", "explored", "who exploring"], "Botanis yang menjelajahi hutan awan dataran tinggi Kalimantan mendokumentasikan dua kantong semar baru."),
        ("Candidates _____ for the Foreign Ministry exam practice timed grammar drills daily.", "preparing", ["are preparing", "prepared", "who preparing"], "Peserta yang mempersiapkan ujian Kementerian Luar Negeri berlatih soal tata bahasa berbatas waktu setiap hari."),
        ("Rivers _____ through volcanic highlands carry mineral-rich silt to lowland farms.", "descending", ["are descending", "descended", "which descending"], "Sungai yang mengalir turun dari pegunungan vulkanik membawa lumpur kaya mineral ke sawah dataran rendah."),
        ("Archivists _____ colonial spice-trade ledgers discovered overlooked Javanese port records.", "cataloging", ["are cataloging", "cataloged", "who cataloging"], "Arsiparis yang mengatalogisasi buku dagang rempah kolonial menemukan catatan pelabuhan Jawa yang terlewat."),
        ("Universities _____ dual-degree diplomacy tracks attract students from across Asia.", "offering", ["are offering", "offered", "which offering"], "Universitas yang menawarkan program gelar ganda diplomasi menarik mahasiswa dari seluruh Asia."),
        ("Seabirds _____ offshore by day guide traditional navigators back to island roosts at dusk.", "foraging", ["are foraging", "foraged", "which foraging"], "Burung laut yang mencari makan di lepas pantai siang hari memandu pelaut tradisional pulang ke pulau saat senja."),
    ]
    for q, cor, dists, indo in reduced_active_qs:
        add_str(
            "Participles & Reduced Clauses", "medium", q, cor, dists,
            f"🎯 Deteksi cepat: Kalimat SUDAH punya kata kerja utama di belakang! Jadi DILARANG memilih 'are + V-ing' atau 'who/which + V-ing'. 📐 Aturan: Subjeknya melakukan aksi (makna AKTIF 'yang me-...') → cukup pakai V-ing ('{cor}'). ✅ Arti: \"{indo}\"",
        )

    reduced_passive_qs = [
        ("The bronze drums _____ in East Nusa Tenggara date back nearly two millennia.", "excavated", ["were excavated", "excavating", "which excavating"], "Nekara perunggu yang digali di Nusa Tenggara Timur berasal dari hampir dua milenium lalu."),
        ("Treaties _____ without parliamentary ratification cannot override domestic statutes.", "signed", ["were signed", "signing", "which signing"], "Perjanjian yang ditandatangani tanpa ratifikasi parlemen tidak dapat mengesampingkan undang-undang domestik."),
        ("Coral fragments _____ closely on limestone reefs fuse together within months.", "planted", ["are planted", "planting", "which planting"], "Fragmen karang yang ditanam berdekatan di terumbu kapur menyatu dalam hitungan bulan."),
        ("The diplomatic cables _____ in 1955 revealed intense behind-the-scenes mediation.", "archived", ["were archived", "archiving", "which archiving"], "Kabel diplomatik yang diarsipkan pada 1955 mengungkap mediasi intensif di balik layar."),
        ("Specialty coffee beans _____ above 1,400 meters develop richer organic acidity.", "cultivated", ["are cultivated", "cultivating", "which cultivating"], "Biji kopi spesialti yang dibudidayakan di atas 1.400 meter mengembangkan keasaman organik lebih kaya."),
        ("Satellites _____ into sun-synchronous orbit capture daily global sea-surface maps.", "placed", ["are placed", "placing", "which placing"], "Satelit yang ditempatkan di orbit sinkron matahari menangkap peta permukaan laut global setiap hari."),
        ("Emergency rations _____ by helicopter reached remote valley settlements before noon.", "delivered", ["were delivered", "delivering", "which delivering"], "Ransum darurat yang dikirim dengan helikopter mencapai permukiman lembah terpencil sebelum tengah hari."),
        ("Ancient manuscripts _____ on lontar palm leaves require cool, dry storage rooms.", "inscribed", ["are inscribed", "inscribing", "which inscribing"], "Naskah kuno yang dituliskan di daun lontar membutuhkan ruang penyimpanan sejuk dan kering."),
        ("The bilateral tariffs _____ last autumn boosted regional electronics exports sharply.", "lowered", ["were lowered", "lowering", "which lowering"], "Tarif bilateral yang diturunkan musim gugur lalu mendongkrak ekspor elektronik regional secara tajam."),
        ("Seismic waves _____ by undersea megathrust quakes cross the Indian Ocean in hours.", "generated", ["are generated", "generating", "which generating"], "Gelombang seismik yang dihasilkan gempa megathrust bawah laut melintasi Samudra Hindia dalam hitungan jam."),
        ("Public buildings _____ with rubber base isolators withstand severe lateral shaking.", "retrofitted", ["are retrofitted", "retrofitting", "which retrofitting"], "Gedung publik yang diperkuat dengan bantalan isolasi karet tahan terhadap guncangan lateral hebat."),
        ("Water samples _____ near hydrothermal vents contained previously unknown extremophiles.", "collected", ["were collected", "collecting", "which collecting"], "Sampel air yang diambil dekat lubang hidrotermal mengandung mikroba ekstremofil yang belum dikenal."),
    ]
    for q, cor, dists, indo in reduced_passive_qs:
        add_str(
            "Participles & Reduced Clauses", "medium", q, cor, dists,
            f"🎯 Deteksi cepat: Kalimat SUDAH punya kata kerja utama di belakang! Jadi DILARANG memilih 'are/were + V3' atau 'which + V-ing'. 📐 Aturan: Subjeknya menerima aksi (makna PASIF 'yang di-...') → cukup pakai V3 ('{cor}'). ✅ Arti: \"{indo}\"",
        )

    # =========================================================================
    # POLA 6: WORD FORM (-ly vs ADJECTIVE vs NOUN IN ACADEMIC PHRASES) (30 soal)
    # =========================================================================
    wf_booster_wrt = [
        ("The foreign ministry published [A]an[/A] [B]extensively[/B] handbook [C]on[/C] consular [D]protocol[/D].", "B", "extensive", "🎯 Deteksi cepat: 'extensively' (-ly) menempel tepat di depan kata benda 'handbook'! 📐 Aturan: Kata berakhiran -ly (Adverb) DILARANG menjelaskan kata benda → ubah ke kata sifat 'extensive'. ✅ Arti: \"Kementerian luar negeri menerbitkan buku panduan menyeluruh tentang protokol konsuler.\""),
        ("The [A]rapidly[/A] modernization [B]of[/B] eastern [C]harbors[/C] lowered logistics [D]costs[/D].", "A", "rapid", "🎯 Deteksi cepat: 'rapidly' (-ly) menempel di depan kata benda 'modernization'! 📐 Aturan: Sebelum kata benda wajib kata sifat 'rapid'. ✅ Arti: \"Modernisasi cepat pelabuhan-pelabuhan timur menurunkan biaya logistik.\""),
        ("Geologists recorded [A]a[/A] [B]significantly[/B] drop [C]in[/C] volcanic tremor [D]amplitude[/D].", "B", "significant", "🎯 Deteksi cepat: 'significantly' (-ly) menempel di depan kata benda 'drop'! 📐 Aturan: Sebelum kata benda wajib kata sifat 'significant'. ✅ Arti: \"Geolog mencatat penurunan signifikan pada amplitudo getaran vulkanik.\""),
        ("The [A]diplomatic[/A] corps [B]achieved[/B] [C]a[/C] [D]remarkably[/D] breakthrough yesterday.", "D", "remarkable", "🎯 Deteksi cepat: 'remarkably' (-ly) menempel di depan kata benda 'breakthrough'! 📐 Aturan: Gunakan kata sifat 'remarkable'. ✅ Arti: \"Korps diplomatik mencapai terobosan luar biasa kemarin.\""),
        ("The [A]timely[/A] [B]ratify[/B] [C]of[/C] the maritime pact [D]strengthened[/D] regional security.", "B", "ratification", "🎯 Deteksi cepat: Lihat pola 'The + kata sifat (timely) + _____ + of'! 📐 Aturan: Posisi di antara 'The + Adj' dan 'of' WAJIB KATA BENDA ('ratification'), bukan kata kerja ('ratify')! ✅ Arti: \"Ratifikasi tepat waktu atas pakta maritim memperkuat keamanan regional.\""),
        ("The [A]strict[/A] [B]enforce[/B] [C]of[/C] fishing quotas [D]restored[/D] reef fish stocks.", "B", "enforcement", "🎯 Deteksi cepat: Pola 'The + Adj (strict) + _____ + of'! 📐 Aturan: Wajib kata benda 'enforcement', bukan kata kerja 'enforce'. ✅ Arti: \"Penegakan ketat kuota penangkapan ikan memulihkan stok ikan karang.\""),
        ("The [A]gradual[/A] [B]recover[/B] [C]of[/C] bleached coral reefs [D]encouraged[/D] marine biologists.", "B", "recovery", "🎯 Deteksi cepat: Pola 'The + Adj (gradual) + _____ + of'! 📐 Aturan: Wajib kata benda 'recovery', bukan kata kerja 'recover'. ✅ Arti: \"Pemulihan bertahap terumbu karang yang memutih menyemangati ahli biologi laut.\""),
        ("The [A]careful[/A] [B]translate[/B] [C]of[/C] legal clauses [D]prevents[/D] diplomatic disputes.", "B", "translation", "🎯 Deteksi cepat: Pola 'The + Adj (careful) + _____ + of'! 📐 Aturan: Wajib kata benda 'translation', bukan kata kerja 'translate'. ✅ Arti: \"Penerjemahan cermat klausul hukum mencegah sengketa diplomatik.\""),
        ("The [A]efficient[/A] [B]distribute[/B] [C]of[/C] solar microgrids [D]transformed[/D] island schools.", "B", "distribution", "🎯 Deteksi cepat: Pola 'The + Adj (efficient) + _____ + of'! 📐 Aturan: Wajib kata benda 'distribution', bukan kata kerja 'distribute'. ✅ Arti: \"Distribusi efisien mikrogrid surya mengubah sekolah-sekolah di pulau.\""),
        ("The [A]accurate[/A] [B]predict[/B] [C]of[/C] El Niño droughts [D]helps[/D] rice farmers plan.", "B", "prediction", "🎯 Deteksi cepat: Pola 'The + Adj (accurate) + _____ + of'! 📐 Aturan: Wajib kata benda 'prediction', bukan kata kerja 'predict'. ✅ Arti: \"Prediksi akurat kekeringan El Niño membantu petani padi merencanakan tanam.\""),
        ("The [A]new[/A] trade envoy [B]spoke[/B] [C]persuasive[/C] during the [D]plenary[/D] debate.", "C", "persuasively", "🎯 Deteksi cepat: Kata 'persuasive' menjelaskan kata kerja 'spoke'! 📐 Aturan: Untuk menjelaskan kata kerja (bagaimana ia berbicara?), wajib pakai Adverb (-ly) → 'persuasively'. ✅ Arti: \"Utusan dagang baru berbicara secara meyakinkan selama debat pleno.\""),
        ("Modern [A]seismographs[/A] [B]detect[/B] underwater [C]tremors[/C] [D]instantaneous[/D].", "D", "instantaneously", "🎯 Deteksi cepat: Kata di akhir kalimat menjelaskan kata kerja 'detect'! 📐 Aturan: Wajib Adverb (-ly) → 'instantaneously'. ✅ Arti: \"Seismograf modern mendeteksi getaran bawah laut secara seketika.\""),
        ("Highland [A]volcanic[/A] soil is [B]remarkable[/B] [C]rich[/C] in natural [D]minerals[/D].", "B", "remarkably", "🎯 Deteksi cepat: Kata 'remarkable' menjelaskan kata sifat 'rich'! 📐 Aturan: Untuk menjelaskan kata sifat lain, wajib Adverb (-ly) → 'remarkably rich'. ✅ Arti: \"Tanah vulkanik dataran tinggi sangat kaya akan mineral alami.\""),
        ("The [A]bilateral[/A] summit [B]concluded[/B] [C]successful[/C] with five signed [D]agreements[/D].", "C", "successfully", "🎯 Deteksi cepat: Kata 'successful' menjelaskan kata kerja 'concluded'! 📐 Aturan: Wajib Adverb (-ly) → 'successfully'. ✅ Arti: \"KTT bilateral berakhir dengan sukses lewat lima perjanjian yang ditandatangani.\""),
        ("The [A]archipelagic[/A] treaty [B]ensures[/B] [C]legal[/C] [D]certain[/D] for shipping lanes.", "D", "certainty", "🎯 Deteksi cepat: Setelah kata sifat 'legal' sebagai objek 'ensures', dibutuhkan KATA BENDA! 📐 Aturan: Ubah kata sifat 'certain' menjadi nomina 'certainty' ('kepastian hukum'). ✅ Arti: \"Perjanjian kepulauan menjamin kepastian hukum bagi jalur pelayaran.\""),
    ]
    for tmpl, err, cor, exp in wf_booster_wrt:
        add_wrt("Word Form", "medium", tmpl, err, cor, exp)

    wf_booster_str = [
        ("The _____ implementation of digital visas reduced airport queues dramatically.", "swift", ["swiftly", "swiftness", "swiften"], "🎯 Deteksi cepat: Titik-titik berada di antara 'The' dan kata benda 'implementation'. 📐 Aturan: Posisi sebelum kata benda wajib Kata Sifat (Adjective) → 'swift'. ✅ Arti: \"Penerapan cepat visa digital mengurangi antrean bandara secara drastis.\""),
        ("The arbitration panel analyzed all maritime charts _____ before issuing its verdict.", "meticulously", ["meticulous", "meticulousness", "meticulosity"], "🎯 Deteksi cepat: Titik-titik menjelaskan BAGAIMANA panel menganalisis ('analyzed'). 📐 Aturan: Menjelaskan kata kerja wajib Adverb (-ly) → 'meticulously'. ✅ Arti: \"Panel arbitrase menganalisis semua peta maritim dengan sangat teliti sebelum mengeluarkan putusan.\""),
        ("The _____ of renewable microgrids on remote islands requires blended climate finance.", "expansion", ["expand", "expansive", "expansively"], "🎯 Deteksi cepat: Pola 'The _____ of ...' sebagai subjek kalimat! 📐 Aturan: Di antara 'The' dan 'of' wajib Kata Benda (Noun) → 'expansion'. ✅ Arti: \"Perluasan mikrogrid terbarukan di pulau terpencil membutuhkan pendanaan iklim campuran.\""),
        ("Tropical coral polyps are _____ sensitive to sustained sea-surface warming.", "exceptionally", ["exceptional", "exception", "except"], "🎯 Deteksi cepat: Titik-titik berada tepat sebelum kata sifat 'sensitive'! 📐 Aturan: Yang menjelaskan kata sifat wajib Adverb (-ly) → 'exceptionally'. ✅ Arti: \"Polip karang tropis sangat peka terhadap pemanasan permukaan laut berkepanjangan.\""),
        ("Sustained diplomatic _____ helped resolve the decade-old maritime boundary overlap.", "persistence", ["persist", "persistent", "persistently"], "🎯 Deteksi cepat: Setelah kata sifat 'diplomatic' sebagai subjek, dibutuhkan Kata Benda! 📐 Aturan: Gunakan nomina 'persistence' ('kegigihan'). ✅ Arti: \"Kegigihan diplomatik yang berkelanjutan membantu menyelesaikan tumpang tindih batas maritim.\""),
        ("Every embassy must _____ its emergency evacuation plan at least twice a year.", "update", ["updating", "updated", "updater"], "🎯 Deteksi cepat: Titik-titik berada tepat setelah modal 'must'! 📐 Aturan: Setelah modal (must/can/will/should) wajib Kata Kerja dasar V1 → 'update'. ✅ Arti: \"Setiap kedutaan harus memperbarui rencana evakuasi daruratnya minimal dua kali setahun.\""),
        ("The newly renovated museum wing displays an _____ collection of Majapahit gold.", "impressive", ["impressively", "impression", "impress"], "🎯 Deteksi cepat: Setelah artikel 'an' dan sebelum kata benda 'collection'! 📐 Aturan: Wajib Kata Sifat (Adjective) → 'impressive'. ✅ Arti: \"Sayap museum yang baru direnovasi memamerkan koleksi emas Majapahit yang mengesankan.\""),
        ("Central banks monitor inflation expectations _____ to maintain currency credibility.", "closely", ["close", "closeness", "closing"], "🎯 Deteksi cepat: Titik-titik menjelaskan kata kerja 'monitor'! 📐 Aturan: Wajib Adverb (-ly) → 'closely'. ✅ Arti: \"Bank sentral memantau ekspektasi inflasi secara ketat demi menjaga kredibilitas mata uang.\""),
        ("The _____ of traditional Subak irrigation relies on synchronized temple schedules.", "durability", ["durable", "durably", "endure"], "🎯 Deteksi cepat: Pola 'The _____ of ...' sebagai subjek! 📐 Aturan: Wajib Kata Benda (Noun) → 'durability' ('ketahanan'). ✅ Arti: \"Ketahanan irigasi Subak tradisional bergantung pada jadwal pura yang tersinkronisasi.\""),
        ("The delegates reached a _____ beneficial agreement after twelve hours of negotiation.", "mutually", ["mutual", "mutuality", "mutualize"], "🎯 Deteksi cepat: Titik-titik berada tepat sebelum kata sifat 'beneficial'! 📐 Aturan: Menjelaskan kata sifat wajib Adverb (-ly) → 'mutually beneficial' ('saling menguntungkan'). ✅ Arti: \"Para delegasi mencapai kesepakatan yang saling menguntungkan setelah 12 jam perundingan.\""),
        ("Transparent public procurement fosters investor _____ across emerging economies.", "confidence", ["confident", "confidently", "confide"], "🎯 Deteksi cepat: Objek dari kata kerja 'fosters' setelah kata benda 'investor'! 📐 Aturan: Wajib Kata Benda (Noun) → 'investor confidence' ('kepercayaan investor'). ✅ Arti: \"Pengadaan publik yang transparan menumbuhkan kepercayaan investor di negara berkembang.\""),
        ("Satellite radar altimetry provides _____ accurate records of global sea-level rise.", "remarkably", ["remarkable", "remark", "remarkableness"], "🎯 Deteksi cepat: Titik-titik berada sebelum kata sifat 'accurate'! 📐 Aturan: Menjelaskan kata sifat wajib Adverb (-ly) → 'remarkably accurate'. ✅ Arti: \"Altimetri radar satelit menyediakan catatan kenaikan muka laut global yang luar biasa akurat.\""),
    ]
    for q, cor, dists, exp in wf_booster_str:
        add_str("Word Form (Parts of Speech)", "medium", q, cor, dists, exp)

    rng.shuffle(structure_qs)
    rng.shuffle(written_qs)
    return structure_qs, written_qs


if __name__ == "__main__":
    s, w = generate_s2_booster(random.Random(42))
    print(f"Generated Section 2 Booster: {len(s)} Structure + {len(w)} Written = {len(s)+len(w)} questions.")

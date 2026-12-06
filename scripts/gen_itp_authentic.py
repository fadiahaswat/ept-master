"""
Official TOEFL ITP Level 1 Authentic Pack (Target 550+ -> 580+ Rescue Pack)
==========================================================================
Crafted specifically to mirror authentic ETS TOEFL ITP Level 1 difficulty,
passage length (340-420 words, 4-5 paragraphs, 10 Qs/passage), and notorious
ETS/Longman Section 2 traps:
  - 5 Full-Length Authentic ETS Reading Passages = 50 Questions (55-min Timed Drill)
  - 15 Authentic ETS Structure Questions (Q1-Q15 progressive difficulty)
  - 25 Authentic ETS Written Expression Questions (Q16-Q40 high-yield ETS traps)
"""
import random
import re


def generate_itp_authentic_pack(rng: random.Random):
    structure_qs = []
    written_qs = []
    passages = {}
    reading_qs = []

    def add_str(skill, diff, q, correct, distractors, exp):
        assert len(distractors) == 3 and correct not in distractors and len(set(distractors)) == 3
        structure_qs.append({
            "id": f"ITP-S-{len(structure_qs)+1:03d}",
            "section": "structure",
            "part": "Part A: Structure (Official ITP Level 1)",
            "skill": skill,
            "difficulty": diff,
            "booster": True,
            "itpAuthentic": True,
            "question": q,
            "correct": correct,
            "distractors": distractors,
            "explanation": exp,
        })

    def add_wrt(skill, diff, tmpl, err_letter, correction, exp):
        opts = []
        for L in "ABCD":
            m = re.search(rf"\[{L}\](.*?)\[/{L}\]", tmpl)
            assert m, f"Missing [{L}] in {tmpl}"
            opts.append(m.group(1))
        written_qs.append({
            "id": f"ITP-W-{len(written_qs)+1:03d}",
            "section": "written",
            "part": "Part B: Written Expression (Official ITP Level 1)",
            "skill": skill,
            "difficulty": diff,
            "booster": True,
            "itpAuthentic": True,
            "question": tmpl,
            "options": opts,
            "answer": "ABCD".index(err_letter),
            "correction": correction,
            "explanation": f"Bagian yang salah adalah ({err_letter}) \"{opts['ABCD'.index(err_letter)]}\" → seharusnya \"{correction}\". {exp}",
        })

    def add_passage(pid, title, topic, paragraphs, qlist):
        passages[pid] = {
            "id": pid,
            "title": title,
            "topic": topic,
            "itpAuthentic": True,
            "paragraphs": paragraphs,
        }
        for skill, diff, q_text, cor, dists, exp in qlist:
            assert len(dists) == 3 and cor not in dists and len(set(dists)) == 3, f"Bad options in {pid}: {q_text}"
            reading_qs.append({
                "id": f"ITP-R-{len(reading_qs)+1:03d}",
                "section": "reading",
                "part": "Section 3: Reading Comprehension (Official ITP Level 1)",
                "passageId": pid,
                "skill": skill,
                "difficulty": diff,
                "itpAuthentic": True,
                "question": q_text,
                "correct": cor,
                "distractors": dists,
                "explanation": exp,
            })

    # =========================================================================
    # SECTION 2 PART A: 15 AUTHENTIC ETS STRUCTURE QUESTIONS (Q1 -> Q15 CURVE)
    # =========================================================================
    str_items = [
        # Q1-Q5: Core Foundations (S+V, Prepositional Phrase, Appositive, Connectors, Passive)
        ("Sentence Structure (S+V)", "easy",
         "During the late nineteenth century, _____ rapidly transformed agricultural production across the American Midwest.",
         "mechanized harvesting equipment",
         ["that mechanized harvesting equipment", "which mechanized harvesting equipment", "it was mechanized harvesting equipment"],
         "🎯 Pola ETS #1 (Cari Subjek & Verb Utama): Verb utama sudah ada ('transformed'), jadi bagian kosong WAJIB berupa Subjek tunggal/frasa nomina murni → 'mechanized harvesting equipment'. ❌ 'that/which' bikin tidak ada klausa utama; 'it was...' bikin double verb ('was' + 'transformed')."),

        ("Appositives", "easy",
         "The bristlecone pine, _____ in the arid mountain ranges of the western United States, can live for nearly five thousand years.",
         "a gnarled tree found",
         ["is a gnarled tree found", "it is a gnarled tree", "which a gnarled tree is found"],
         "🎯 Pola ETS (Appositive di antara dua koma): Subjek ('The bristlecone pine') dan Verb utama ('can live') sudah lengkap! Maka isi di antara dua koma TIDAK BOLEH punya verb utama ('is'). Pilih frasa nomina appositive → 'a gnarled tree found'."),

        ("Subject-Verb Agreement", "medium",
         "The chemical composition of meteorites recovered from Antarctic ice sheets _____ valuable clues about the early solar system.",
         "provides",
         ["provide", "providing", "are providing"],
         "🎯 Pola ETS (Long-Distance SVA): Coret frasa preposisi 'of meteorites recovered from Antarctic ice sheets'. Subjek intinya adalah 'The chemical composition' (TUNGGAL) → wajib verb tunggal 'provides'. ❌ 'provide/are providing' untuk jamak; 'providing' bukan verb utama."),

        ("Prepositions vs Conjunctions", "medium",
         "Geysers are frequently compared to miniature volcanoes _____ both phenomena expel superheated material from beneath Earth's crust.",
         "because",
         ["despite", "because of", "in addition to"],
         "🎯 Pola ETS Klasik (Connector vs Preposition): Setelah bagian kosong ada Subjek ('both phenomena') + Verb ('expel'). Karena diikuti klausa lengkap dan menunjukkan sebab, wajib pakai konjungsi 'because'. ❌ 'despite', 'because of', dan 'in addition to' adalah preposisi (hanya diikuti frasa benda)."),

        ("Noun & Adjective Clauses", "medium",
         "Marine geologists have long debated _____ triggers the sudden collapse of underwater continental shelves.",
         "what",
         ["that", "which", "it"],
         "🎯 Pola ETS (Noun Clause sebagai Objek + Subjek sekaligus): Setelah 'debated' kita butuh konektor yang SEKALIGUS menjadi Subjek bagi verb 'triggers'. Hanya 'what' (= the thing that) yang bisa menjadi objek 'debated' sekaligus subjek 'triggers'. ❌ 'that' hanya konektor (butuh subjek lagi); 'it' tanpa konektor menyebabkan run-on."),

        # Q6-Q10: Intermediate-High ETS Patterns (Reduced Clauses, Correlatives, Double Comparatives, Modifiers)
        ("Participles & Reduced Clauses", "medium",
         "_____ in 1872, Yellowstone became the first national park established anywhere in the world.",
         "Designated",
         ["Designating", "It was designated", "To designate"],
         "🎯 Pola ETS (Reduced Adverb/Adjective Clause Pasif): Kalimat utamanya 'Yellowstone became...'. Yellowstone DITETAPKAN (makna pasif) pada 1872 → ringkasan dari '[When it was] designated in 1872' adalah V3 'Designated'. ❌ 'Designating' aktif; 'It was designated' bikin dua klausa tanpa koma+konjungsi (comma splice)."),

        ("Noun & Adjective Clauses", "medium",
         "Emily Dickinson, _____ poems were published mostly after her death, is now regarded as a major figure in American literature.",
         "whose",
         ["who", "whom", "which her"],
         "🎯 Pola ETS (Possessive Adjective Clause): 'poems' adalah milik Emily Dickinson ('her poems'). Untuk kepemilikan dalam klausa relatif wajib pakai 'whose + noun' → 'whose poems'. ❌ 'which her' tidak gramatikal; 'who/whom' tidak bisa diikuti langsung oleh nomina 'poems'."),

        ("Comparatives & Superlatives", "medium",
         "The deeper a coral reef lies below the ocean surface, _____ sunlight penetrates to sustain its symbiotic algae.",
         "the less",
         ["less", "the lesser", "so little"],
         "🎯 Pola ETS (Double Comparative): Pola 'The + comparative..., the + comparative...'. Karena bagian depan 'The deeper...' dan 'sunlight' tidak dapat dihitung (uncountable), pasangannya WAJIB 'the less'. ❌ 'less' kehilangan 'the'; 'the lesser' hanya untuk membandingkan dua benda secara atributif."),

        ("Adverb Clauses & Connectors", "medium",
         "The Mojave Desert receives _____ annual rainfall that only highly specialized plants can survive its summer heat.",
         "so little",
         ["such little", "too little", "very little"],
         "🎯 Pola ETS (So ... that vs Such ... that): Lihat kata 'that' di tengah kalimat! Untuk kata benda tak terhitung ('rainfall') dengan kuantifier 'little/much', wajib pakai 'so little + uncountable noun + that' (BUKAN 'such little'). ❌ 'too' berpasangan dengan 'to V1', bukan 'that'."),

        ("Participles & Reduced Clauses", "hard",
         "Many migrating songbirds navigate at night by observing star patterns _____ around the celestial pole.",
         "rotating",
         ["rotate", "rotated", "they rotate"],
         "🎯 Pola ETS (Reduced Adjective Clause Aktif): Sudah ada S+V utama ('Many migrating songbirds navigate'). Pola bintang itu 'yang berputar' ('which rotate') → makna AKTIF sehingga diringkas menjadi V-ing 'rotating'. ❌ 'rotate' & 'they rotate' bikin double verb tanpa konektor."),

        # Q11-Q15: Hard ETS Killers (Inversions, Not until, Conditional Inversion, Complex Noun Clause)
        ("Inversion", "hard",
         "Rarely _____ such an abrupt reversal in Pacific Ocean trade winds as that recorded during the 1997 El Nino.",
         "have meteorologists observed",
         ["meteorologists have observed", "observed meteorologists", "did meteorologists observed"],
         "🎯 Pola ETS #11-15 (Negative Inversion): Kata negatif 'Rarely' di awal kalimat WAJIB membalik urutan menjadi Auxiliary + Subject + Verb → 'have meteorologists observed'. ❌ 'meteorologists have observed' tidak dibalik; 'did ... observed' salah bentuk verb setelah 'did'."),

        ("Inversion", "hard",
         "Not until the invention of the electron microscope in the 1930s _____ able to view individual viruses directly.",
         "were scientists",
         ["scientists were", "did scientists", "that scientists were"],
         "🎯 Pola ETS (Not Until Inversion): Saat 'Not until + frasa/klausa waktu' berada di awal kalimat, inversi terjadi di KLAUSA UTAMA → 'were scientists able...'. ❌ 'did scientists' tidak cocok dengan kata sifat 'able' (harus pakai 'were'); 'that scientists were' tidak punya inversi."),

        ("Inversion", "hard",
         "Beneath the arid limestone plateau of the Yucatan Peninsula _____ an intricate network of freshwater caverns known as cenotes.",
         "lies",
         ["it lies", "lying", "which lies"],
         "🎯 Pola ETS (Place Expression Inversion): Kalimat diawali keterangan tempat ('Beneath the arid limestone plateau...'), sehingga Verb ('lies') mendahului Subjek ('an intricate network...', tunggal). ❌ 'it lies' subjek ganda; 'lying/which lies' menghilangkan verb utama."),

        ("Tenses, Conditionals & Modals", "hard",
         "_____ earlier in the nineteenth century, the transcontinental telegraph might have prevented several costly maritime delays.",
         "Had it been completed",
         ["If it completed", "It had been completed", "Were it completing"],
         "🎯 Pola ETS (Conditional Type 3 Inversion): Klausa hasil memakai 'might have prevented' (Type 3: pengandaian lampau). Tanpa 'If', bentuk pasif Type 3 dibalik menjadi 'Had + S + been + V3' → 'Had it been completed'. ❌ 'If it completed' aktif (telegraf tidak menyelesaikan dirinya sendiri)."),

        ("Sentence Structure (S+V)", "hard",
         "What distinguishes the prairie dog from most other burrowing rodents _____ the remarkable complexity of its vocal alarm system.",
         "is",
         ["are", "it is", "being"],
         "🎯 Pola ETS (Noun Clause sebagai Subjek Tunggal): Seluruh klausa 'What distinguishes the prairie dog from most other burrowing rodents' adalah SATU Subjek Tunggal! Maka verb utamanya wajib tunggal → 'is'. ❌ 'are' terkecoh kata 'rodents'; 'it is' menimbulkan subjek ganda."),
    ]
    for skill, diff, q, cor, dists, exp in str_items:
        add_str(skill, diff, q, cor, dists, exp)

    # =========================================================================
    # SECTION 2 PART B: 25 AUTHENTIC ETS WRITTEN EXPRESSION QUESTIONS (Q16-Q40)
    # =========================================================================
    wrt_items = [
        # Classic ETS/Longman Word Choice & Determiner Traps
        ("Word Choice & Redundancy", "hard",
         "[A]Almost[/A] historians agree that the [B]invention[/B] of the printing press [C]accelerated[/C] the spread of [D]scientific[/D] knowledge.",
         "A", "Most",
         "🎯 Jebakan ETS #1 (Almost vs Most): 'Almost' adalah ADVERB, TIDAK BOLEH langsung berdiri di depan nomina jamak tanpa determiner ('Almost historians' SALAH). Harus 'Most historians' atau 'Almost all historians'."),

        ("Word Choice & Redundancy", "hard",
         "[A]Alike[/A] other [B]migratory[/B] waterfowl, Canada geese rely on both [C]celestial[/C] cues and Earth's magnetic field [D]to navigate[/D].",
         "A", "Like",
         "🎯 Jebakan ETS #2 (Alike vs Like/Unlike): 'Alike' hanya boleh di posisi predikat (setelah verb, mis. 'look alike'), TIDAK BOLEH di depan frasa nomina sebagai preposisi. Sebelum 'other migratory waterfowl' wajib pakai 'Like'."),

        ("Nouns & Quantifiers", "hard",
         "While some desert lizards burrow beneath the sand [A]to escape[/A] midday heat, [B]another[/B] species [C]seek[/C] shelter inside [D]rocky[/D] crevices.",
         "B", "other",
         "🎯 Jebakan ETS #3 (Another vs Other): Lihat verb jamak 'seek' — berarti 'species' di sini bermakna JAMAK. 'Another' hanya untuk benda tunggal ('an + other'), jadi untuk jamak wajib 'other'."),

        ("Word Choice & Redundancy", "medium",
         "Before [A]entering[/A] the atmosphere, a meteoroid travels at [B]such[/B] tremendous speed that friction [C]does[/C] its outer layer [D]glow[/D] brightly.",
         "C", "makes",
         "🎯 Jebakan ETS #4 (Make vs Do): Pola kausatif 'membuat sesuatu melakukan...' adalah 'make + object + V1' ('makes its outer layer glow'), bukan 'do'."),

        ("Nouns & Quantifiers", "medium",
         "Because modern LED lamps generate [A]fewer[/A] heat than [B]traditional[/B] incandescent bulbs, they [C]consume[/C] significantly less [D]electrical[/D] energy.",
         "A", "less",
         "🎯 Jebakan ETS #5 (Fewer vs Less): 'Heat' (panas) adalah benda TAK TERHITUNG (uncountable), jadi wajib pakai 'less heat', bukan 'fewer heat' ('fewer' hanya untuk benda jamak terhitung)."),

        # Subject-Verb Agreement Traps
        ("Subject-Verb Agreement", "medium",
         "The [A]number[/A] of coastal wetlands [B]threatened[/B] by rising sea levels [C]have[/C] increased sharply [D]over[/D] the past two decades.",
         "C", "has",
         "🎯 Jebakan ETS (The number of vs A number of): 'The number of + plural noun' artinya 'Jumlahnya' (TUNGGAL) → wajib 'has', bukan 'have'."),

        ("Subject-Verb Agreement", "medium",
         "The [A]discovery[/A] of fossilized tree trunks beneath Antarctic glaciers [B]indicate[/B] that the continent [C]once[/C] supported [D]temperate[/D] forests.",
         "B", "indicates",
         "🎯 Jebakan ETS (Long-Distance SVA): Abaikan frasa preposisi 'of fossilized tree trunks beneath Antarctic glaciers'. Subjek intinya 'The discovery' (TUNGGAL) → wajib 'indicates'."),

        ("Subject-Verb Agreement", "hard",
         "Acoustic [A]physics[/A], together with [B]architectural[/B] engineering, [C]play[/C] a decisive role in [D]designing[/D] modern concert halls.",
         "C", "plays",
         "🎯 Jebakan ETS (Science Noun + Together With): 'Physics' (nama ilmu) selalu TUNGGAL, dan frasa 'together with...' TIDAK membuat subjek jadi jamak → wajib 'plays'."),

        # Parallel Structure Traps
        ("Parallel Structure", "medium",
         "Early botanical illustrators had to be [A]patient[/A] observers, [B]skilled[/B] draftsmen, and [C]possessing[/C] a thorough [D]knowledge[/D] of plant anatomy.",
         "C", "possess (atau hilangkan & ubah ke frasa nomina)",
         "🎯 Jebakan ETS (Parallel Structure): Daftar setelah 'had to be' memakai dua frasa nomina/predikat ('patient observers, skilled draftsmen'), tetapi item ketiga melompat ke participle 'possessing' yang tidak sejajar!"),

        ("Parallel Structure", "hard",
         "The newly [A]commissioned[/A] orbital telescope is capable of [B]not only[/B] mapping distant galaxies [C]and also[/C] analyzing the [D]atmospheres[/D] of exoplanets.",
         "C", "but also",
         "🎯 Jebakan ETS (Correlative Conjunction): Pasangan baku dari 'not only' WAJIB 'but also', bukan 'and also'."),

        # Word Form Traps (Most Frequent in Written Expression!)
        ("Word Form", "easy",
         "Seismographs [A]record[/A] the [B]intense[/B] and duration of [C]ground[/C] vibrations [D]produced[/D] by earthquakes.",
         "B", "intensity",
         "🎯 Jebakan ETS (Word Form): Setelah artikel 'the' dan sejajar dengan nomina 'duration', dibutuhkan NOMINA 'intensity', bukan kata sifat 'intense'."),

        ("Word Form", "medium",
         "Because [A]obsidian[/A] fractures into [B]extreme[/B] sharp edges, prehistoric peoples [C]prized[/C] it for [D]making[/D] cutting tools.",
         "B", "extremely",
         "🎯 Jebakan ETS (Adverb + Adjective): Untuk menerangkan kata sifat 'sharp', wajib pakai ADVERB 'extremely', bukan adjective 'extreme'."),

        ("Word Form", "medium",
         "Although [A]originally[/A] built as a [B]defend[/B] fortress, the citadel [C]later[/C] served as a royal [D]residence[/D].",
         "B", "defensive",
         "🎯 Jebakan ETS (Adjective sebelum Noun): Di depan nomina 'fortress' dibutuhkan kata sifat 'defensive' (atau noun modifier 'defense'), bukan kata kerja 'defend'."),

        ("Word Form", "hard",
         "The [A]bioluminescent[/A] glow of fireflies is a [B]remarkable[/B] efficient process that [C]releases[/C] almost no [D]wasted[/D] heat.",
         "B", "remarkably",
         "🎯 Jebakan ETS (Adverb menerangkan Adjective): Kata 'efficient' adalah adjective, sehingga kata sebelumnya yang menerangkannya harus ADVERB 'remarkably', bukan adjective 'remarkable'."),

        # Verb Forms, Irregular V3, Active vs Passive Participles, Subjunctive
        ("Verb Forms & Tenses", "medium",
         "By the time the [A]expedition[/A] reached the [B]interior[/B] valley, winter storms had already [C]began[/C] to block the [D]mountain[/D] passes.",
         "C", "begun",
         "🎯 Jebakan ETS (Irregular V2 vs V3): Setelah 'had' (Past Perfect) WAJIB bentuk V3 'begun', bukan V2 'began'."),

        ("Verb Forms & Tenses", "hard",
         "The [A]ancient[/A] bronze bell, which [B]was[/B] cast during the Ming dynasty, [C]weighing[/C] more than forty [D]metric[/D] tons.",
         "C", "weighs",
         "🎯 Jebakan ETS (Missing Main Verb / Participle Trap): 'which was cast...' hanyalah adjective clause! Subjek utama 'The ancient bronze bell' belum punya Verb Utama → 'weighing' salah, harus 'weighs'."),

        ("Verb Forms & Tenses", "hard",
         "Environmental agencies have [A]recommended[/A] that every coastal municipality [B]revises[/B] its [C]flood-zone[/C] maps [D]before[/D] next year.",
         "B", "revise",
         "🎯 Jebakan ETS (Mandative Subjunctive): Setelah 'recommend that + subject', kata kerja WAJIB bentuk dasar (V1 tanpa -s) → 'revise', bukan 'revises'."),

        ("Verb Forms & Tenses", "medium",
         "Many marine biologists are [A]dedicated[/A] to [B]preserve[/B] mangrove ecosystems [C]because[/C] they shelter [D]juvenile[/D] fish.",
         "B", "preserving",
         "🎯 Jebakan ETS (Preposition 'to' + V-ing): Dalam frasa 'dedicated to', kata 'to' adalah preposisi, sehingga WAJIB diikuti Gerund (V-ing) → 'preserving'."),

        # Pronouns, Prepositions, Modifiers, Comparatives, Inversion
        ("Pronouns", "medium",
         "Each of the [A]composers[/A] featured in the [B]symposium[/B] developed [C]their[/C] own [D]distinctive[/D] harmonic style.",
         "C", "his or her",
         "🎯 Jebakan ETS (Pronoun Agreement): Subjek 'Each' selalu TUNGGAL, jadi kata ganti kepemilikannya dalam standar baku TOEFL ITP harus tunggal ('his or her'), bukan 'their'."),

        ("Prepositions & Connectors", "medium",
         "[A]Despite[/A] the telescope was [B]positioned[/B] atop an arid mountain peak, [C]atmospheric[/C] turbulence still [D]blurred[/D] its images.",
         "A", "Although",
         "🎯 Jebakan ETS (Despite vs Although): Setelah bagian (A) ada klausa lengkap ('the telescope was positioned'). 'Despite' hanya boleh diikuti frasa benda, maka harus diganti konjungsi 'Although'."),

        ("Prepositions & Connectors", "medium",
         "Diplomatic [A]negotiations[/A] [B]between[/B] the five riparian nations [C]focused[/C] on equitable [D]allocation[/D] of river water.",
         "B", "among",
         "🎯 Jebakan ETS (Between vs Among): Untuk hubungan umum di antara TIGA atau lebih pihak ('five riparian nations'), TOEFL ITP menuntut 'among', bukan 'between'."),

        ("Comparatives & Articles", "medium",
         "Of the [A]two[/A] architectural [B]proposals[/B] submitted to the jury, the glass atrium was judged the [C]most[/C] [D]economical[/D].",
         "C", "more",
         "🎯 Jebakan ETS (Comparing Exactly Two Items): Jika hanya membandingkan DUA benda ('Of the two...'), WAJIB pakai Comparative ('the more economical'), BUKAN Superlative ('the most')."),

        ("Nouns & Quantifiers", "medium",
         "In 1969, geologists [A]conducted[/A] a [B]three-months[/B] survey of [C]volcanic[/C] fissures along the [D]Mid-Atlantic[/D] Ridge.",
         "B", "three-month",
         "🎯 Jebakan ETS (Hyphenated Compound Adjective): Nomina yang digabung dengan angka sebagai kata sifat berstrip sebelum benda ('a three-month survey') TIDAK BOLEH jamak (-s)!"),

        ("Word Choice & Redundancy", "hard",
         "When warm, moist air [A]raises[/A] over a [B]coastal[/B] mountain range, it cools [C]rapidly[/C] and condenses into [D]dense[/D] clouds.",
         "A", "rises",
         "🎯 Jebakan ETS (Rise vs Raise): 'Raise' adalah verb transitif (harus ada objek: mengangkat sesuatu). Udara 'naik sendiri' (intransitif) → wajib 'rises', bukan 'raises'."),

        ("Inversion", "hard",
         "Not only [A]the desert[/A] tortoise conserves water [B]internally[/B], [C]but[/C] it also remains dormant underground [D]during[/D] extreme droughts.",
         "A", "does the desert",
         "🎯 Jebakan ETS (Inversion after Not Only): Karena 'Not only' berada di awal kalimat, klausa pertama WAJIB dibalik dengan auxiliary → 'Not only does the desert tortoise conserve...'."),
    ]
    for skill, diff, tmpl, err, cor, exp in wrt_items:
        add_wrt(skill, diff, tmpl, err, cor, exp)

    # =========================================================================
    # SECTION 3: 5 FULL-LENGTH AUTHENTIC ETS READING PASSAGES (50 QUESTIONS!)
    # =========================================================================
    itp_passages = [
        # ---------------------------------------------------------------------
        # PASSAGE 1: American History & Technology — Standard Time & Railroads
        # ---------------------------------------------------------------------
        (
            "ITP-P1", "Standard Time and the North American Railroads", "American History & Technology",
            [
                "Until the final decades of the nineteenth century, timekeeping across North America was an intensely local affair. Nearly every town and city set its public clocks according to solar noon—the precise moment when the Sun reached its highest point directly overhead. Because Earth rotates eastward, solar noon occurs approximately four minutes later for every degree of longitude traveled westward. Consequently, when it was 12:00 noon in Boston, clocks in New York City read 11:48 A.M., while those in Philadelphia showed 11:44 A.M. As long as travel relied on stagecoaches and riverboats, these discrepancies caused little inconvenience.",
                "The rapid expansion of intercontinental railroads after the Civil War, however, turned this patchwork of local times into a logistical nightmare. By the 1870s, more than seventy distinct railroad time standards operated simultaneously across the United States. A passenger journeying from Maine to California had to reset a pocket watch dozens of times, and railway dispatchers struggled to coordinate opposing trains sharing a single track. Even a minor miscalculation between two towns' clocks could result in catastrophic head-on collisions.",
                "Although scientists and educators had proposed rationalizing timekeeping for years, the decisive push came from the railway industry itself. In 1870, Charles F. Dowd, a principal at a girls' seminary in New York, published a pamphlet proposing four uniform time zones across the nation, each spanning fifteen degrees of longitude—roughly one hour of Earth's rotation—and anchored to the meridian of Washington, D.C. Railroad executives initially dismissed Dowd's blueprint as impractical, yet William F. Allen, secretary of the General Time Convention, later adapted the concept by aligning the zones with the Greenwich Meridian in England.",
                "On November 18, 1883—dubbed the 'Day of Two Noons'—North American railroads simultaneously switched their timetables to the four standardized zones: Eastern, Central, Mountain, and Pacific. Most municipalities swiftly adopted the new 'railroad time' to remain synchronized with commerce and postal deliveries, though a handful of towns resisted, clinging to solar time on moral or legal grounds. Congress did not formally codify the system into federal law until the Standard Time Act of 1918, more than three decades after the railroads had effectively unified the continent's clocks."
            ],
            [
                ("Main Idea", "easy", "What is the main topic of the passage?",
                 "The transition from local solar time to standardized time zones driven by North American railroads.",
                 ["The technical construction of pocket watches in the nineteenth century.", "The political debate inside Congress over the Standard Time Act of 1918.", "The geographic differences between Boston, New York, and Philadelphia."],
                 "📌 Scan kalimat pertama tiap paragraf: P1 (waktu lokal berbasis matahari), P2 (kekacauan jadwal kereta), P3 (usulan zona waktu Dowd & Allen), P4 (penerapan 4 zona waktu oleh kereta 1883 & undang-undang 1918)."),
                ("Detail", "easy", "According to paragraph 1, why did clocks in Boston and New York show different times in the mid-nineteenth century?",
                 "Each city set its clocks based on when the Sun was directly overhead at its own longitude.",
                 ["New York refused to use mechanical clocks imported from Boston.", "Railroad companies deliberately delayed clocks in western cities.", "Stagecoach drivers changed town clocks upon arrival."],
                 "📌 Paragraf 1 menjelaskan setiap kota menyetel jam berdasarkan 'solar noon' (posisi matahari tepat di atas kepala) yang bergeser ~4 menit per derajat bujur."),
                ("Vocabulary in Context", "medium", "The word 'discrepancies' in paragraph 1 is closest in meaning to _____.",
                 "differences",
                 ["improvements", "regulations", "emergencies"],
                 "📌 Konteks P1: Jam di Boston 12:00, New York 11:48, Philadelphia 11:44 — 'these discrepancies' merujuk pada perbedaan-perbedaan waktu tersebut ('differences')."),
                ("Detail", "medium", "What serious hazard resulted from the existence of over seventy railroad time standards in the 1870s?",
                 "Trains traveling in opposite directions on a single track risked colliding.",
                 ["Passengers frequently missed steamboat connections to Europe.", "Locomotive engines overheated from running on inaccurate schedules.", "Telegraph lines collapsed under the volume of timetable messages."],
                 "📌 Paragraf 2 kalimat terakhir: kesalahan kecil antara jam dua kota dapat memicu tabrakan adu banteng ('head-on collisions') pada jalur rel tunggal."),
                ("Vocabulary in Context", "medium", "The word 'blueprint' in paragraph 3 is closest in meaning to _____.",
                 "plan",
                 ["locomotive", "complaint", "photograph"],
                 "📌 Konteks P3: Dowd menerbitkan pamflet mengusulkan 4 zona waktu; eksekutif kereta awalnya menolak 'Dowd's blueprint' (= rencana/rancangan -> 'plan')."),
                ("Detail", "medium", "How did William F. Allen modify Charles F. Dowd's original proposal?",
                 "He anchored the time zones to the Greenwich Meridian rather than Washington, D.C.",
                 ["He increased the number of North American time zones from four to seven.", "He persuaded Congress to pass federal legislation before 1883.", "He restricted standard time exclusively to freight trains."],
                 "📌 Paragraf 3: Dowd memakai meridian Washington, D.C., sedangkan Allen mengadaptasinya dengan menyelaraskan zona ke Greenwich Meridian di Inggris."),
                ("Pronoun Reference", "easy", "The word 'those' in paragraph 1 ('while those in Philadelphia showed 11:44 A.M.') refers to _____.",
                 "clocks",
                 ["minutes", "stagecoaches", "degrees of longitude"],
                 "📌 Lihat klausa tepat sebelumnya: 'clocks in New York City read 11:48 A.M., while those [clocks] in Philadelphia showed 11:44 A.M.'"),
                ("Negative Fact", "hard", "All of the following are mentioned in the passage as outcomes of November 18, 1883, EXCEPT:",
                 "Congress immediately enacted federal penalties for towns keeping solar time.",
                 ["North American railroads adopted four standardized time zones.", "Most cities voluntarily switched to railroad time for commercial reasons.", "A few towns initially refused to abandon traditional solar time."],
                 "📌 Paragraf 4 menyatakan Kongres BARU mengesahkan undang-undang pada 1918 (lebih dari 30 tahun kemudian), jadi opsi bahwa Kongres langsung menetapkan sanksi pada 1883 SALAH."),
                ("Inference", "hard", "What can be inferred from paragraph 4 about the nickname 'Day of Two Noons'?",
                 "In some eastern parts of a new time zone, clocks were turned back so that 12:00 noon occurred twice.",
                 ["The Sun appeared twice in the sky because of a solar eclipse in 1883.", "Railroad companies operated only two passenger trains per day on November 18.", "Congress held two separate votes at noon to approve the four zones."],
                 "📌 Inferensi logis ETS: Saat jam lokal dimundurkan ke waktu zona baru tepat sebelum atau sesudah tengah hari, jam 12 siang terlewati dua kali dalam satu hari."),
                ("Purpose", "medium", "Why does the author mention stagecoaches and riverboats in paragraph 1?",
                 "To emphasize that slow modes of transport were unaffected by local time variations.",
                 ["To argue that riverboats were safer than nineteenth-century trains.", "To explain how standard time zones were first invented on canals.", "To show that travel between Boston and Philadelphia took several weeks."],
                 "📌 Kalimat terakhir P1 kontras antara transportasi lambat (tidak terganggu beda waktu lokal) dengan kereta cepat di P2 (yang langsung kacau)."),
            ]
        ),

        # ---------------------------------------------------------------------
        # PASSAGE 2: Biology & Marine Science — Deep-Sea Bioluminescence
        # ---------------------------------------------------------------------
        (
            "ITP-P2", "Bioluminescence in the Deep-Sea Twilight Zone", "Marine Biology",
            [
                "Below a depth of roughly 200 meters, sunlight fades into a dim blue twilight, and beyond 1,000 meters the ocean plunges into perpetual darkness. Yet this vast midwater realm—the largest habitable space on Earth—is far from visually empty. Marine biologists estimate that more than three-quarters of all organisms living in the deep sea possess the ability to generate their own light, a biochemical phenomenon known as bioluminescence. Far from being a rare evolutionary novelty, biological light is the primary currency of communication, predation, and survival in the abyss.",
                "Bioluminescence arises from a remarkably efficient chemical reaction in which an enzyme called luciferase catalyzes the oxidation of a light-emitting molecule known as luciferin. Unlike an incandescent light bulb, which wastes over ninety percent of its energy as heat, a bioluminescent reaction converts nearly all of its chemical energy directly into visible light—hence its popular description as 'cold light.' Most deep-sea species emit light in the blue-green spectrum, between 450 and 490 nanometers, because these shorter wavelengths travel farthest through clear seawater and match the visual sensitivity of deep-sea eyes.",
                "Among the most ingenious defensive applications of bioluminescence is a strategy called counter-illumination. Viewed from below, a fish or squid swimming in the twilight zone normally casts a dark silhouette against the faint downwelling sunlight from the surface, making it an easy target for upward-looking predators. To erase this shadow, hatchetfish and certain lanternfish line their bellies with specialized light-producing organs called photophores. By continuously adjusting the brightness of these ventral lights to match the exact intensity of overhead daylight, the animal effectively vanishes from sight.",
                "Other species deploy light aggressively or as a startling decoy. The female deep-sea anglerfish dangles a glowing esca—a fleshy lure colonized by symbiotic luminescent bacteria—just in front of her jaws to entice curious prey within striking range. Meanwhile, several species of deep-sea shrimp and vampire squid, when cornered, expel clouds of luminescent mucus rather than dark ink, momentarily blinding pursuers in the pitch-black water while the prey slips away. Interestingly, a few rare dragonfish have evolved the ability to emit and detect far-red light—a wavelength invisible to almost all other marine creatures—giving them a private 'sniper scope' to illuminate unsuspecting prey without revealing their own location."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?",
                 "The biochemical mechanism and diverse ecological functions of bioluminescence in deep-sea animals.",
                 ["The evolutionary history of incandescent lighting compared with marine biology.", "Why sunlight fails to penetrate deeper than 200 meters in tropical oceans.", "How symbiotic bacteria survive without oxygen on the ocean floor."],
                 "📌 P1 (luasnya bioluminesensi di laut dalam), P2 (mekanisme kimia luciferin-luciferase), P3 (kamuflase counter-illumination), P4 (berburu, mengecoh predator, & cahaya merah dragonfish)."),
                ("Vocabulary in Context", "medium", "The word 'perpetual' in paragraph 1 is closest in meaning to _____.",
                 "continuous",
                 ["seasonal", "artificial", "partial"],
                 "📌 Konteks P1: di bawah 1.000 meter, laut masuk ke kegelapan abadi/terus-menerus ('perpetual darkness' = 'continuous')."),
                ("Detail", "easy", "Why is bioluminescence often referred to as 'cold light' in paragraph 2?",
                 "Almost all of the reaction's energy becomes visible light rather than heat.",
                 ["It occurs only in freezing polar oceans below 1,000 meters.", "The enzyme luciferase lowers the temperature of surrounding seawater.", "Deep-sea fish must hibernate before activating their photophores."],
                 "📌 Paragraf 2 membandingkannya dengan lampu pijar yang membuang >90% energi sebagai panas, sedangkan bioluminesensi mengubah hampir seluruh energi kimia menjadi cahaya tampak."),
                ("Detail", "medium", "Why do most deep-sea organisms produce blue-green light?",
                 "Blue-green wavelengths penetrate seawater farther and match deep-sea visual sensitivity.",
                 ["Blue-green pigments are the only chemicals found in marine bacteria.", "Red light causes photophores to overheat and rupture.", "Blue-green light reflects sunlight back toward the ocean surface."],
                 "📌 Paragraf 2 kalimat terakhir secara eksplisit menyebut panjang gelombang 450–490 nm menembus air laut paling jauh dan sesuai sensitivitas mata hewan laut dalam."),
                ("Vocabulary in Context", "medium", "The word 'vanishes' in paragraph 3 is closest in meaning to _____.",
                 "disappears",
                 ["accelerates", "multiplies", "freezes"],
                 "📌 Konteks P3: Dengan menyamakan kecerahan perutnya dengan cahaya dari atas, bayangan ikan hilang sehingga hewan itu lenyap dari pandangan ('disappears')."),
                ("Detail", "medium", "How does counter-illumination protect hatchetfish from predators?",
                 "Belly photophores cancel out the dark silhouette seen by predators looking upward.",
                 ["Bright flashes on the fish's back blind predators swimming above it.", "It mimics the glowing lure of a much larger anglerfish.", "It coats the fish's scales in luminous mucus that tastes bitter."],
                 "📌 Paragraf 3 menjelaskan photophores di perut ('ventral lights') menyesuaikan intensitas cahaya dari atas untuk menghapus siluet gelap saat dilihat dari bawah."),
                ("Pronoun Reference", "easy", "The word 'their' in paragraph 4 ('without revealing their own location') refers to _____.",
                 "rare dragonfish",
                 ["unsuspecting prey", "vampire squid", "symbiotic luminescent bacteria"],
                 "📌 Subjek kalimat terakhir P4 adalah 'a few rare dragonfish' yang memakai cahaya merah untuk menerangi mangsa tanpa membocorkan lokasi mereka sendiri."),
                ("Negative Fact", "hard", "According to paragraph 4, all of the following are uses of bioluminescence EXCEPT:",
                 "warming eggs inside deep-sea hydrothermal vents",
                 ["luring prey close to a predator's mouth", "releasing glowing mucus to confuse attackers", "illuminating prey with a wavelength invisible to other species"],
                 "📌 P4 menyebut umpan anglerfish, lendir bercahaya udang/cumi vampir, dan cahaya merah dragonfish — TIDAK pernah menyebut penghangatan telur."),
                ("Inference", "hard", "What can be inferred about dark ink as a defense mechanism in the pitch-black abyss?",
                 "It would be ineffective because predators cannot see a dark cloud in total darkness.",
                 ["Deep-sea squid produce twice as much dark ink as shallow-water squid.", "Dark ink dissolves instantly under high deep-sea water pressure.", "Predators in the abyss are attracted to the chemical odor of dark ink."],
                 "📌 P4 menyebut udang & cumi vampir menyemprotkan lendir BERCAHAYA 'rather than dark ink' di air gelap gulita — menyiratkan tinta hitam tidak berguna di kegelapan total."),
                ("Purpose", "medium", "Why does the author compare the dragonfish's far-red light to a 'sniper scope'?",
                 "To emphasize that the fish can spot prey secretly without being detected itself.",
                 ["To suggest that dragonfish hunt exclusively from a distance of several kilometers.", "To argue that deep-sea fish evolved military-grade optical lenses.", "To show that red light travels farther through seawater than blue light."],
                 "📌 Analogi 'sniper scope' menegaskan keunggulan sepihak: dragonfish bisa melihat mangsa diam-diam karena makhluk lain buta terhadap panjang gelombang merah jauh."),
            ]
        ),

        # ---------------------------------------------------------------------
        # PASSAGE 3: American Architecture — The Chicago School & Skyscrapers
        # ---------------------------------------------------------------------
        (
            "ITP-P3", "The Chicago School and the Birth of the Modern Skyscraper", "Art & Architecture",
            [
                "Prior to the late nineteenth century, the height of commercial buildings was strictly constrained by the physics of masonry construction. In traditional load-bearing structures, exterior brick or stone walls carried the entire weight of the floors and roof above them. The taller a building rose, the thicker its lower walls had to become to avoid buckling under compression. Sixteen-story Monadnock Building in Chicago, completed in 1891, demonstrated the absurd limits of this method: its ground-floor masonry walls measured an astonishing six feet thick, leaving cramped interiors and tiny, deeply recessed windows.",
                "A convergence of historical disaster and industrial innovation soon shattered this vertical barrier. In October 1871, the Great Chicago Fire incinerated more than three square miles of the city's downtown, creating both an urgent demand for fireproof office space and soaring real-estate prices in the central business district. Because land was scarce and expensive, developers could maximize revenue only by building upward. Two technological breakthroughs made this ambition feasible: the mass production of affordable structural steel via the Bessemer process, and Elisha Otis's safety elevator, which eliminated the fear of plummeting cabs.",
                "In 1885, engineer-architect William Le Baron Jenney unveiled the ten-story Home Insurance Building in Chicago, widely hailed as the world's first true skyscraper. Instead of relying on massive stone walls for support, Jenney erected an internal riveted skeleton of iron and steel beams that bore the entire structural load. Exterior masonry was reduced to a lightweight 'curtain wall' hung upon the metal frame solely to keep out wind and rain. Liberated from structural duty, facades could now open up into expansive grids of plate-glass windows—later dubbed 'Chicago windows'—that flooded office floors with natural light.",
                "A generation of pioneering architects known collectively as the Chicago School, led by Louis Sullivan and Dankmar Adler, sought an authentic aesthetic language for this unprecedented building type. Rejecting the European habit of disguising steel towers beneath ornate classical columns or Gothic spires, Sullivan famously declared that 'form ever follows function.' In landmark designs such as the Wainwright Building in St. Louis and the Carson Pirie Scott store in Chicago, Sullivan celebrated the skyscraper's soaring verticality through unbroken piers, honest expression of the interior grid, and lush botanical terra-cotta ornament reserved strictly for entryways and cornices."
            ],
            [
                ("Main Idea", "easy", "What is the passage mainly about?",
                 "The technological, economic, and aesthetic factors that gave rise to the steel-frame skyscraper in Chicago.",
                 ["How Elisha Otis designed the first hydraulic elevator in New York.", "Why the Great Chicago Fire of 1871 spread so rapidly across wooden neighborhoods.", "The biography of Louis Sullivan's early architectural training in Europe."],
                 "📌 P1 (batas dinding batu), P2 (Kebakaran Chicago 1871 + baja Bessemer + lift Otis), P3 (rangka baja Home Insurance Building), P4 (estetika Chicago School & Louis Sullivan)."),
                ("Detail", "easy", "Why does the author mention the Monadnock Building in paragraph 1?",
                 "To illustrate the practical limitations of tall load-bearing masonry walls.",
                 ["To identify the world's first steel-skeleton skyscraper.", "To praise the spaciousness of nineteenth-century stone offices.", "To show that brick walls resisted the Great Chicago Fire better than steel."],
                 "📌 P1 menyebut Monadnock Building (16 lantai, dinding dasar setebal 6 kaki!) sebagai bukti batas ekstrem konstruksi dinding pemikul beban tradisional."),
                ("Vocabulary in Context", "medium", "The word 'incinerated' in paragraph 2 is closest in meaning to _____.",
                 "burned completely",
                 ["flooded", "redesigned", "surrounded"],
                 "📌 Konteks P2: 'the Great Chicago Fire incinerated more than three square miles' → memusnahkan dengan api / membakar habis ('burned completely')."),
                ("Detail", "medium", "According to paragraph 2, why were Chicago developers eager to construct taller buildings after 1871?",
                 "High downtown land prices meant building upward was the best way to increase profits.",
                 ["City ordinances banned buildings shorter than ten stories.", "Steel manufacturers offered free beams to downtown developers.", "Tenants preferred working above the reach of river fog."],
                 "📌 P2: 'Because land was scarce and expensive, developers could maximize revenue only by building upward.'"),
                ("Detail", "medium", "What was the key structural innovation of William Le Baron Jenney's Home Insurance Building?",
                 "An internal metal skeleton supported the building's weight instead of thick exterior walls.",
                 ["It used reinforced concrete foundations sixty feet deep.", "It eliminated all windows on the first three stories for fire safety.", "It was constructed entirely without iron rivets or masonry."],
                 "📌 P3 menjelaskan Jenney membangun kerangka internal besi-baja yang memikul seluruh beban, sementara dinding luar hanya menjadi 'curtain wall' ringan."),
                ("Vocabulary in Context", "medium", "The word 'ornate' in paragraph 4 is closest in meaning to _____.",
                 "elaborately decorated",
                 ["structurally unstable", "inexpensively built", "historically accurate"],
                 "📌 Konteks P4: menolak kebiasaan Eropa menyamarkan menara baja di balik pilar klasik yang 'ornate' (berhiasan rumit/mewah) → 'elaborately decorated'."),
                ("Pronoun Reference", "easy", "The word 'this' in paragraph 1 ('demonstrated the absurd limits of this method') refers to _____.",
                 "load-bearing masonry construction",
                 ["the Bessemer steel process", "flooding office floors with natural light", "recessing ground-floor windows"],
                 "📌 P1 membahas 'traditional load-bearing structures' (masonry construction), yang kemudian dirujuk sebagai 'this method'."),
                ("Negative Fact", "hard", "Which of the following is NOT attributed to the Chicago School or Louis Sullivan in paragraph 4?",
                 "Covering steel frames with traditional Gothic spires and classical columns.",
                 ["Expressing a building's vertical height honestly through unbroken piers.", "Formulating the design principle that 'form ever follows function.'", "Placing botanical terra-cotta ornament around entrances and cornices."],
                 "📌 P4 justru menyatakan Sullivan MENOLAK ('Rejecting') kebiasaan Eropa menutupi baja dengan pilar klasik atau menara Gotik!"),
                ("Inference", "hard", "What can be inferred about 'Chicago windows' mentioned in paragraph 3?",
                 "They could be much larger than earlier office windows because the facade no longer held up the building.",
                 ["They were invented before the Great Chicago Fire to prevent smoke inhalation.", "They were made of opaque terra-cotta rather than glass.", "They made skyscrapers heavier than traditional brick structures."],
                 "📌 P3: 'Liberated from structural duty, facades could now open up into expansive grids of plate-glass windows' — ukuran jendela membesar karena dinding tak lagi menopang beban."),
                ("Organization", "hard", "The paragraph following this passage would most likely discuss _____.",
                 "how the principles of the Chicago School influenced twentieth-century modernist architecture worldwide.",
                 ["the chemical composition of clay used in nineteenth-century brickyards.", "early safety regulations for steamboats on Lake Michigan.", "why masonry construction returned as the dominant method for skyscrapers after 1920."],
                 "📌 Pola ETS 'Following Paragraph': P4 menutup dengan warisan estetika Chicago School & Louis Sullivan → kelanjutan paling logis adalah pengaruhnya pada arsitektur modernis abad ke-20."),
            ]
        ),

        # ---------------------------------------------------------------------
        # PASSAGE 4: Geology — Glacial Erratics and the Ice Age Theory
        # ---------------------------------------------------------------------
        (
            "ITP-P4", "Glacial Erratics and the Discovery of the Ice Age", "Geology & Earth Science",
            [
                "Scattered across the rolling pastures of northern Europe and the meadows of New England lie thousands of colossal boulders—some as large as houses—whose mineral composition bears no resemblance to the bedrock directly beneath them. Geologists call these displaced stones 'glacial erratics,' from the Latin verb errare, meaning 'to wander.' For centuries, naturalists puzzled over what force could possibly have hoisted multi-ton slabs of granite from distant mountain ranges and deposited them gently upon foreign plains hundreds of kilometers away.",
                "Throughout the eighteenth and early nineteenth centuries, the prevailing explanation was the 'diluvial theory,' which attributed the wandering boulders to a catastrophic global flood. Later, the influential British geologist Charles Lyell proposed a modified hypothesis: perhaps ancient icebergs, drifting across a submerged prehistoric sea, had carried rocky debris and dropped it onto the seafloor as they melted. Although Lyell's iceberg-drift model accounted for the boulders' distant origins, it struggled to explain another pervasive clue—parallel scratches, or striations, carved uniformly across vast expanses of exposed bedrock.",
                "A radical alternative emerged in 1837 when Swiss naturalist Louis Agassiz addressed the Helvetic Society of Natural Sciences. Drawing on field observations by Swiss mountaineers and fellow geologists in the Alps, Agassiz proposed that Earth had experienced a 'Great Ice Age' during which continental ice sheets thousands of meters thick engulfed much of the Northern Hemisphere. Like colossal conveyor belts of frozen water, these advancing glaciers plucked boulders from mountain flanks, ground the underlying bedrock into polished grooves, and left behind ridges of unsorted rubble called moraines when the climate finally warmed and the ice retreated.",
                "Agassiz's hypothesis initially provoked fierce skepticism from established geologists, including Lyell himself, who viewed the notion of a frozen Europe as melodramatic and unsupported. Undeterred, Agassiz traveled to Scotland and North America in the 1840s, systematically documenting the exact same glacial striations, U-shaped valleys, and erratic boulders far from any existing alpine glacier. Faced with mounting physical evidence, the scientific consensus gradually shifted. Today, glacial theory stands as a cornerstone of Earth science, expanded in the twentieth century by Serbian mathematician Milutin Milankovitch, who demonstrated that rhythmic variations in Earth's orbit and axial tilt drive the recurring advance and retreat of continental ice ages."
            ],
            [
                ("Main Idea", "easy", "What is the main purpose of the passage?",
                 "To trace how geologists uncovered the true origin of erratic boulders and established the Ice Age theory.",
                 ["To compare the mineral composition of European granite with New England limestone.", "To argue that Charles Lyell's iceberg theory remains superior to Agassiz's model.", "To explain how Milutin Milankovitch calculated the exact age of the Alps."],
                 "📌 P1 (misteri glacial erratics), P2 (teori banjir & gunung es Lyell), P3 (teori Zaman Es Louis Agassiz 1837), P4 (skeptisisme awal hingga penerimaan & perluasan oleh Milankovitch)."),
                ("Detail", "easy", "Why did geologists name the displaced boulders 'erratics'?",
                 "Because they appeared to have wandered far from the bedrock where they originated.",
                 ["Because their shapes changed unpredictably during winter storms.", "Because early farmers moved them erratically while plowing fields.", "Because they contained unstable volcanic minerals."],
                 "📌 P1: mineral batu tidak cocok dengan batuan dasar di bawahnya, dinamai dari bahasa Latin 'errare' = mengembara ('to wander')."),
                ("Vocabulary in Context", "medium", "The word 'prevailing' in paragraph 2 is closest in meaning to _____.",
                 "dominant",
                 ["forgotten", "experimental", "controversial"],
                 "📌 Konteks P2: 'the prevailing explanation was the diluvial theory' → penjelasan yang paling umum/dominan diterima saat itu ('dominant')."),
                ("Detail", "medium", "What weakness undermined Charles Lyell's drifting-iceberg hypothesis?",
                 "It could not convincingly explain the uniform parallel scratches carved into bedrock.",
                 ["It failed to explain how boulders could move more than a few meters.", "It relied on evidence found exclusively in Switzerland.", "It contradicted the existence of ancient marine fossils."],
                 "📌 P2 kalimat terakhir: model gunung es Lyell kesulitan menjelaskan goresan sejajar seragam ('striations') pada batuan dasar yang luas."),
                ("Vocabulary in Context", "medium", "The word 'engulfed' in paragraph 3 is closest in meaning to _____.",
                 "covered completely",
                 ["melted rapidly", "bypassed", "divided"],
                 "📌 Konteks P3: lapisan es benua setebal ribuan meter menyelimuti/menutupi sebagian besar Belahan Bumi Utara ('covered completely')."),
                ("Detail", "medium", "According to paragraph 3, what are 'moraines'?",
                 "Ridges of unsorted rocky debris left behind when glaciers melted and retreated.",
                 ["Deep parallel grooves scratched into mountain granite.", "Submerged seafloors formed during prehistoric floods.", "Alpine peaks carved by wind erosion."],
                 "📌 P3 kalimat terakhir mendefinisikan langsung: 'ridges of unsorted rubble called moraines when the climate finally warmed and the ice retreated.'"),
                ("Pronoun Reference", "easy", "The word 'it' in paragraph 2 ('dropped it onto the seafloor as they melted') refers to _____.",
                 "rocky debris",
                 ["a prehistoric sea", "the diluvial theory", "exposed bedrock"],
                 "📌 Lihat klausa sebelumnya: 'had carried rocky debris and dropped it [rocky debris] onto the seafloor'."),
                ("Detail", "medium", "How did Louis Agassiz eventually overcome the skepticism of his peers?",
                 "By documenting identical glacial landforms in Scotland and North America far from modern glaciers.",
                 ["By publishing mathematical equations describing Earth's orbital tilt.", "By recreating miniature icebergs in a laboratory tank in London.", "By proving that the Alps had once been submerged beneath the Atlantic Ocean."],
                 "📌 P4: Agassiz pergi ke Skotlandia dan Amerika Utara di era 1840-an untuk mendokumentasikan bukti gletser yang sama jauh dari gletser Alpen."),
                ("Negative Fact", "hard", "Which of the following is NOT mentioned in the passage as physical evidence of past continental glaciers?",
                 "fossilized tropical plants embedded inside granite boulders",
                 ["parallel striations carved into bedrock", "U-shaped valleys", "displaced boulders differing from local bedrock"],
                 "📌 Teks menyebut erratics (P1), striations (P2/P4), moraines (P3), dan U-shaped valleys (P4) — TIDAK pernah menyebut fosil tumbuhan tropis di dalam granit."),
                ("Inference", "hard", "What can be inferred about the contribution of Milutin Milankovitch mentioned in paragraph 4?",
                 "He provided the astronomical mechanism explaining why ice ages occur in repeated cycles.",
                 ["He collaborated directly with Louis Agassiz during the 1840s.", "He disproved the existence of glacial striations in northern Europe.", "He showed that ice ages happen only once in a planet's history."],
                 "📌 P4: Milankovitch (abad ke-20) menunjukkan variasi ritmis orbit & kemiringan sumbu Bumi memicu maju-mundurnya zaman es secara berulang."),
            ]
        ),

        # ---------------------------------------------------------------------
        # PASSAGE 5: Anthropology & Art — Pueblo Pottery of the American Southwest
        # ---------------------------------------------------------------------
        (
            "ITP-P5", "Pueblo Pottery of the American Southwest", "Anthropology & Native American Art",
            [
                "For more than fifteen centuries, the indigenous Pueblo peoples of the American Southwest have crafted earthenware pottery celebrated for its thin walls, geometric precision, and remarkable durability. Unlike potters in ancient Mesopotamia or East Asia, Pueblo artisans never adopted the mechanical potter's wheel. Instead, they perfected the 'coil-and-scrape' method: rolling moistened clay—tempered with crushed volcanic ash or ground potsherds to prevent cracking—into long ropes, stacking them spirally upward, and patiently smoothing the interior and exterior walls with shaped pieces of dried gourd.",
                "Before firing, vessels were coated with a fine liquid clay known as slip and burnished vigorously with smooth river pebbles until the surface gleamed. Decoration relied on two distinct types of natural pigments applied with brushes fashioned from chewed yucca leaves. Mineral paints, derived primarily from iron-rich ores, produced crisp red, orange, and dark brown designs, whereas carbon-based organic paints, boiled down from native plants such as the Rocky Mountain beeweed, yielded velvety blacks that soaked deeply into the clay pores. Remarkably, Pueblo potters achieved vivid contrasts without ever applying glass-based glazes.",
                "Firing took place outdoors in open pits fueled by dried animal dung and juniper bark rather than inside enclosed kilns. By carefully controlling airflow during the blaze, potters determined the vessel's final color. An oxygen-rich fire oxidized iron minerals in the clay, yielding warm buff, cream, or terracotta hues. Conversely, if the potter smothered the fire at its peak with powdered manure to cut off oxygen—a process known as reduction firing—free carbon penetrated the porous clay and transformed the entire vessel into a lustrous jet-black surface.",
                "Although the arrival of inexpensive metal cookware via nineteenth-century railroads initially threatened traditional pottery making, a dramatic artistic revival began in the 1910s at San Ildefonso Pueblo in New Mexico. Inspired by ancient blackware shards excavated at nearby archaeological sites, master potter María Martínez and her husband Julian experimented until they mastered a stunning 'black-on-black' technique that juxtaposed matte painted motifs against mirror-polished black backgrounds. Far from vanishing as a utilitarian craft, Pueblo pottery evolved into an internationally acclaimed fine-art tradition that continues to sustain indigenous communities today."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?",
                 "The traditional techniques, firing methods, and modern artistic revival of Southwestern Pueblo pottery.",
                 ["Why railroads destroyed indigenous trade networks across New Mexico.", "A comparison of ancient Mesopotamian potter's wheels with East Asian kilns.", "The botanical properties of yucca leaves and Rocky Mountain beeweed."],
                 "📌 P1 (teknik coil-and-scrape), P2 (slip, burnishing & pigmen mineral/organik), P3 (pembakaran oksidasi vs reduksi), P4 (kebangkitan black-on-black oleh María Martínez)."),
                ("Detail", "easy", "According to paragraph 1, why did Pueblo potters mix crushed volcanic ash or ground potsherds into their clay?",
                 "To keep the pottery from cracking.",
                 ["To make the clay spin faster on a potter's wheel.", "To give the surface a mirror-like black shine.", "To replace the need for gourd scraping tools."],
                 "📌 P1: 'tempered with crushed volcanic ash or ground potsherds to prevent cracking'."),
                ("Vocabulary in Context", "medium", "The word 'burnished' in paragraph 2 is closest in meaning to _____.",
                 "polished",
                 ["carved", "heated", "soaked"],
                 "📌 Konteks P2: digosok kuat dengan kerikil sungai halus sampai permukaannya berkilau ('until the surface gleamed') → 'polished'."),
                ("Detail", "medium", "How did Pueblo artisans make the brushes used to paint their vessels?",
                 "By chewing the ends of yucca leaves.",
                 ["By tying horsehair onto juniper twigs.", "By sharpening small river pebbles.", "By weaving dried gourd fibers together."],
                 "📌 P2: 'applied with brushes fashioned from chewed yucca leaves'."),
                ("Detail", "medium", "What happens when a Pueblo potter smothers an outdoor firing pit with powdered manure?",
                 "Cutting off oxygen causes carbon to turn the clay surface jet-black.",
                 ["The iron minerals oxidize and turn the pot bright orange.", "The sudden drop in temperature shatters the vessel.", "The plant paints evaporate and leave a clear glass glaze."],
                 "📌 P3: menutup api dengan kotoran bubuk memutus oksigen (reduction firing) sehingga karbon bebas meresap dan mengubah wadah jadi hitam berkilau ('lustrous jet-black')."),
                ("Vocabulary in Context", "medium", "The word 'juxtaposed' in paragraph 4 is closest in meaning to _____.",
                 "placed side by side for contrast",
                 ["melted permanently together", "hidden beneath", "copied inaccurately"],
                 "📌 Konteks P4: teknik black-on-black menyandingkan motif cat kusam ('matte') bersebelahan dengan latar hitam mengilap seperti cermin → 'placed side by side for contrast'."),
                ("Pronoun Reference", "easy", "The word 'them' in paragraph 1 ('stacking them spirally upward') refers to _____.",
                 "long ropes of clay",
                 ["shaped pieces of dried gourd", "ancient Mesopotamian potters", "volcanic ash particles"],
                 "📌 P1: 'rolling moistened clay... into long ropes, stacking them [long ropes] spirally upward'."),
                ("Negative Fact", "hard", "According to the passage, Pueblo potters used all of the following EXCEPT:",
                 "enclosed brick kilns and glass-based glazes",
                 ["dried gourd scrapers to smooth vessel walls", "organic black paint boiled from native plants", "outdoor pit fires fueled by dried dung and juniper bark"],
                 "📌 P2 menegaskan 'without ever applying glass-based glazes', dan P3 menegaskan 'rather than inside enclosed kilns'!"),
                ("Inference", "hard", "What can be inferred from paragraph 4 about Pueblo pottery prior to the 1910s?",
                 "Its primary role had been practical household use before shifting toward fine art.",
                 ["María Martínez was the first Pueblo artist to use clay from New Mexico.", "Archaeologists banned Pueblo residents from visiting ancient ruins.", "Black pottery had never existed anywhere in the Southwest before 1910."],
                 "📌 P4 menyebut kedatangan peralatan masak logam sempat mengancamnya, dan kalimat terakhir menyebut 'Far from vanishing as a utilitarian craft, Pueblo pottery evolved into an internationally acclaimed fine-art tradition'."),
                ("Organization", "hard", "Where in the passage does the author explain the chemical reason behind the color difference between terracotta and black pottery?",
                 "Paragraph 3",
                 ["Paragraph 1", "Paragraph 2", "Paragraph 4"],
                 "📌 Tipe soal khas ETS ('Where in the passage...'): Proses oksidasi (oksigen cukup → terracotta/buff) vs reduksi (tanpa oksigen → karbon hitam) dijelaskan lengkap di Paragraf 3."),
            ]
        ),
    ]

    for pid, title, topic, paras, qlist in itp_passages:
        add_passage(pid, title, topic, paras, qlist)

    return structure_qs, written_qs, passages, reading_qs

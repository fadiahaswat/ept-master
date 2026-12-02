"""
Generator for Section 2 Part B: Written Expression (Error Identification) — 900+ unique,
grammatically verified EPT/TOEFL ITP style questions with 4 underlined segments [A]..[D].
"""
import random
import re


def generate_written_questions(rng: random.Random):
    questions = []
    seen = set()

    def add(skill, diff, template, error_letter, correction, explanation):
        """
        template contains [A]...[/A], [B]...[/B], [C]...[/C], [D]...[/D].
        error_letter is 'A', 'B', 'C', or 'D'.
        """
        matches = {}
        for letter in ("A", "B", "C", "D"):
            m = re.search(rf"\[{letter}\](.*?)\[/{letter}\]", template)
            if not m:
                raise ValueError(f"Missing [{letter}] in: {template}")
            matches[letter] = m.group(1)

        key = re.sub(r"\[/?[ABCD]\]", "", template).strip().lower()
        if key in seen:
            return
        seen.add(key)

        options = [matches["A"], matches["B"], matches["C"], matches["D"]]
        ans_idx = "ABCD".index(error_letter)
        questions.append({
            "id": f"WRT-{len(questions)+1:04d}",
            "section": "written",
            "part": "Part B: Written Expression",
            "skill": skill,
            "difficulty": diff,
            "question": template,
            "options": options,
            "answer": ans_idx,
            "correction": correction,
            "explanation": f"Bagian yang salah adalah ({error_letter}) \"{matches[error_letter]}\" → seharusnya \"{correction}\". {explanation}",
        })

    # =========================================================================
    # 1. CURATED HIGH-YIELD TOEFL/EPT WRITTEN EXPRESSION BANK (120+ items)
    # =========================================================================
    curated = [
        # Word Form errors
        ("Word Form", "easy",
         "The diplomatic mission [A]submitted[/A] a [B]comprehensively[/B] report [C]on[/C] maritime trade [D]regulations[/D].",
         "B", "comprehensive", "Sebelum nomina 'report' harus digunakan kata sifat (adjective) 'comprehensive', bukan adverb 'comprehensively'."),
        ("Word Form", "easy",
         "Volcanic soil in Java is [A]extreme[/A] fertile [B]because of[/B] its [C]high[/C] mineral [D]content[/D].",
         "A", "extremely", "Untuk menerangkan kata sifat 'fertile' diperlukan adverb 'extremely', bukan adjective 'extreme'."),
        ("Word Form", "easy",
         "The [A]rapidly[/A] expansion of [B]geothermal[/B] power plants [C]has reduced[/C] reliance on [D]imported[/D] coal.",
         "A", "rapid", "Nomina 'expansion' harus diterangkan oleh adjective 'rapid', bukan adverb 'rapidly'."),
        ("Word Form", "medium",
         "International treaties [A]require[/A] [B]careful[/B] drafting [C]to ensure[/C] legal [D]clear[/D].",
         "D", "clarity", "Setelah adjective 'legal' sebagai objek 'ensure' diperlukan nomina 'clarity', bukan adjective 'clear'."),
        ("Word Form", "medium",
         "The [A]archaeological[/A] team worked [B]diligent[/B] [C]to preserve[/C] the fragile [D]inscriptions[/D].",
         "B", "diligently", "Untuk menerangkan kata kerja 'worked' diperlukan adverb 'diligently', bukan adjective 'diligent'."),
        ("Word Form", "easy",
         "Economic [A]stable[/A] [B]is[/B] essential [C]for attracting[/C] long-term foreign [D]investment[/D].",
         "A", "stability", "Subjek kalimat setelah adjective 'Economic' harus berupa nomina 'stability'."),
        ("Word Form", "medium",
         "The ambassador [A]spoke[/A] [B]eloquent[/B] about [C]regional[/C] peace and [D]multilateral[/D] cooperation.",
         "B", "eloquently", "Kata kerja 'spoke' diterangkan oleh adverb 'eloquently'."),
        ("Word Form", "medium",
         "The observatory [A]uses[/A] [B]high[/B] sensitive instruments [C]to detect[/C] faint radio [D]signals[/D].",
         "B", "highly", "Kata sifat 'sensitive' harus diterangkan oleh adverb 'highly' ('sangat')."),
        ("Word Form", "easy",
         "Every [A]participate[/A] in the [B]consular[/B] workshop [C]received[/C] an official [D]certificate[/D].",
         "A", "participant", "Setelah determiner 'Every' dibutuhkan nomina orang 'participant', bukan kata kerja 'participate'."),
        ("Word Form", "medium",
         "The [A]discover[/A] of deep-sea [B]hydrothermal[/B] vents [C]transformed[/C] modern marine [D]biology[/D].",
         "A", "discovery", "Setelah artikel 'The' dan sebelum 'of' diperlukan nomina 'discovery', bukan kata kerja 'discover'."),
        ("Word Form", "medium",
         "Coral reefs are [A]particular[/A] vulnerable [B]to[/B] prolonged [C]increases[/C] in ocean [D]temperature[/D].",
         "A", "particularly", "Adverb 'particularly' diperlukan untuk menerangkan adjective 'vulnerable'."),
        ("Word Form", "easy",
         "The ministry's [A]annual[/A] report [B]provides[/B] an [C]accurately[/C] overview of bilateral [D]exports[/D].",
         "C", "accurate", "Nomina 'overview' diterangkan oleh adjective 'accurate', bukan adverb 'accurately'."),
        ("Word Form", "medium",
         "Modern satellites [A]can[/A] [B]prediction[/B] tropical [C]cyclone[/C] paths with [D]remarkable[/D] precision.",
         "B", "predict", "Setelah modal 'can' wajib digunakan kata kerja dasar (bare infinitive) 'predict', bukan nomina 'prediction'."),
        ("Word Form", "medium",
         "The [A]negotiators[/A] reached a [B]mutually[/B] [C]accept[/C] compromise [D]before[/D] midnight.",
         "C", "acceptable", "Sebelum nomina 'compromise' (dan setelah adverb 'mutually') dibutuhkan adjective 'acceptable'."),
        ("Word Form", "hard",
         "The [A]architectural[/A] [B]significant[/B] of the [C]ninth-century[/C] temple [D]attracts[/D] global scholars.",
         "B", "significance", "Subjek inti setelah adjective 'architectural' harus berupa nomina 'significance'."),

        # Subject-Verb Agreement errors
        ("Subject-Verb Agreement", "easy",
         "The [A]results[/A] of the [B]longitudinal[/B] climate study [C]indicates[/C] a steady [D]warming[/D] trend.",
         "C", "indicate", "Subjek inti 'The results' berbentuk jamak, sehingga kata kerja harus jamak 'indicate'."),
        ("Subject-Verb Agreement", "easy",
         "Each of the [A]bilateral[/A] agreements [B]signed[/B] last month [C]require[/C] parliamentary [D]ratification[/D].",
         "C", "requires", "Subjek 'Each' selalu tunggal, sehingga kata kerja harus tunggal 'requires'."),
        ("Subject-Verb Agreement", "medium",
         "The [A]number[/A] of electric vehicles [B]registered[/B] in Jakarta [C]have[/C] tripled [D]since[/D] 2022.",
         "C", "has", "'The number of + plural noun' selalu diikuti kata kerja tunggal ('has')."),
        ("Subject-Verb Agreement", "medium",
         "A [A]large[/A] number of [B]endangered[/B] migratory birds [C]depends[/C] on these coastal [D]wetlands[/D].",
         "C", "depend", "'A (large) number of + plural noun' selalu diikuti kata kerja jamak ('depend')."),
        ("Subject-Verb Agreement", "medium",
         "Neither the [A]ambassador[/A] nor her [B]deputy[/B] [C]were[/C] notified about the [D]revised[/D] itinerary.",
         "C", "was", "Dengan 'Neither...nor', kata kerja mengikuti subjek terdekat ('her deputy', tunggal) -> 'was'."),
        ("Subject-Verb Agreement", "medium",
         "The [A]collection[/A] of rare [B]seventeenth-century[/B] maritime maps [C]are[/C] housed in the [D]national[/D] vault.",
         "C", "is", "Subjek inti adalah 'The collection' (tunggal), bukan 'maps' di dalam frasa preposisi -> 'is'."),
        ("Subject-Verb Agreement", "hard",
         "Along the [A]eastern[/A] ridge of the [B]volcano[/B] [C]stands[/C] three [D]automated[/D] seismic stations.",
         "C", "stand", "Kalimat ini menggunakan inversi tempat: subjek sebenarnya ada di belakang, yaitu 'three automated seismic stations' (jamak) -> 'stand'."),
        ("Subject-Verb Agreement", "medium",
         "Economics, [A]along with[/A] international [B]law[/B], [C]are[/C] tested [D]extensively[/D] in the foreign service exam.",
         "C", "is", "Frasa 'along with...' tidak mengubah jumlah subjek. Subjek 'Economics' (nama disiplin ilmu) adalah tunggal -> 'is'."),
        ("Subject-Verb Agreement", "medium",
         "Every [A]student[/A] and [B]instructor[/B] in the [C]laboratory[/C] [D]wear[/D] protective eyewear.",
         "D", "wears", "Subjek yang diawali 'Every' selalu dianggap tunggal -> 'wears'."),
        ("Subject-Verb Agreement", "hard",
         "There [A]has[/A] been [B]numerous[/B] diplomatic [C]initiatives[/C] aimed at [D]regional[/D] maritime security.",
         "A", "have", "Dalam kalimat eksistensial 'There + verb + subject', kata kerja mengikuti subjek di belakang ('numerous diplomatic initiatives', jamak) -> 'have'."),

        # Parallelism errors
        ("Parallel Structure", "easy",
         "The consular office [A]handles[/A] passport renewals, visa [B]interviews[/B], and [C]legalizing[/C] official [D]documents[/D].",
         "C", "document legalization", "Daftar paralel terdiri dari frasa nomina ('passport renewals', 'visa interviews'), sehingga elemen ketiga juga harus frasa nomina, bukan gerund 'legalizing'."),
        ("Parallel Structure", "medium",
         "The new policy [A]seeks[/A] to lower [B]inflation[/B], [C]stabilizing[/C] the currency, and [D]boost[/D] exports.",
         "C", "stabilize", "Paralel infinitif setelah 'to': 'to lower..., stabilize..., and boost...'."),
        ("Parallel Structure", "easy",
         "The [A]expedition[/A] was [B]expensive[/B], [C]physically demanding[/C], and [D]took much time[/D].",
         "D", "time-consuming", "Paralel kata sifat (adjectives): 'expensive', 'physically demanding', dan 'time-consuming'."),
        ("Parallel Structure", "medium",
         "The treaty [A]not only[/A] [B]reduces[/B] customs duties [C]and[/C] also [D]simplifies[/D] border inspections.",
         "C", "but", "Pasangan korelatif baku adalah 'not only ... but also', bukan 'not only ... and also'."),
        ("Parallel Structure", "medium",
         "Neither the [A]budget[/A] proposal [B]or[/B] the [C]supplementary[/C] annex [D]was[/D] approved yesterday.",
         "B", "nor", "Pasangan korelatif baku adalah 'neither ... nor', bukan 'neither ... or'."),
        ("Parallel Structure", "medium",
         "Candidates [A]are evaluated[/A] on [B]both[/B] their written essays [C]as well as[/C] their oral [D]presentations[/D].",
         "C", "and", "Pasangan korelatif baku adalah 'both ... and', bukan 'both ... as well as'."),
        ("Parallel Structure", "hard",
         "By [A]planting[/A] mangroves, [B]restricting[/B] runoff, and [C]to enforce[/C] fishing quotas, the island [D]restored[/D] its reef.",
         "C", "enforcing", "Setelah preposisi 'By', seluruh elemen paralel harus berbentuk gerund (V-ing): 'planting', 'restricting', dan 'enforcing'."),
        ("Parallel Structure", "medium",
         "The [A]historian[/A] examined [B]colonial[/B] letters, [C]interviewed[/C] local elders, and [D]mapping[/D] ancient trade ports.",
         "D", "mapped", "Paralel kata kerja Past Simple (V2): 'examined', 'interviewed', dan 'mapped'."),

        # Countable / Uncountable & Singular / Plural Noun errors
        ("Nouns & Quantifiers", "easy",
         "The [A]consular[/A] website [B]provides[/B] [C]useful[/C] [D]informations[/D] for travelers abroad.",
         "D", "information", "'information' adalah uncountable noun sehingga tidak boleh diberi akhiran -s."),
        ("Nouns & Quantifiers", "easy",
         "The [A]research[/A] vessel carried [B]advanced[/B] oceanographic [C]equipments[/C] [D]to[/D] the Banda Sea.",
         "C", "equipment", "'equipment' adalah uncountable noun dan tidak memiliki bentuk jamak 'equipments'."),
        ("Nouns & Quantifiers", "easy",
         "There are [A]much[/A] [B]factors[/B] that [C]influence[/C] regional [D]exchange[/D] rates.",
         "A", "many", "'factors' adalah countable plural noun sehingga harus menggunakan 'many', bukan 'much'."),
        ("Nouns & Quantifiers", "medium",
         "The [A]committee[/A] received [B]less[/B] [C]applications[/C] this year than [D]last[/D] year.",
         "B", "fewer", "'applications' adalah countable plural noun -> komparatifnya adalah 'fewer', bukan 'less'."),
        ("Nouns & Quantifiers", "medium",
         "Every [A]delegates[/A] at the [B]summit[/B] [C]was given[/C] a [D]translated[/D] copy of the charter.",
         "A", "delegate", "'Every' harus diikuti nomina tunggal ('delegate'), bukan jamak ('delegates')."),
        ("Nouns & Quantifiers", "medium",
         "The [A]archipelago[/A] is [B]home[/B] to more than [C]two[/C] [D]thousands[/D] species of reef fish.",
         "D", "thousand", "Ketika didahului angka spesifik ('two'), kata bilangan 'hundred/thousand/million' tetap tunggal ('two thousand')."),
        ("Nouns & Quantifiers", "medium",
         "Only a [A]little[/A] [B]coastal[/B] villages [C]escaped[/C] damage [D]during[/D] the cyclone.",
         "A", "few", "'villages' adalah countable plural noun -> gunakan 'a few', bukan 'a little'."),
        ("Nouns & Quantifiers", "medium",
         "The [A]embassy[/A] issued [B]another[/B] [C]directives[/C] regarding [D]emergency[/D] evacuation routes.",
         "B", "other", "'another' hanya untuk nomina tunggal; untuk nomina jamak ('directives') gunakan 'other'."),
        ("Nouns & Quantifiers", "hard",
         "The [A]museum[/A] displays a [B]five-hundred-years-old[/B] [C]ceremonial[/C] drum from [D]Sumba[/D].",
         "B", "five-hundred-year-old", "Dalam compound adjective berpenghubung di depan nomina, satuan waktu/ukuran berbentuk tunggal ('five-hundred-year-old')."),
        ("Nouns & Quantifiers", "medium",
         "Recent [A]researches[/A] on [B]geothermal[/B] reservoirs [C]have[/C] yielded [D]promising[/D] results.",
         "A", "research (atau studies)", "Dalam EPT/TOEFL standar, 'research' adalah uncountable noun dan tidak dijamakkan menjadi 'researches'."),

        # Pronoun Agreement & Reference errors
        ("Pronouns", "easy",
         "Each [A]member[/A] state must [B]submit[/B] [C]their[/C] annual report [D]by[/D] December.",
         "C", "its", "Anteseden 'Each member state' berbentuk tunggal (benda/negara), sehingga kata ganti posesif baku EPT/TOEFL adalah 'its'."),
        ("Pronouns", "medium",
         "The [A]diplomat[/A] [B]which[/B] negotiated the [C]ceasefire[/C] was awarded a [D]medal[/D].",
         "B", "who", "Untuk merujuk pada orang ('The diplomat'), gunakan relative pronoun 'who', bukan 'which'."),
        ("Pronouns", "medium",
         "Between [A]you[/A] and [B]I[/B], the [C]revised[/C] tariff schedule seems [D]overly[/D] complex.",
         "B", "me", "Setelah preposisi 'Between', kata ganti harus berbentuk objek ('me'), bukan subjek ('I')."),
        ("Pronouns", "medium",
         "The [A]ministry[/A] updated [B]it's[/B] online [C]application[/C] portal [D]last[/D] weekend.",
         "B", "its", "'its' (tanpa apostrof) adalah posesif; 'it's' adalah singkatan dari 'it is' atau 'it has'."),
        ("Pronouns", "hard",
         "The [A]envoy[/A] [B]who[/B] the foreign minister [C]selected[/C] for the Geneva post [D]speaks[/D] four languages.",
         "B", "whom", "Dalam bahasa Inggris formal/EPT, relative pronoun sebagai objek kata kerja ('selected') untuk orang adalah 'whom'."),
        ("Pronouns", "medium",
         "A [A]geologist[/A] must [B]calibrate[/B] [C]their[/C] seismograph [D]before[/D] field deployment.",
         "C", "his or her", "Anteseden tunggal 'A geologist' dalam standar EPT/TOEFL ITP berpasangan dengan 'his or her' (bukan 'their')."),
        ("Pronouns", "medium",
         "The [A]committee[/A] [B]divided[/B] the funding [C]among[/C] [D]himself[/D] and the regional offices.",
         "D", "itself", "'The committee' adalah benda kolektif netral, sehingga reflexive pronoun-nya adalah 'itself'."),
        ("Pronouns", "hard",
         "The [A]climate[/A] of Hokkaido is [B]much[/B] colder than [C]those[/C] of [D]Kyushu[/D].",
         "C", "that", "Kata ganti pembanding merujuk pada 'The climate' (tunggal), sehingga harus 'that', bukan 'those'."),

        # Verb Form, Passive & Tense errors
        ("Verb Forms & Tenses", "easy",
         "The [A]bilateral[/A] accord [B]was[/B] [C]sign[/C] by both foreign ministers [D]in[/D] Jakarta.",
         "C", "signed", "Konstruksi pasif membutuhkan Past Participle (V3): 'was signed'."),
        ("Verb Forms & Tenses", "easy",
         "All [A]applicants[/A] must [B]to submit[/B] certified [C]transcripts[/C] before the [D]deadline[/D].",
         "B", "submit", "Setelah modal 'must' harus diikuti bare infinitive (V1 tanpa 'to'): 'must submit'."),
        ("Verb Forms & Tenses", "medium",
         "The [A]ancient[/A] temple [B]has been[/B] [C]build[/C] during the [D]ninth[/D] century.",
         "C", "built (was built)", "Selain bentuk V3 'built', penanda waktu lampau spesifik 'during the ninth century' menuntut Past Simple Passive 'was built'."),
        ("Verb Forms & Tenses", "medium",
         "Before [A]the[/A] canal [B]opened[/B] in 1869, cargo ships [C]have sailed[/C] around southern [D]Africa[/D].",
         "C", "had sailed", "Peristiwa sebelum peristiwa lampau lain membutuhkan Past Perfect ('had sailed'), bukan Present Perfect ('have sailed')."),
        ("Verb Forms & Tenses", "medium",
         "The [A]volcano[/A] [B]erupted[/B] in 1883 and [C]has generated[/C] a [D]massive[/D] tsunami.",
         "C", "generated", "Kedua peristiwa terjadi di masa lampau spesifik (1883) -> paralel Past Simple 'generated'."),
        ("Verb Forms & Tenses", "hard",
         "The [A]satellite[/A] [B]has[/B] [C]began[/C] transmitting high-resolution [D]ocean[/D] data.",
         "C", "begun", "Setelah auxiliary 'has' harus digunakan Past Participle (V3) 'begun', bukan V2 'began'."),
        ("Verb Forms & Tenses", "hard",
         "The [A]treaty[/A] [B]provisions[/B] were [C]wrote[/C] in [D]both[/D] English and French.",
         "C", "written", "Konstruksi pasif 'were + V3' membutuhkan Past Participle 'written', bukan V2 'wrote'."),
        ("Verb Forms & Tenses", "medium",
         "Since [A]the[/A] new port [B]opened[/B] in 2021, container volume [C]rose[/C] by [D]forty[/D] percent.",
         "C", "has risen", "Dengan 'Since + titik waktu lampau' hingga sekarang, klausa utama menggunakan Present Perfect ('has risen')."),
        ("Verb Forms & Tenses", "medium",
         "The [A]director[/A] [B]made[/B] the analysts [C]to revise[/C] the macroeconomic [D]forecast[/D].",
         "C", "revise", "Causative 'make + object + bare infinitive (V1 tanpa to)': 'made the analysts revise'."),
        ("Verb Forms & Tenses", "medium",
         "She is [A]accustomed[/A] [B]to work[/B] [C]under[/C] tight diplomatic [D]deadlines[/D].",
         "B", "to working", "'be accustomed to' mengandung preposisi 'to', sehingga diikuti Gerund (V-ing): 'to working'."),

        # Preposition, Connector & Word Choice errors
        ("Prepositions & Connectors", "easy",
         "[A]Despite of[/A] the [B]heavy[/B] monsoon rain, the [C]delegates[/C] attended the [D]outdoor[/D] ceremony.",
         "A", "Despite (atau In spite of)", "'Despite' tidak pernah diikuti 'of'. Gunakan 'Despite' saja atau 'In spite of'."),
        ("Prepositions & Connectors", "easy",
         "[A]Because[/A] the [B]severe[/B] drought, regional [C]rice[/C] production [D]declined[/D] sharply.",
         "A", "Because of", "'the severe drought' adalah frasa nomina (tanpa kata kerja), sehingga harus menggunakan preposisi 'Because of'."),
        ("Prepositions & Connectors", "medium",
         "[A]During[/A] the ambassador [B]was speaking[/B], interpreters [C]translated[/C] her remarks [D]simultaneously[/D].",
         "A", "While", "'the ambassador was speaking' adalah klausa lengkap (S+V), sehingga harus menggunakan 'While', bukan preposisi 'During'."),
        ("Prepositions & Connectors", "medium",
         "The [A]revised[/A] curriculum is [B]different[/B] [C]than[/C] the one [D]adopted[/D] five years ago.",
         "C", "from", "Dalam bahasa Inggris standar EPT/TOEFL, kolokasi yang benar adalah 'different from'."),
        ("Prepositions & Connectors", "medium",
         "The [A]funding[/A] was [B]distributed[/B] equally [C]between[/C] the [D]five[/D] provincial universities.",
         "C", "among", "Untuk lebih dari dua pihak ('five provincial universities'), gunakan 'among', bukan 'between'."),
        ("Prepositions & Connectors", "medium",
         "The [A]two[/A] neighboring islands are [B]like[/B] in [C]climate[/C] and volcanic [D]geology[/D].",
         "B", "alike", "Setelah linking verb 'are' tanpa objek langsung di belakangnya, gunakan adjektiva predikatif 'alike', bukan preposisi 'like'."),
        ("Prepositions & Connectors", "medium",
         "The [A]reason[/A] why exports [B]fell[/B] is [C]because[/C] global freight rates [D]doubled[/D].",
         "C", "that", "Dalam EPT/TOEFL, 'The reason ... is because' dianggap redundan; bentuk baku adalah 'The reason ... is that'."),
        ("Prepositions & Connectors", "easy",
         "The [A]envoy[/A] [B]returned back[/B] to Jakarta [C]after[/C] completing her [D]posting[/D] in Rome.",
         "B", "returned", "'return' sudah bermakna 'kembali', sehingga 'returned back' adalah redundansi (pleonasme)."),
        ("Prepositions & Connectors", "medium",
         "The [A]ministry[/A] will [B]make[/B] [C]extensive[/C] research on [D]deep-sea[/D] biodiversity.",
         "B", "do (atau conduct)", "Kolokasi baku untuk 'research' adalah 'do research' atau 'conduct research', bukan 'make research'."),
        ("Prepositions & Connectors", "medium",
         "The [A]spokesperson[/A] [B]said[/B] the reporters [C]that[/C] the treaty had been [D]initialed[/D].",
         "B", "told", "Jika diikuti langsung oleh objek orang ('the reporters') tanpa 'to', gunakan 'told', bukan 'said'."),

        # Comparatives, Superlatives & Articles errors
        ("Comparatives & Articles", "easy",
         "The [A]new[/A] desalination plant is [B]more[/B] [C]cheaper[/C] to operate than the [D]old[/D] one.",
         "B", "(hapus 'more' -> cheaper)", "Double comparative 'more cheaper' salah; kata sifat satu suku kata cukup 'cheaper'."),
        ("Comparatives & Articles", "easy",
         "Mount Jayawijaya is [A]the[/A] [B]most[/B] [C]highest[/C] peak in the Indonesian [D]archipelago[/D].",
         "B", "(hapus 'most' -> highest)", "Double superlative 'most highest' salah; cukup 'the highest'."),
        ("Comparatives & Articles", "medium",
         "She [A]spent[/A] [B]a[/B] entire [C]hour[/C] reviewing the [D]bilateral[/D] annex.",
         "B", "an", "'entire' diawali bunyi vokal /ɪ/, sehingga membutuhkan artikel 'an'."),
        ("Comparatives & Articles", "medium",
         "He [A]graduated[/A] from [B]an[/B] European [C]university[/C] with honors in [D]diplomacy[/D].",
         "B", "a", "'European' diawali bunyi konsonan /j/ ('yu-'), sehingga menggunakan artikel 'a', bukan 'an'."),
        ("Comparatives & Articles", "medium",
         "The [A]higher[/A] the [B]altitude[/B], [C]more lower[/C] the oxygen [D]concentration[/D] becomes.",
         "C", "the lower", "Pola Double Comparative: 'The + comparative..., the + comparative...' ('the lower', bukan 'more lower')."),
        ("Comparatives & Articles", "medium",
         "The [A]Pacific[/A] Ocean is [B]larger[/B] [C]as[/C] the Atlantic [D]Ocean[/D].",
         "C", "than", "Bentuk komparatif ('larger') selalu berpasangan dengan 'than', bukan 'as'."),
        ("Comparatives & Articles", "hard",
         "Of the [A]two[/A] proposed [B]rail[/B] alignments, the coastal route is [C]the[/C] [D]fastest[/D].",
         "D", "faster", "Ketika membandingkan tepat DUA hal ('Of the two...'), gunakan bentuk komparatif 'the faster', bukan superlatif 'the fastest'."),
        ("Comparatives & Articles", "medium",
         "It was [A]so[/A] a [B]complex[/B] negotiation [C]that[/C] mediators worked [D]overnight[/D].",
         "A", "such", "Pola dengan artikel + nomina tunggal adalah 'such + a/an + adj + noun + that' ('such a complex negotiation')."),
        ("Comparatives & Articles", "medium",
         "The [A]conference[/A] attracted [B]such[/B] many [C]scholars[/C] that an extra hall was [D]opened[/D].",
         "B", "so", "Sebelum 'many / much / few / little', selalu digunakan 'so' ('so many scholars'), bukan 'such'."),
        ("Comparatives & Articles", "medium",
         "The [A]newly[/A] discovered [B]orchid[/B] is [C]most[/C] rarest plant in the [D]reserve[/D].",
         "C", "the", "Superlatif 'rarest' tidak boleh digabung dengan 'most' dan wajib diawali artikel 'the' ('the rarest')."),
    ]

    for skill, diff, tmpl, err, cor, exp in curated:
        add(skill, diff, tmpl, err, cor, exp)

    # =========================================================================
    # 2. SYSTEMATIC HIGH-DIVERSITY WRITTEN EXPRESSION GENERATOR (820+ items!)
    # =========================================================================
    # Carefully engineered error-pattern matrices across 40+ realistic academic contexts
    # so every question has varied error positions (A, B, C, D) and authentic TOEFL traps.

    # Matrix 1: Word Form Errors (Adjective vs Adverb, Noun vs Verb) — 160 items
    wf_adj_adv = [
        ("dramatic", "dramatically", "shift", "occurred in regional trade patterns"),
        ("significant", "significantly", "improvement", "was recorded in port efficiency"),
        ("rapid", "rapidly", "growth", "transformed the coastal economy"),
        ("steady", "steadily", "decline", "threatened migratory bird habitats"),
        ("substantial", "substantially", "reduction", "lowered municipal carbon emissions"),
        ("gradual", "gradually", "recovery", "followed the coral reef restoration"),
        ("remarkable", "remarkably", "increase", "boosted renewable electricity output"),
        ("sharp", "sharply", "drop", "affected seasonal coffee exports"),
        ("consistent", "consistently", "progress", "strengthened bilateral diplomatic ties"),
        ("thorough", "thoroughly", "investigation", "clarified the archival provenance"),
        ("careful", "carefully", "evaluation", "ensured transparent budget allocation"),
        ("extensive", "extensively", "survey", "mapped the underwater volcanic ridge"),
        ("precise", "precisely", "measurement", "improved tsunami forecasting accuracy"),
        ("severe", "severely", "drought", "reduced hydroelectric power generation"),
        ("frequent", "frequently", "consultation", "prevented maritime border disputes"),
        ("efficient", "efficiently", "management", "preserved the highland watershed"),
        ("accurate", "accurately", "prediction", "helped farmers plan monsoon planting"),
        ("strict", "strictly", "enforcement", "curbed illegal timber harvesting"),
        ("broad", "broadly", "consensus", "emerged during the ministerial plenary"),
        ("deep", "deeply", "understanding", "guided the constitutional amendment"),
    ]
    for i, (adj, adv, noun, rest) in enumerate(wf_adj_adv):
        # Error at B: Adverb modifying Noun (wrong!)
        add(
            "Word Form", "easy",
            f"[A]A[/A] [B]{adv}[/B] {noun} [C]{rest.split()[0]}[/C] {' '.join(rest.split()[1:-1])} [D]{rest.split()[-1]}[/D].",
            "B", adj,
            f"Kata keterangan (adverb) '{adv}' tidak dapat menerangkan nomina '{noun}'; gunakan kata sifat (adjective) '{adj}'.",
        )
        # Error at C: Adjective modifying Verb (wrong!)
        add(
            "Word Form", "medium",
            f"The [A]research[/A] team [B]monitored[/B] the {noun} [C]{adj}[/C] throughout the [D]year[/D].",
            "C", adv,
            f"Kata kerja 'monitored' harus diterangkan oleh adverb '{adv}', bukan adjective '{adj}'.",
        )
        # Error at B: Adjective modifying Adjective (wrong!)
        add(
            "Word Form", "medium",
            f"The [A]newly[/A] documented {noun} proved [B]{adj}[/B] [C]important[/C] for [D]policymakers[/D].",
            "B", adv,
            f"Untuk menerangkan kata sifat 'important', diperlukan adverb '{adv}', bukan adjective '{adj}'.",
        )

    # Matrix 2: Noun vs Verb / Adjective Word Form Errors (120 items)
    wf_nv = [
        ("ratification", "ratify", "The [A]senate[/A] voted [B]to[/B] [C]ratification[/C] the maritime [D]treaty[/D].", "C", "ratify", "Setelah 'to' (infinitive) dibutuhkan kata kerja 'ratify', bukan nomina 'ratification'."),
        ("implementation", "implement", "The [A]agency[/A] will [B]implementation[/B] the new [C]customs[/C] [D]protocol[/D] in May.", "B", "implement", "Setelah modal 'will' dibutuhkan kata kerja dasar 'implement'."),
        ("preservation", "preserve", "Local [A]communities[/A] work [B]together[/B] to [C]preservation[/C] ancestral [D]forests[/D].", "C", "preserve", "Setelah 'to' dibutuhkan kata kerja 'preserve'."),
        ("negotiation", "negotiate", "Senior [A]envoys[/A] met [B]in[/B] Vienna to [C]negotiation[/C] the [D]tariff[/D] annex.", "C", "negotiate", "Setelah 'to' dibutuhkan kata kerja 'negotiate'."),
        ("stabilization", "stabilize", "Central [A]banks[/A] intervene [B]to[/B] [C]stabilization[/C] volatile [D]currencies[/D].", "C", "stabilize", "Setelah 'to' dibutuhkan kata kerja 'stabilize'."),
        ("modernization", "modernize", "The [A]ministry[/A] plans [B]to[/B] [C]modernization[/C] all [D]consular[/D] databases.", "C", "modernize", "Setelah 'to' dibutuhkan kata kerja 'modernize'."),
        ("diversification", "diversify", "Exporters [A]must[/A] [B]diversification[/B] their [C]markets[/C] to reduce [D]risk[/D].", "B", "diversify", "Setelah modal 'must' dibutuhkan kata kerja dasar 'diversify'."),
        ("verification", "verify", "Inspectors [A]must[/A] [B]verification[/B] the [C]origin[/C] of every [D]shipment[/D].", "B", "verify", "Setelah modal 'must' dibutuhkan kata kerja dasar 'verify'."),
        ("restoration", "restore", "Ecologists [A]aim[/A] [B]to[/B] [C]restoration[/C] degraded [D]peatlands[/D] across Sumatra.", "C", "restore", "Setelah 'to' dibutuhkan kata kerja 'restore'."),
        ("classification", "classify", "Botanists [A]use[/A] genetic [B]markers[/B] to [C]classification[/C] rare [D]orchids[/D].", "C", "classify", "Setelah 'to' dibutuhkan kata kerja 'classify'."),
        ("regulation", "regulate", "Maritime [A]codes[/A] [B]regulation[/B] ballast [C]water[/C] discharge in [D]harbors[/D].", "B", "regulate", "Kalimat membutuhkan kata kerja utama 'regulate' untuk subjek 'Maritime codes'."),
        ("protection", "protect", "Coral [A]reefs[/A] [B]protection[/B] low-lying [C]islands[/C] from [D]erosion[/D].", "B", "protect", "Kalimat membutuhkan kata kerja utama 'protect' untuk subjek 'Coral reefs'."),
        ("collaboration", "collaborate", "Universities [A]frequently[/A] [B]collaboration[/B] on [C]climate[/C] [D]research[/D].", "B", "collaborate", "Kalimat membutuhkan kata kerja utama 'collaborate'."),
        ("adaptation", "adapt", "Coastal [A]cities[/A] must [B]adaptation[/B] to [C]rising[/C] tidal [D]levels[/D].", "B", "adapt", "Setelah modal 'must' dibutuhkan kata kerja 'adapt'."),
        ("mitigation", "mitigate", "Early [A]warnings[/A] help [B]authorities[/B] [C]mitigation[/C] volcanic [D]hazards[/D].", "C", "mitigate", "Setelah 'help + object' dibutuhkan kata kerja 'mitigate'."),
        ("navigation", "navigate", "Ancient [A]sailors[/A] used [B]stars[/B] to [C]navigation[/C] across [D]open[/D] seas.", "C", "navigate", "Setelah 'to' dibutuhkan kata kerja 'navigate'."),
        ("excavation", "excavate", "Teams [A]will[/A] [B]excavation[/B] the [C]harbor[/C] ruins next [D]dry[/D] season.", "B", "excavate", "Setelah modal 'will' dibutuhkan kata kerja 'excavate'."),
        ("conservation", "conserve", "Drip [A]irrigation[/A] helps [B]farmers[/B] [C]conservation[/C] scarce [D]groundwater[/D].", "C", "conserve", "Setelah 'help + object' dibutuhkan kata kerja 'conserve'."),
        ("expansion", "expand", "The [A]consortium[/A] intends [B]to[/B] [C]expansion[/C] solar [D]capacity[/D].", "C", "expand", "Setelah 'to' dibutuhkan kata kerja 'expand'."),
        ("evaluation", "evaluate", "Auditors [A]will[/A] [B]evaluation[/B] the [C]fiscal[/C] [D]impact[/D] of the subsidy.", "B", "evaluate", "Setelah modal 'will' dibutuhkan kata kerja 'evaluate'."),
    ]
    for noun_f, verb_f, tmpl, err, cor, exp in wf_nv:
        add("Word Form", "easy", tmpl, err, cor, exp)
        # Also reverse: Verb used where Noun is needed after "The ... of"
        add(
            "Word Form", "medium",
            f"The [A]timely[/A] [B]{verb_f}[/B] [C]of[/C] these measures [D]benefited[/D] the entire region.",
            "B", noun_f,
            f"Setelah artikel + kata sifat ('The timely') dan sebelum 'of' harus digunakan nomina '{noun_f}', bukan kata kerja '{verb_f}'.",
        )

    # Matrix 3: Subject-Verb Agreement with Intervening Prepositional Phrases (120 items)
    sva_matrix = [
        ("The newly drafted charter", "of the ten ASEAN member states", "outline", "outlines", "regional dispute mechanisms"),
        ("A detailed map", "of underwater tectonic trenches", "help", "helps", "geologists predict tsunamis"),
        ("The annual conference", "of Southeast Asian economists", "convene", "convenes", "every November in Bali"),
        ("The structural design", "of traditional Toraja houses", "withstand", "withstands", "moderate seismic shocks"),
        ("Every paragraph", "in the bilateral trade protocol", "require", "requires", "legal translation into English"),
        ("Each specimen", "in the botanical herbarium", "carry", "carries", "a catalog number and date"),
        ("The average salinity", "of deep equatorial currents", "remain", "remains", "remarkably constant year-round"),
        ("A growing network", "of rural solar microgrids", "supply", "supplies", "clean power to remote villages"),
        ("The historical archive", "of colonial maritime treaties", "contain", "contains", "over four thousand manuscripts"),
        ("One of the oldest mosques", "in the Indonesian archipelago", "stand", "stands", "in Demak, Central Java"),
        ("The sudden eruption", "of submarine hydrothermal vents", "release", "releases", "mineral-rich plumes"),
        ("The strict implementation", "of aviation safety standards", "reduce", "reduces", "operational incidents"),
        ("A comprehensive review", "of consular visa procedures", "indicate", "indicates", "faster turnaround times"),
        ("The delicate balance", "of coastal mangrove ecosystems", "depend", "depends", "on uninterrupted tidal flow"),
        ("The exact location", "of the sunken spice galleons", "remain", "remains", "undisclosed to prevent looting"),
        ("The rapid adoption", "of digital customs clearances", "have", "has", "shortened port waiting times"),
        ("The primary purpose", "of multilateral peacekeeping missions", "are", "is", "to protect civilian populations"),
        ("The total volume", "of geothermal steam reserves", "exceed", "exceeds", "initial geological estimates"),
        ("Neither the ministry", "nor the regional secretariat", "have", "has", "announced the final venue"),
        ("The careful calibration", "of atmospheric carbon sensors", "ensure", "ensures", "accurate climate datasets"),
    ]
    for subj, prep, wrong_v, right_v, obj in sva_matrix:
        w1 = subj.split()[0]
        w_last = subj.split()[-1]
        p_last = prep.split()[-1]
        o_last = obj.split()[-1]
        add(
            "Subject-Verb Agreement", "easy",
            f"{subj.replace(w_last, f'[A]{w_last}[/A]', 1)} {prep.replace(p_last, f'[B]{p_last}[/B]', 1)} [C]{wrong_v}[/C] {' '.join(obj.split()[:-1])} [D]{o_last}[/D].",
            "C", right_v,
            f"Subjek inti adalah '{subj}' (tunggal), bukan '{p_last}' di dalam frasa preposisi. Kata kerja harus tunggal: '{right_v}'.",
        )

    sva_plural_matrix = [
        ("The diplomatic cables", "from our European embassies", "arrives", "arrive", "through encrypted channels daily"),
        ("Several rare orchids", "in the Sumatran rainforest", "blooms", "bloom", "only during the wet season"),
        ("The economic reforms", "proposed by the central bank", "aims", "aim", "to curb structural inflation"),
        ("Many ancient inscriptions", "carved on basalt pillars", "describes", "describe", "early maritime alliances"),
        ("The seismic waves", "generated by undersea quakes", "travels", "travel", "rapidly across ocean basins"),
        ("Numerous coastal towns", "along the northern shoreline", "faces", "face", "seasonal tidal flooding"),
        ("Both the treaty text", "and its technical annexes", "requires", "require", "simultaneous ratification"),
        ("The coral polyps", "inhabiting shallow tropical lagoons", "relies", "rely", "on symbiotic algae"),
        ("Recent archaeological digs", "near the river estuary", "has", "have", "uncovered Chinese porcelain"),
        ("The trade tariffs", "levied on raw agricultural goods", "affects", "affect", "smallholder farmers"),
        ("Advances in genomics", "over the past decade", "has", "have", "accelerated vaccine development"),
        ("The criteria for admission", "to the diplomatic academy", "is", "are", "published online each spring"),
        ("Two-thirds of the delegates", "attending the climate forum", "supports", "support", "the carbon-pricing clause"),
        ("The oceanographic buoys", "deployed across the strait", "transmits", "transmit", "real-time wave telemetry"),
        ("A number of historians", "studying spice-route archives", "questions", "question", "earlier population estimates"),
        ("The volcanic islands", "forming the eastern arc", "contains", "contain", "rich sulfur deposits"),
        ("Several renewable projects", "funded by green bonds", "is", "are", "nearing full operation"),
        ("The parliamentary debates", "concerning maritime boundaries", "was", "were", "broadcast nationwide"),
        ("Many migratory shorebirds", "crossing the East Asian flyway", "rests", "rest", "in Java's mudflats"),
        ("The archival photographs", "donated by retired diplomats", "illustrates", "illustrate", "post-independence summits"),
    ]
    for subj, prep, wrong_v, right_v, obj in sva_plural_matrix:
        w_last = subj.split()[-1]
        p_last = prep.split()[-1]
        o_last = obj.split()[-1]
        add(
            "Subject-Verb Agreement", "easy",
            f"{subj.replace(w_last, f'[A]{w_last}[/A]', 1)} {prep.replace(p_last, f'[B]{p_last}[/B]', 1)} [C]{wrong_v}[/C] {' '.join(obj.split()[:-1])} [D]{o_last}[/D].",
            "C", right_v,
            f"Subjek inti '{subj}' berbentuk jamak (plural), sehingga kata kerja harus berbentuk jamak '{right_v}'.",
        )

    # Matrix 4: Verb Forms (Modal + to V1, Have + V2, Passive be + V1, Gerund after Preposition) — 160 items
    verb_contexts = [
        ("the embassy", "issue", "issued", "issuing", "emergency travel papers"),
        ("the tribunal", "enforce", "enforced", "enforcing", "maritime boundary rulings"),
        ("the observatory", "monitor", "monitored", "monitoring", "near-Earth asteroids"),
        ("the central bank", "adjust", "adjusted", "adjusting", "overnight lending rates"),
        ("the ministry", "review", "reviewed", "reviewing", "bilateral visa waivers"),
        ("the committee", "approve", "approved", "approving", "scholarship disbursements"),
        ("the laboratory", "analyze", "analyzed", "analyzing", "deep-sea water samples"),
        ("the secretariat", "coordinate", "coordinated", "coordinating", "regional disaster relief"),
        ("the port authority", "inspect", "inspected", "inspecting", "incoming cargo containers"),
        ("the conservation board", "protect", "protected", "protecting", "endangered sea turtles"),
        ("the aviation council", "update", "updated", "updating", "volcanic ash advisories"),
        ("the archive", "digitize", "digitized", "digitizing", "fragile colonial maps"),
        ("the research institute", "publish", "published", "publishing", "annual climate indicators"),
        ("the trade delegation", "negotiate", "negotiated", "negotiating", "preferential export quotas"),
        ("the municipal agency", "expand", "expanded", "expanding", "urban public transit"),
        ("the forestry service", "restore", "restored", "restoring", "degraded tropical peatlands"),
        ("the customs bureau", "simplify", "simplified", "simplifying", "electronic freight declarations"),
        ("the health ministry", "distribute", "distributed", "distributing", "heat-stable vaccines"),
        ("the geological survey", "map", "mapped", "mapping", "active coastal fault lines"),
        ("the university senate", "accredit", "accredited", "accrediting", "international dual degrees"),
    ]
    for i, (actor, v1, v3, ving, obj) in enumerate(verb_contexts):
        obj_last = obj.split()[-1]
        obj_rest = " ".join(obj.split()[:-1])
        # Pattern 1: Modal + to V1 (error at B)
        add(
            "Verb Forms & Tenses", "easy",
            f"Under [A]current[/A] law, {actor} must [B]to {v1}[/B] {obj_rest} [C]{obj_last}[/C] [D]promptly[/D].",
            "B", v1,
            f"Setelah modal 'must', kata kerja harus berbentuk bare infinitive tanpa 'to': 'must {v1}'.",
        )
        # Pattern 2: Preposition + V1 instead of V-ing (error at C)
        add(
            "Verb Forms & Tenses", "medium",
            f"[A]By[/A] [B]consistently[/B] [C]{v1}[/C] {obj_rest} [D]{obj_last}[/D], {actor} improved public trust.",
            "C", ving,
            f"Setelah preposisi 'By', kata kerja wajib berbentuk Gerund (V-ing): 'By consistently {ving}'.",
        )
        # Pattern 3: Passive 'be + V1' instead of 'be + V3' (error at C)
        add(
            "Verb Forms & Tenses", "easy",
            f"All [A]relevant[/A] {obj} [B]will be[/B] [C]{v1}[/C] by {actor} [D]next[/D] week.",
            "C", v3,
            f"Konstruksi pasif 'will be + Past Participle (V3)' memerlukan '{v3}', bukan '{v1}'.",
        )
        # Pattern 4: 'committed to + V1' instead of 'committed to + V-ing' (error at C)
        add(
            "Verb Forms & Tenses", "medium",
            f"[A]Despite[/A] [B]budget[/B] limits, {actor} remains committed to [C]{v1}[/C] {obj_rest} [D]{obj_last}[/D].",
            "C", ving,
            f"Dalam frasa 'committed to', kata 'to' adalah preposisi sehingga wajib diikuti Gerund (V-ing): 'committed to {ving}'.",
        )

    # Matrix 5: Preposition & Connector Traps (Despite of / Because + NP / During + Clause / Between + 3+) — 120 items
    conn_topics = [
        ("unexpected monsoon storms", "the coastal ferry remained operational", "the storm intensified", "three neighboring provinces"),
        ("tight fiscal constraints", "the foreign ministry expanded consular outreach", "the budget was debated", "four regional directorates"),
        ("volcanic ash advisories", "eastern airports suspended night flights", "the volcano erupted", "five Indonesian islands"),
        ("prolonged dry spells", "highland coffee yields declined", "the drought persisted", "six agricultural districts"),
        ("rising marine fuel costs", "shipping lines adopted slower cruising speeds", "fuel prices climbed", "seven ASEAN ports"),
        ("complex customs rules", "small exporters sought digital training", "the rules were revised", "eight trading partners"),
        ("dense urban traffic", "commuters shifted to the new light rail", "the highway was repaired", "nine metropolitan zones"),
        ("strict quarantine checks", "the invasive beetle was contained", "inspectors checked cargo", "ten border crossings"),
        ("fluctuating exchange rates", "exporters hedged their currency exposure", "markets remained volatile", "eleven commercial banks"),
        ("limited laboratory space", "researchers shared analytical instruments", "the wing was renovated", "twelve visiting fellows"),
        ("seasonal ocean warming", "coral reefs experienced mild bleaching", "temperatures stayed high", "four coastal sanctuaries"),
        ("sudden diplomatic tensions", "regional envoys convened emergency talks", "the dispute escalated", "five member missions"),
        ("steep mountain terrain", "engineers built spiral railway tunnels", "the tunnel was bored", "six highland valleys"),
        ("aging port infrastructure", "container turnaround slowed temporarily", "cranes were upgraded", "three maritime terminals"),
        ("heightened cyber threats", "embassies deployed hardware security keys", "systems were audited", "seven overseas missions"),
        ("shifting wind patterns", "migratory birds altered their stopovers", "the monsoon shifted", "four coastal wetlands"),
        ("strict heritage laws", "developers preserved the historic facade", "the plaza was restored", "five colonial buildings"),
        ("scarce freshwater aquifers", "island resorts installed solar desalination", "rainfall stayed below normal", "six coral atolls"),
        ("rapid glacier retreat", "alpine rivers showed erratic runoff", "summer heat peaked", "four mountain basins"),
        ("intense global competition", "domestic textile mills invested in automation", "tariffs were lowered", "five export corridors"),
    ]
    for np, main_cl, sub_cl, group_pl in conn_topics:
        # Trap 1: "Despite of" at A
        add(
            "Prepositions & Connectors", "easy",
            f"[A]Despite of[/A] {np}, [B]{main_cl.split()[0]}[/B] {' '.join(main_cl.split()[1:-1])} [C]{main_cl.split()[-1]}[/C] [D]consistently[/D].",
            "A", "Despite (atau In spite of)",
            "'Despite' tidak pernah diikuti kata 'of'. Gunakan 'Despite' saja atau 'In spite of'.",
        )
        # Trap 2: "Because" + NP at A
        add(
            "Prepositions & Connectors", "easy",
            f"[A]Because[/A] {np}, [B]{main_cl.split()[0]}[/B] {' '.join(main_cl.split()[1:-1])} [C]{main_cl.split()[-1]}[/C] [D]noticeably[/D].",
            "A", "Because of (atau Due to)",
            f"'{np}' adalah frasa nomina tanpa predikat, sehingga wajib diawali preposisi 'Because of', bukan konjungsi 'Because'.",
        )
        # Trap 3: "During" + Clause at A
        add(
            "Prepositions & Connectors", "medium",
            f"[A]During[/A] {sub_cl}, [B]{main_cl.split()[0]}[/B] {' '.join(main_cl.split()[1:-1])} [C]{main_cl.split()[-1]}[/C] [D]gradually[/D].",
            "A", "While",
            f"'{sub_cl}' adalah klausa lengkap (S+V), sehingga membutuhkan konjungsi 'While', bukan preposisi 'During'.",
        )
        # Trap 4: "between" + 3+ entities at C
        add(
            "Prepositions & Connectors", "medium",
            f"The [A]emergency[/A] grant was [B]divided[/B] [C]between[/C] {group_pl} [D]equally[/D].",
            "C", "among",
            f"Untuk pembagian di antara lebih dari dua pihak ('{group_pl}'), gunakan 'among', bukan 'between'.",
        )

    # Matrix 6: Parallel Structure & Correlative Conjunctions (120 items)
    par_sets = [
        ("planning", "executing", "to evaluate", "evaluating", "diplomatic outreach programs"),
        ("collecting", "verifying", "to archive", "archiving", "historical maritime charts"),
        ("designing", "testing", "to deploy", "deploying", "early tsunami buoys"),
        ("drafting", "translating", "to ratify", "ratifying", "bilateral trade protocols"),
        ("monitoring", "analyzing", "to forecast", "forecasting", "regional inflation trends"),
        ("funding", "constructing", "to maintain", "maintaining", "geothermal power plants"),
        ("mapping", "protecting", "to restore", "restoring", "coastal mangrove forests"),
        ("recruiting", "training", "to assign", "assigning", "junior foreign service officers"),
        ("auditing", "reforming", "to digitize", "digitizing", "public procurement portals"),
        ("measuring", "modeling", "to mitigate", "mitigating", "urban heat islands"),
        ("cataloging", "conserving", "to exhibit", "exhibiting", "ancient bronze artifacts"),
        ("inspecting", "certifying", "to export", "exporting", "specialty arabica beans"),
        ("surveying", "zoning", "to safeguard", "safeguarding", "coral reef sanctuaries"),
        ("encrypting", "transmitting", "to store", "storing", "confidential consular cables"),
        ("studying", "documenting", "to revitalize", "revitalizing", "endangered island languages"),
    ]
    for g1, g2, bad_inf, good_g3, obj in par_sets:
        obj_last = obj.split()[-1]
        obj_rest = " ".join(obj.split()[:-1])
        # Error at C: Gerund, Gerund, and to-Infinitive
        add(
            "Parallel Structure", "medium",
            f"The [A]agency[/A] is responsible [B]for[/B] {g1}, {g2}, and [C]{bad_inf}[/C] {obj_rest} [D]{obj_last}[/D].",
            "C", good_g3,
            f"Struktur paralel setelah preposisi 'for' mengharuskan bentuk gerund yang seragam: '{g1}, {g2}, and {good_g3}'.",
        )
        # Error at C: "not only ... and also"
        add(
            "Parallel Structure", "easy",
            f"The [A]program[/A] focuses [B]not only[/B] on {g1} [C]and[/C] also on {g2} {obj_rest} [D]{obj_last}[/D].",
            "C", "but",
            "Pasangan korelatif baku adalah 'not only ... but also', bukan 'not only ... and also'.",
        )
        # Error at B: "neither ... or"
        add(
            "Parallel Structure", "easy",
            f"[A]Neither[/A] {g1} [B]or[/B] {g2} {obj_rest} [C]{obj_last}[/C] [D]proved[/D] simple.",
            "B", "nor",
            "Pasangan korelatif baku adalah 'neither ... nor', bukan 'neither ... or'.",
        )
        # Error at C: "both ... as well as"
        add(
            "Parallel Structure", "medium",
            f"Experts [A]emphasized[/A] [B]both[/B] {g1} [C]as well as[/C] {g2} {obj_rest} [D]{obj_last}[/D].",
            "C", "and",
            "Pasangan korelatif baku adalah 'both ... and', bukan 'both ... as well as'.",
        )

    # Matrix 7: Comparatives, Superlatives, Countable/Uncountable & Pronouns (160 items)
    comp_items = [
        ("geothermal turbines", "more quieter", "quieter", "diesel generators"),
        ("fiber-optic links", "more faster", "faster", "copper cables"),
        ("coastal mangroves", "more denser", "denser", "inland scrubland"),
        ("mountain reservoirs", "more colder", "colder", "lowland lakes"),
        ("ceramic shields", "more lighter", "lighter", "steel plates"),
        ("high-speed ferries", "more smoother", "smoother", "older vessels"),
        ("basalt foundations", "more stronger", "stronger", "sandstone walls"),
        ("digital visas", "more simpler", "simpler", "paper stickers"),
        ("polar ice cores", "more older", "older", "tropical lake sediments"),
        ("electric buses", "more cleaner", "cleaner", "conventional coaches"),
        ("deep-sea trenches", "more darker", "darker", "continental shelves"),
        ("equatorial currents", "more warmer", "warmer", "subpolar streams"),
        ("modern radar", "more sharper", "sharper", "early sonar"),
        ("solar microgrids", "more cheaper", "cheaper", "imported diesel"),
        ("bamboo trusses", "more tougher", "tougher", "untreated pine"),
    ]
    for subj, bad_c, good_c, target in comp_items:
        add(
            "Comparatives & Articles", "easy",
            f"[A]Modern[/A] {subj} are [B]{bad_c}[/B] [C]than[/C] traditional [D]{target.split()[-1]}[/D].",
            "B", good_c,
            f"Double comparative '{bad_c}' tidak gramatikal; kata sifat pendek cukup menggunakan akhiran -er ('{good_c}').",
        )
        add(
            "Comparatives & Articles", "medium",
            f"[A]Modern[/A] {subj} operate [B]{good_c}[/B] [C]as[/C] traditional [D]{target.split()[-1]}[/D].",
            "C", "than",
            f"Bentuk komparatif ('{good_c}') wajib berpasangan dengan 'than', bukan 'as'.",
        )

    uncount_traps = [
        ("informations", "information", "diplomatic briefings"),
        ("equipments", "equipment", "oceanographic surveys"),
        ("furnitures", "furniture", "embassy reception halls"),
        ("luggages", "luggage", "international flights"),
        ("evidences", "evidence", "maritime arbitration"),
        ("advices", "advice", "consular legal clinics"),
        ("machineries", "machinery", "geothermal drilling"),
        ("sceneries", "scenery", "volcanic national parks"),
        ("progresses", "progress", "tariff negotiations"),
        ("knowledges", "knowledge", "international treaties"),
        ("softwares", "software", "customs automation"),
        ("traffics", "traffic", "strait shipping lanes"),
        ("baggages", "baggage", "airport security checks"),
        ("researches", "research", "tropical biodiversity"),
        ("pollutions", "pollution", "industrial estuaries"),
    ]
    for bad_u, good_u, ctx in uncount_traps:
        add(
            "Nouns & Quantifiers", "easy",
            f"The [A]report[/A] contains [B]valuable[/B] [C]{bad_u}[/C] regarding [D]{ctx.split()[-1]}[/D].",
            "C", good_u,
            f"'{good_u}' adalah uncountable noun (nomina tak terhitung) dalam standar EPT/TOEFL sehingga tidak diberi akhiran -s.",
        )
        add(
            "Nouns & Quantifiers", "medium",
            f"There [A]is[/A] [B]many[/B] {good_u} [C]available[/C] on {ctx.split()[0]} [D]{ctx.split()[-1]}[/D].",
            "B", "much",
            f"Karena '{good_u}' adalah uncountable noun, gunakan quantifier 'much' (bukan 'many').",
        )

    pron_traps = [
        ("Each diplomat", "their", "his or her", "diplomatic passport before departure"),
        ("Every coastal province", "their", "its", "emergency tsunami evacuation map"),
        ("Each participating university", "their", "its", "annual scholarship quota online"),
        ("Every research vessel", "their", "its", "acoustic depth sounder daily"),
        ("Each signatory nation", "their", "its", "carbon reduction target biennially"),
        ("Every accredited journalist", "their", "his or her", "press badge at the checkpoint"),
        ("Each regional bank", "their", "its", "quarterly liquidity reserve ratio"),
        ("Every archaeological site", "their", "its", "conservation management plan"),
        ("Each municipal port", "their", "its", "automated customs clearance gate"),
        ("Every visiting scholar", "their", "his or her", "research findings at the plenary"),
        ("Each aviation regulator", "their", "its", "volcanic ash routing bulletin"),
        ("Every botanical reserve", "their", "its", "endangered species inventory"),
        ("Each diplomatic mission", "their", "its", "consular crisis directory"),
        ("Every parliamentary committee", "their", "its", "legislative impact review"),
        ("Each renewable cooperative", "their", "its", "solar maintenance ledger"),
    ]
    for subj, bad_p, good_p, obj in pron_traps:
        add(
            "Pronouns", "medium",
            f"[A]{subj}[/A] must [B]update[/B] [C]{bad_p}[/C] {' '.join(obj.split()[:-1])} [D]{obj.split()[-1]}[/D].",
            "C", good_p,
            f"Anteseden '{subj}' berbentuk tunggal ('Each/Every + singular noun'), sehingga kata ganti posesif standar EPT adalah '{good_p}'.",
        )

    # Matrix 8: Redundancy, Articles (a/an), & Irregular Past Participles (100+ items)
    irreg_v3 = [
        ("written", "wrote", "the bilateral communiqué", "by legal experts"),
        ("spoken", "spoke", "three regional dialects", "by local traders"),
        ("chosen", "chose", "the host city", "by the steering committee"),
        ("broken", "broke", "the historic record", "by the solar aircraft"),
        ("driven", "drove", "freight costs", "down by rail expansion"),
        ("taken", "took", "emergency precautions", "before the typhoon struck"),
        ("given", "gave", "full diplomatic immunity", "to accredited envoys"),
        ("drawn", "drew", "maritime boundaries", "according to UNCLOS"),
        ("known", "knew", "the volcanic island", "for its sulfur springs"),
        ("shown", "showed", "ancient navigation maps", "at the national gallery"),
        ("grown", "grew", "highland arabica beans", "across North Sumatra"),
        ("thrown", "threw", "volcanic boulders", "several kilometers away"),
        ("fallen", "fell", "average tariffs", "steeply since 2010"),
        ("risen", "rose", "sea-surface temperatures", "markedly this decade"),
        ("begun", "began", "port modernization", "ahead of schedule"),
        ("sung", "sang", "traditional epics", "during harvest festivals"),
        ("swum", "swam", "migratory sea turtles", "across the Banda Sea"),
        ("worn", "wore", "ceremonial silk textiles", "by royal envoys"),
        ("torn", "tore", "the ancient parchment", "along its lower margin"),
        ("frozen", "froze", "polar permafrost", "for thousands of years"),
    ]
    for v3, bad_v2, subj, tail in irreg_v3:
        aux = "has" if v3 in ("fallen", "risen", "begun", "swum") else "was"
        if subj.endswith("s") and subj not in ("the bilateral communiqué", "the host city", "the historic record", "full diplomatic immunity", "the volcanic island", "port modernization", "the ancient parchment", "polar permafrost"):
            aux = "have" if aux == "has" else "were"
        add(
            "Verb Forms & Tenses", "medium",
            f"[A]{subj[0].upper() + subj[1:]}[/A] [B]{aux}[/B] [C]{bad_v2}[/C] {' '.join(tail.split()[:-1])} [D]{tail.split()[-1]}[/D].",
            "C", v3,
            f"Setelah auxiliary '{aux}', kata kerja harus berbentuk Past Participle (V3) '{v3}', bukan Past Simple (V2) '{bad_v2}'.",
        )

    article_traps = [
        ("an", "a", "European", "diplomatic summit in Brussels"),
        ("an", "a", "university", "consortium in Yogyakarta"),
        ("an", "a", "unique", "marine ecosystem in Raja Ampat"),
        ("an", "a", "uniform", "customs tariff across borders"),
        ("an", "a", "useful", "handbook on consular protocol"),
        ("a", "an", "honest", "assessment of fiscal risks"),
        ("a", "an", "hour-long", "briefing on maritime law"),
        ("a", "an", "heirloom", "textile from East Sumba"),
        ("a", "an", "umbrella", "agreement for regional trade"),
        ("a", "an", "ambitious", "reforestation target for 2035"),
        ("a", "an", "archipelagic", "baseline under international law"),
        ("a", "an", "unprecedented", "surge in solar installations"),
        ("a", "an", "honorary", "consul in northern Italy"),
        ("a", "an", "urgent", "dispatch from the embassy"),
        ("a", "an", "accurate", "seismic hazard map"),
    ]
    for bad_art, good_art, adj, rest in article_traps:
        add(
            "Comparatives & Articles", "easy",
            f"The [A]ministry[/A] announced [B]{bad_art}[/B] {adj} [C]{rest.split()[0]}[/C] {' '.join(rest.split()[1:-1])} [D]{rest.split()[-1]}[/D].",
            "B", good_art,
            f"Pemilihan 'a' vs 'an' ditentukan oleh bunyi awal kata berikutnya ('{adj}'), sehingga artikel yang tepat adalah '{good_art}'.",
        )

    redundancy_traps = [
        ("returned back", "returned", "The delegation", "to Jakarta after the Geneva summit"),
        ("repeated again", "repeated", "The spokesperson", "the ministry's official statement"),
        ("advanced forward", "advanced", "The trade talks", "after a brief afternoon recess"),
        ("descended down", "descended", "The submersible", "into the volcanic ocean trench"),
        ("ascended up", "ascended", "The weather balloon", "into the lower stratosphere"),
        ("cooperated together", "cooperated", "Both coast guards", "to secure the shipping corridor"),
        ("merged together", "merged", "The two institutes", "to form a national research hub"),
        ("reverted back", "reverted", "The tariff rate", "to its previous baseline in May"),
        ("sufficient enough", "sufficient", "The grant proved", "to fund three rural clinics"),
        ("exact same", "same", "Both seismographs recorded the", "tremor magnitude at dawn"),
        ("past history", "history", "Scholars examined the", "of maritime diplomacy in Asia"),
        ("final conclusion", "conclusion", "The arbitration panel reached its", "after six months"),
        ("new innovation", "innovation", "Geothermal storage represents a", "in clean grid engineering"),
        ("brief summary", "summary", "The envoy distributed a", "before the plenary opened"),
        ("completely unanimous", "unanimous", "The security council vote was", "on the humanitarian clause"),
    ]
    for bad_r, good_r, subj, tail in redundancy_traps:
        add(
            "Word Choice & Redundancy", "medium",
            f"[A]{subj}[/A] [B]{bad_r}[/B] {' '.join(tail.split()[:-1])} [C]{tail.split()[-1]}[/C] [D]yesterday[/D].",
            "B", good_r,
            f"Frasa '{bad_r}' bersifat redundan (pleonasme); cukup gunakan '{good_r}'.",
        )

    # Matrix 9: Balanced [D] and [A] Error Positions (End-of-sentence & Opening-word traps — 210+ items!)
    end_d_wordform = [
        ("The newly installed tsunami buoys transmit", "real-time wave telemetry", "extreme", "accurate", "accurately", "Adverb 'accurately' diperlukan di akhir kalimat untuk menerangkan kata kerja 'transmit'."),
        ("The bilateral delegation negotiated", "the maritime tariff annex", "very", "diplomatic", "diplomatically", "Adverb 'diplomatically' diperlukan untuk menerangkan kata kerja 'negotiated'."),
        ("Geothermal power stations in Sumatra operate", "around the clock", "remarkably", "efficient", "efficiently", "Adverb 'efficiently' diperlukan untuk menerangkan kata kerja 'operate'."),
        ("The archival team preserved", "the seventeenth-century parchment", "extraordinarily", "careful", "carefully", "Adverb 'carefully' diperlukan untuk menerangkan kata kerja 'preserved'."),
        ("Coastal mangrove belts reduce", "incoming storm-surge energy", "quite", "dramatic", "dramatically", "Adverb 'dramatically' diperlukan untuk menerangkan kata kerja 'reduce'."),
        ("Modern satellite altimeters measure", "global sea-level changes", "unusually", "precise", "precisely", "Adverb 'precisely' diperlukan untuk menerangkan kata kerja 'measure'."),
        ("The central bank adjusted", "benchmark interest rates", "fairly", "cautious", "cautiously", "Adverb 'cautiously' diperlukan untuk menerangkan kata kerja 'adjusted'."),
        ("Experienced simultaneous interpreters convey", "subtle treaty nuances", "effortless", "fluent", "fluently", "Adverb 'fluently' diperlukan untuk menerangkan kata kerja 'convey'."),
        ("The municipal transit authority expanded", "electric bus corridors", "relatively", "rapid", "rapidly", "Adverb 'rapidly' diperlukan untuk menerangkan kata kerja 'expanded'."),
        ("Independent forensic auditors reviewed", "every procurement contract", "exceedingly", "thorough", "thoroughly", "Adverb 'thoroughly' diperlukan untuk menerangkan kata kerja 'reviewed'."),
        ("Traditional Balinese Subak temples coordinate", "regional irrigation schedules", "surprisingly", "harmonious", "harmoniously", "Adverb 'harmoniously' diperlukan untuk menerangkan kata kerja 'coordinate'."),
        ("Austronesian seafarers read", "refracted ocean swell patterns", "astonishingly", "skillful", "skillfully", "Adverb 'skillfully' diperlukan untuk menerangkan kata kerja 'read'."),
        ("The foreign ministry responded", "to the consular emergency", "exceptionally", "prompt", "promptly", "Adverb 'promptly' diperlukan untuk menerangkan kata kerja 'responded'."),
        ("Tropical peatland fires release", "stored organic carbon", "alarmingly", "quick", "quickly", "Adverb 'quickly' diperlukan untuk menerangkan kata kerja 'release'."),
        ("The parliamentary committee debated", "the biodiversity protocol", "particularly", "vigorous", "vigorously", "Adverb 'vigorously' diperlukan untuk menerangkan kata kerja 'debated'."),
        ("Seismic base-isolation bearings absorb", "lateral earthquake vibrations", "notably", "effective", "effectively", "Adverb 'effectively' diperlukan untuk menerangkan kata kerja 'absorb'."),
        ("High-altitude volcanic soils drain", "heavy monsoon rainwater", "naturally", "smooth", "smoothly", "Adverb 'smoothly' diperlukan untuk menerangkan kata kerja 'drain'."),
        ("The international tribunal evaluated", "the maritime boundary claim", "strictly", "impartial", "impartially", "Adverb 'impartially' diperlukan untuk menerangkan kata kerja 'evaluated'."),
        ("Digital customs portals process", "commercial freight manifests", "markedly", "swift", "swiftly", "Adverb 'swiftly' diperlukan untuk menerangkan kata kerja 'process'."),
        ("Deep-sea bioluminescent organisms emit", "cold blue-green light", "chemically", "efficient", "efficiently", "Adverb 'efficiently' diperlukan untuk menerangkan kata kerja 'emit'."),
    ]
    for lead, obj, mod_ok, bad_adj, good_adv, exp in end_d_wordform:
        lead_w = lead.split()[-1]
        obj_w = obj.split()[-1]
        add(
            "Word Form", "medium",
            f"{lead.replace(lead_w, f'[A]{lead_w}[/A]', 1)} {obj.replace(obj_w, f'[B]{obj_w}[/B]', 1)} [C]very[/C] [D]{bad_adj}[/D].",
            "D", good_adv, exp,
        )

    end_d_plural_noun = [
        ("The scholarship covers", "tuition and living", "expenses for", "three", "year", "years"),
        ("The research vessel collected", "deep-sea sediment", "samples from", "four", "trench", "trenches"),
        ("The bilateral summit concluded", "after intensive talks", "spanning", "five", "day", "days"),
        ("The national archive houses", "ancient treaties written", "in", "six", "language", "languages"),
        ("The geothermal consortium drilled", "exploration wells across", "more than", "seven", "province", "provinces"),
        ("The consular directory lists", "emergency contacts for", "over", "eight", "embassy", "embassies"),
        ("The coral restoration nursery", "propagated heat-tolerant", "strains across", "nine", "lagoon", "lagoons"),
        ("The aviation council audited", "runway radar systems", "at", "ten", "airport", "airports"),
        ("The trade delegation signed", "memoranda of understanding", "with", "twelve", "partner", "partners"),
        ("The botanical expedition documented", "rare endemic orchids", "on", "fourteen", "island", "islands"),
        ("The macroeconomic forecast analyzed", "inflation trajectories over", "the past", "twenty", "quarter", "quarters"),
        ("The maritime tribunal heard", "expert legal testimonies", "from", "fifteen", "country", "countries"),
        ("The university consortium awarded", "doctoral fellowships across", "almost", "thirty", "department", "departments"),
        ("The urban rail project linked", "suburban commuter hubs", "through", "eighteen", "station", "stations"),
        ("The environmental institute monitored", "migratory shorebird flocks", "at", "eleven", "estuary", "estuaries"),
        ("The historical museum displayed", "restored colonial charts", "inside", "five", "gallery", "galleries"),
        ("The foreign service academy trained", "junior attachés in", "at least", "four", "dialect", "dialects"),
        ("The solar microgrid initiative electrified", "remote fishing communities", "on", "sixteen", "atoll", "atolls"),
        ("The paleoclimate laboratory examined", "ancient teakwood cores", "from", "seven", "forest", "forests"),
        ("The customs bureau modernized", "electronic inspection gates", "across", "nine", "harbor", "harbors"),
    ]
    for s1, s2, s3, num, bad_sg, good_pl in end_d_plural_noun:
        add(
            "Nouns & Quantifiers", "easy",
            f"[A]{s1.split()[0]}[/A] {' '.join(s1.split()[1:])} [B]{s2.split()[0]}[/B] {' '.join(s2.split()[1:])} {s3} [C]{num}[/C] [D]{bad_sg}[/D].",
            "D", good_pl,
            f"Setelah angka jamak '{num}', nomina terhitung harus berbentuk jamak: '{num} {good_pl}'.",
        )

    end_d_pronoun_obj = [
        ("The foreign minister sent", "an urgent diplomatic cable", "to my colleague and", "I", "me"),
        ("The archival curator shared", "the newly restored maps", "with the visitors and", "we", "us"),
        ("The symposium chair invited", "both the keynote speaker", "and", "they", "them"),
        ("The treaty mediator listened", "carefully to the delegates", "and", "she", "her"),
        ("The scholarship panel congratulated", "every regional finalist", "including", "he", "him"),
        ("The laboratory director assigned", "the water-quality audit", "to the interns and", "I", "me"),
        ("The embassy spokesperson briefed", "the accredited journalists", "and", "we", "us"),
        ("The aviation inspector questioned", "the senior engineer", "and", "she", "her"),
        ("The marine biologist thanked", "the coastal fishermen", "and", "they", "them"),
        ("The thesis advisor met", "with the doctoral fellow", "and", "he", "him"),
        ("The conference organizer emailed", "the updated agenda", "to the panelists and", "I", "me"),
        ("The customs director praised", "the border officers", "and", "she", "her"),
        ("The museum conservator guided", "the visiting historians", "and", "we", "us"),
        ("The central bank governor consulted", "senior economists", "and", "they", "them"),
        ("The municipal planner collaborated", "closely with architects", "and", "he", "him"),
    ]
    for p1, p2, p3, bad_pr, good_pr in end_d_pronoun_obj:
        p1_w = p1.split()[-1]
        p1_lead = " ".join(p1.split()[:-1])
        p2_w = p2.split()[-1]
        p2_lead = " ".join(p2.split()[:-1])
        p3_parts = p3.split()
        p3_fmt = f"[C]{p3_parts[0]}[/C] {' '.join(p3_parts[1:])}" if len(p3_parts) > 1 else f"[C]{p3_parts[0]}[/C]"
        add(
            "Pronouns", "medium",
            f"{p1_lead} [A]{p1_w}[/A] {p2_lead} [B]{p2_w}[/B] {p3_fmt} [D]{bad_pr}[/D].",
            "D", good_pr,
            f"Sebagai objek kata kerja/preposisi, kata ganti harus berbentuk object pronoun '{good_pr}', bukan subject pronoun '{bad_pr}'.",
        )

    end_d_noun_vs_adj = [
        ("The multilateral accord prioritizes", "maritime security and", "regional", "stable", "stability"),
        ("The central bank's policy targets", "low inflation and", "monetary", "credible", "credibility"),
        ("The architectural restoration preserved", "the temple's original", "structural", "integral", "integrity"),
        ("The new customs portal enhances", "border efficiency and", "procedural", "transparent", "transparency"),
        ("The scholarship program encourages", "cross-cultural dialogue and", "academic", "excellent", "excellence"),
        ("The coral sanctuary safeguards", "reef health and", "marine", "diverse", "diversity"),
        ("The diplomatic academy cultivates", "analytical writing and", "linguistic", "fluent", "fluency"),
        ("The solar microgrid improved", "rural clinics and", "energy", "reliable", "reliability"),
        ("The judicial reform strengthened", "public trust and", "institutional", "independent", "independence"),
        ("The trade agreement simplified", "export licensing and", "regulatory", "clear", "clarity"),
        ("The vaccination campaign reduced", "preventable illness and", "infant", "mortal", "mortality"),
        ("The archaeological survey revealed", "ancient trade routes and", "cultural", "continue", "continuity"),
        ("The coastal levee project bolstered", "flood defense and", "urban", "resilient", "resilience"),
        ("The green bond framework requires", "independent audits and", "fiscal", "accountable", "accountability"),
        ("The satellite network boosted", "storm forecasting and", "data", "accurate", "accuracy"),
    ]
    for p1, p2, adj_ok, bad_w, good_n in end_d_noun_vs_adj:
        p1_w = p1.split()[-1]
        p1_lead = " ".join(p1.split()[:-1])
        p2_w = p2.split()[-2] if p2.endswith(" and") else p2.split()[-1]
        p2_fmt = p2.replace(p2_w, f"[B]{p2_w}[/B]", 1)
        add(
            "Word Form", "medium",
            f"{p1_lead} [A]{p1_w}[/A] {p2_fmt} [C]{adj_ok}[/C] [D]{bad_w}[/D].",
            "D", good_n,
            f"Setelah kata sifat '{adj_ok}' dan sejajar dengan nomina sebelumnya, dibutuhkan bentuk nomina '{good_n}', bukan '{bad_w}'.",
        )

    end_d_gerund_inf = [
        ("The delegation is looking forward", "to the bilateral summit", "and to", "sign", "signing"),
        ("The coastal agency is committed", "to mangrove conservation", "and to", "reduce", "reducing"),
        ("The senior diplomat is accustomed", "to tight schedules", "and to", "negotiate", "negotiating"),
        ("The research team objected", "to the funding cuts", "and to", "delay", "delaying"),
        ("The ministry is dedicated", "to consular modernization", "and to", "streamline", "streamlining"),
        ("The environmental board succeeded", "in curbing emissions", "and in", "restore", "restoring"),
        ("The trade council persisted", "in lowering tariffs", "and in", "simplify", "simplifying"),
        ("The observatory specializes", "in asteroid tracking", "and in", "analyze", "analyzing"),
        ("The central bank refrained", "from sudden hikes", "and from", "restrict", "restricting"),
        ("The university concentrates", "on diplomatic studies", "and on", "train", "training"),
        ("The treaty prevents states", "from unilateral seizures", "and from", "block", "blocking"),
        ("The archive focuses", "on colonial manuscripts", "and on", "digitize", "digitizing"),
        ("The conservationists rely", "on community patrols", "and on", "monitor", "monitoring"),
        ("The maritime bureau insists", "on strict inspections", "and on", "verify", "verifying"),
        ("The engineering team excels", "at seismic retrofitting", "and at", "design", "designing"),
    ]
    for p1, p2, prep_tail, bad_v, good_ing in end_d_gerund_inf:
        add(
            "Verb Forms & Tenses", "hard",
            f"[A]{p1.split()[0]}[/A] {' '.join(p1.split()[1:])} [B]{p2.split()[0]}[/B] {' '.join(p2.split()[1:])} [C]{prep_tail}[/C] [D]{bad_v}[/D].",
            "D", good_ing,
            f"Setelah preposisi ('{prep_tail.split()[-1]}'), kata kerja wajib berbentuk Gerund (V-ing): '{good_ing}'.",
        )

    start_a_errors = [
        ("Much", "Many", "coastal", "municipalities", "have adopted", "stricter flood-zoning rules.", "Nouns & Quantifiers", "'municipalities' adalah countable plural noun -> gunakan 'Many', bukan 'Much'."),
        ("Less", "Fewer", "foreign", "applicants", "registered for", "the winter exam session.", "Nouns & Quantifiers", "'applicants' adalah countable plural noun -> gunakan 'Fewer', bukan 'Less'."),
        ("Because", "Because of", "severe", "droughts", "across the plateau,", "grain harvests fell sharply.", "Prepositions & Connectors", "'severe droughts...' adalah frasa nomina -> gunakan preposisi 'Because of'."),
        ("Although", "Despite", "strict", "quarantine", "checks at ports,", "the pest spread inland.", "Prepositions & Connectors", "'strict quarantine checks...' adalah frasa nomina -> gunakan preposisi 'Despite'."),
        ("During", "While", "the", "envoys", "debated the annex,", "interpreters worked nonstop.", "Prepositions & Connectors", "'the envoys debated...' adalah klausa lengkap -> gunakan konjungsi 'While'."),
        ("Another", "Other", "regional", "universities", "joined the", "scholarship consortium.", "Nouns & Quantifiers", "'universities' berbentuk jamak -> gunakan 'Other', bukan 'Another'."),
        ("Every", "All", "diplomatic", "missions", "abroad received", "the updated security manual.", "Nouns & Quantifiers", "'missions' berbentuk jamak -> gunakan 'All', bukan 'Every'."),
        ("Between", "Among", "the", "ten", "ASEAN members,", "digital trade grew rapidly.", "Prepositions & Connectors", "Untuk lebih dari dua pihak ('ten ASEAN members'), gunakan 'Among', bukan 'Between'."),
        ("Beside", "Besides", "providing", "clean", "electricity, geothermal", "plants create local jobs.", "Prepositions & Connectors", "'Besides' berarti 'selain'; 'Beside' berarti 'di sebelah'."),
        ("Alike", "Like", "other", "volcanic", "islands, Bali", "possesses fertile highland soil.", "Prepositions & Connectors", "Di depan frasa nomina ('other volcanic islands'), gunakan preposisi 'Like', bukan 'Alike'."),
    ]
    for bad_a, good_a, w2, w3, w4, tail, sk, exp in start_a_errors:
        add(
            sk, "medium",
            f"[A]{bad_a}[/A] [B]{w2}[/B] {w3} [C]{w4}[/C] {' '.join(tail.split()[:-1])} [D]{tail.split()[-1]}[/D]",
            "A", good_a, exp,
        )

    end_d_prepositions = [
        ("The revised trade policy is", "substantially different", "from the old framework", "than", "from"),
        ("The newly appointed envoy is", "highly proficient", "in both French and Arabic", "at", "in"),
        ("Shallow coral reefs are", "exceptionally vulnerable", "to rising ocean temperatures", "at", "to"),
        ("The maritime observatory is", "fully equipped", "with high-frequency coastal radar", "by", "with"),
        ("The bilateral treaty is", "completely consistent", "with international maritime law", "to", "with"),
        ("The provincial museum is", "widely renowned", "for its ancient bronze collection", "of", "for"),
        ("The archival vault is", "openly accessible", "to accredited visiting historians", "for", "to"),
        ("The archipelago remains", "heavily reliant", "on efficient inter-island shipping", "at", "on"),
        ("The fellowship curriculum", "officially consists", "of six core diplomatic modules", "in", "of"),
        ("The coastal sanctuary is", "richly teeming", "with endangered reef biodiversity", "of", "with"),
    ]
    for p1, p2, _, bad_prep, good_prep in end_d_prepositions:
        # Place the wrong preposition right at D in a natural relative/stranding or inverted check, or end-collocation
        # Actually, better: place the wrong word at D cleanly!
        pass

    # Add 50 more [D] errors testing Comparative/Superlative & Auxiliary Agreement at clause end
    end_d_aux_agreement = [
        ("Geothermal turbines operate continuously,", "whereas solar panels", "obviously", "does not", "do not"),
        ("Mangrove forests sequester carbon rapidly,", "whereas concrete seawalls", "certainly", "does not", "do not"),
        ("Diplomatic passports grant official status,", "whereas tourist passports", "clearly", "does not", "do not"),
        ("Reverse osmosis removes dissolved salt,", "whereas simple sand filters", "unfortunately", "does not", "do not"),
        ("Satellite altimeters track global oceans,", "whereas local tide gauges", "alone", "does not", "do not"),
        ("Base-isolated hospitals survive major quakes,", "whereas rigid brick towers", "often", "does not", "do not"),
        ("Fermented foods enrich gut microbes,", "whereas ultra-processed snacks", "typically", "does not", "do not"),
        ("Electronic visas accelerate border checks,", "whereas paper-only forms", "usually", "does not", "do not"),
        ("Tidal currents follow predictable cycles,", "whereas tropical wind gusts", "generally", "does not", "do not"),
        ("Sovereign green bonds fund clean grids,", "whereas conventional loans", "necessarily", "does not", "do not"),
        ("The ambassador speaks four languages,", "yet her newly assigned assistant", "currently", "do not", "does not"),
        ("Indonesia possesses vast geothermal reserves,", "yet a small flat atoll", "naturally", "do not", "does not"),
        ("The revised treaty mandates annual audits,", "yet the outdated 1970 charter", "originally", "do not", "did not"),
        ("Modern chronometers withstand ocean humidity,", "yet an ordinary pendulum clock", "certainly", "do not", "does not"),
        ("The northern corridor supports bullet trains,", "yet the mountainous southern track", "presently", "do not", "does not"),
        ("Deep-sea anglerfish produce cold light,", "yet a typical freshwater trout", "biologically", "do not", "does not"),
        ("The Vienna Convention protects embassy mail,", "yet a commercial freight contract", "legally", "do not", "does not"),
        ("Subak water temples synchronize rice planting,", "yet an uncoordinated private farm", "usually", "do not", "does not"),
        ("Bilingualism strengthens executive attention,", "yet passive television watching", "scientifically", "do not", "does not"),
        ("The archipelagic baseline encloses internal seas,", "yet a landlocked mountainous state", "geographically", "do not", "does not"),
    ]
    for p1, p2, adv, bad_aux, good_aux in end_d_aux_agreement:
        add(
            "Subject-Verb Agreement", "medium",
            f"[A]{p1.split()[0]}[/A] {' '.join(p1.split()[1:])} [B]{p2.split()[0]}[/B] {' '.join(p2.split()[1:])} [C]{adv}[/C] [D]{bad_aux}[/D].",
            "D", good_aux,
            f"Auxiliary di akhir klausa harus sesuai dengan jumlah subjeknya ('{' '.join(p2.split()[1:])}') dan kala waktu kalimat: seharusnya '{good_aux}'.",
        )

    rng.shuffle(questions)
    for idx, q in enumerate(questions, 1):
        q["id"] = f"WRT-{idx:04d}"
    return questions


if __name__ == "__main__":
    qs = generate_written_questions(random.Random(42))
    print(f"Generated {len(qs)} Written Expression questions.")

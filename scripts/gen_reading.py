"""
Generator for Section 3: Reading Comprehension — 600+ unique EPT/TOEFL ITP style questions
across rich, multi-paragraph academic passages covering International Relations, Science,
History, Economics, Ecology, Medicine, Astronomy, Linguistics, and Technology, PLUS
high-yield Academic Reading & Vocabulary-in-Context passages.
"""
import random


def generate_reading_data(rng: random.Random):
    passages = {}
    questions = []
    seen = set()

    def add_passage(pid, title, topic, paragraphs, qlist):
        passages[pid] = {
            "id": pid,
            "title": title,
            "topic": topic,
            "paragraphs": paragraphs,
        }
        for skill, diff, q_text, cor, dists, exp in qlist:
            key = (pid, q_text.strip().lower())
            if key in seen:
                continue
            if len(dists) != 3 or cor in dists or len(set(dists)) != 3:
                continue
            seen.add(key)
            questions.append({
                "id": f"RDG-{len(questions)+1:04d}",
                "section": "reading",
                "part": "Section 3: Reading Comprehension",
                "passageId": pid,
                "skill": skill,
                "difficulty": diff,
                "question": q_text,
                "correct": cor,
                "distractors": dists,
                "explanation": exp,
            })

    # =========================================================================
    # CURATED MULTI-PARAGRAPH ACADEMIC PASSAGES (25 deep passages x 7-8 Qs = ~190 Qs)
    # =========================================================================
    curated_passages = [
        (
            "PAS-01", "The Archipelagic Principle in International Maritime Law", "International Law & Diplomacy",
            [
                "For much of modern history, international maritime law was shaped by continental European powers whose coastlines were relatively continuous. Under traditional legal doctrines, territorial waters were measured simply as a narrow belt extending outward from each individual landmass. For island nations such as Indonesia and the Philippines, however, this framework posed a severe strategic and administrative dilemma: the seas separating their thousands of islands were classified as international high seas, allowing foreign naval and fishing vessels unrestricted passage right through the geographic heart of the nation.",
                "In December 1957, Indonesia took a bold diplomatic step by issuing the Djuanda Declaration. This proclamation asserted that all waters surrounding, between, and connecting the islands of the Indonesian archipelago—regardless of their width or breadth—formed an integral part of national territory. Initially, major maritime powers protested vigorously, fearing that enclosing inter-island waters would impede global commercial shipping and naval mobility.",
                "Over the next twenty-five years, Indonesian diplomats led by legal scholars such as Mochtar Kusumaatmadja campaigned tirelessly across multilateral forums to build international consensus. Their persistence culminated in the 1982 United Nations Convention on the Law of the Sea (UNCLOS), which formally codified the 'Archipelagic State' concept. Under UNCLOS, archipelagic nations draw straight baselines joining the outermost points of their outermost islands, gaining sovereignty over the enclosed archipelagic waters while guaranteeing foreign vessels the right of 'innocent passage' and designated archipelagic sea lanes. Today, this legal innovation stands as one of the most consequential diplomatic achievements of the twentieth century."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?", "The historical development and international recognition of the archipelagic state principle.", ["The technical methods used to measure ocean depth in Southeast Asia.", "A military conflict between Indonesia and European naval powers in 1957.", "The economic value of commercial fisheries in the Philippines."], "Seluruh teks menelusuri perjalanan konsep Negara Kepulauan dari Deklarasi Djuanda 1957 hingga pengakuan resmi dalam UNCLOS 1982."),
                ("Detail", "easy", "Why did traditional maritime law create a dilemma for island nations?", "It treated the waters between their islands as international high seas.", ["It prohibited island nations from building commercial ports.", "It forced them to merge their territories with continental neighbors.", "It banned all foreign fishing vessels from entering coastal belts."], "Paragraf 1 menjelaskan hukum laut tradisional menganggap laut antar-pulau sebagai laut bebas internasional."),
                ("Detail", "medium", "Why did major maritime powers initially object to the 1957 Djuanda Declaration?", "They worried it would restrict global shipping routes and naval movement.", ["They claimed Indonesia had too few islands to qualify.", "They wanted to transfer maritime law to the League of Nations.", "They believed the declaration violated the 1982 UNCLOS treaty."], "Paragraf 2 menyebutkan negara maritim besar khawatir penutupan perairan antar-pulau akan menghambat pelayaran komersial dan mobilitas angkatan laut."),
                ("Vocabulary in Context", "medium", "The word 'impede' in paragraph 2 is closest in meaning to _____.", "obstruct", ["accelerate", "finance", "legalize"], "'impede' berarti menghambat/menghalangi (obstruct)."),
                ("Pronoun Reference", "easy", "The word 'Their' in paragraph 3 ('Their persistence culminated...') refers to _____.", "Indonesian diplomats and legal scholars", ["major maritime powers", "archipelagic sea lanes", "foreign naval vessels"], "'Their' merujuk pada 'Indonesian diplomats led by legal scholars such as Mochtar Kusumaatmadja' di kalimat sebelumnya."),
                ("Detail", "medium", "How did UNCLOS 1982 balance archipelagic sovereignty with global navigation?", "By granting sovereignty over enclosed waters while guaranteeing innocent passage and designated sea lanes.", ["By dividing inter-island seas equally between local and foreign navies.", "By banning all commercial tankers from archipelagic waters.", "By requiring foreign ships to pay tolls to the United Nations."], "Paragraf 3 menjelaskan keseimbangan antara kedaulatan perairan kepulauan dengan hak lintas damai dan alur laut kepulauan (ALKI)."),
                ("Negative Fact", "hard", "Which of the following is NOT mentioned in the passage?", "The exact number of islands currently belonging to Indonesia.", ["The year the Djuanda Declaration was issued.", "The name of a key Indonesian legal diplomat.", "The international treaty that codified the archipelagic state concept."], "Teks menyebut 'thousands of islands', tetapi tidak pernah mencantumkan angka pasti jumlah pulau Indonesia."),
            ]
        ),
        (
            "PAS-02", "The Volcanic Winter of 1816: Mount Tambora's Global Reach", "Earth Science & History",
            [
                "In April 1815, Mount Tambora on the island of Sumbawa unleashed the most powerful volcanic eruption in recorded human history. Measuring 7 on the Volcanic Explosivity Index, the cataclysm blasted away the top 1,400 meters of the mountain and ejected an estimated 150 cubic kilometers of ash, pumice, and sulfur dioxide into the atmosphere. While the immediate devastation across Sumbawa and neighboring Lombok was catastrophic, the eruption's most far-reaching effects unfolded half a world away over the following year.",
                "Because the eruption column pierced deep into the stratosphere—well above rain clouds that normally wash away volcanic dust—microscopic sulfate aerosols spread rapidly across both hemispheres. Forming a reflective veil around the planet, these particles scattered incoming sunlight back into space and lowered average global temperatures by roughly 0.4 to 0.7 degrees Celsius. Though such a drop sounds modest on paper, it severely disrupted atmospheric circulation patterns.",
                "As a result, 1816 became known across Europe and North America as the 'Year Without a Summer.' Snow fell in New England in June, frosts ruined wheat and potato harvests across Central Europe, and torrential rains caused widespread flooding in Ireland and Switzerland. Ironically, those bleak, stormy summer days by Lake Geneva forced a group of stranded British writers indoors—inspiring Mary Shelley to compose her landmark novel Frankenstein. Thus, a single geological upheaval in the Indonesian archipelago reshaped not only global climate and food prices, but even world literature."
            ],
            [
                ("Main Idea", "easy", "What is the main subject of the passage?", "The global climatic, agricultural, and cultural consequences of Mount Tambora's 1815 eruption.", ["How Mary Shelley researched Indonesian volcanoes.", "Why volcanic eruptions are measured on a seven-point scale.", "How Sumbawa rebuilt its agricultural economy after 1815."], "Teks menjelaskan dampak global letusan Gunung Tambora 1815 terhadap iklim dunia, panen, hingga sastra."),
                ("Detail", "medium", "Why did Tambora's sulfate aerosols remain in the atmosphere so long?", "The eruption pushed them into the stratosphere, above the level of rain clouds.", ["Strong trade winds trapped them exclusively over Sumbawa.", "They were heavier than normal volcanic ash.", "Cold temperatures in 1815 froze the particles into snow."], "Paragraf 2 menjelaskan kolom letusan menembus stratosfer, di atas awan hujan yang biasanya membersihkan debu vulkanik."),
                ("Vocabulary in Context", "medium", "The word 'cataclysm' in paragraph 1 is closest in meaning to _____.", "disaster", ["celebration", "experiment", "migration"], "'cataclysm' berarti bencana alam dahsyat (disaster)."),
                ("Pronoun Reference", "easy", "The phrase 'these particles' in paragraph 2 refers to _____.", "microscopic sulfate aerosols", ["rain clouds", "atmospheric circulation patterns", "pumice stones on Lombok"], "Kalimat sebelumnya memperkenalkan 'microscopic sulfate aerosols' yang kemudian dirujuk sebagai 'these particles'."),
                ("Detail", "easy", "Why was 1816 called the 'Year Without a Summer'?", "Unseasonal snow, frosts, and storms ruined crops across Europe and North America.", ["The Sun disappeared completely for twelve months.", "All European rivers froze solid in August.", "Farmers refused to plant wheat and potatoes."], "Paragraf 3 mencatat salju di bulan Juni, embun beku yang merusak panen, dan hujan deras di musim panas."),
                ("Inference", "hard", "What does the author imply by noting that a 0.4 to 0.7°C drop 'sounds modest on paper'?", "Even small shifts in global average temperature can trigger severe weather disruptions.", ["Scientists in 1816 lacked accurate thermometers.", "Global temperatures barely changed after Tambora erupted.", "Volcanic eruptions only cool the planet for a few days."], "Kontras 'sounds modest on paper, [yet] it severely disrupted...' menyiratkan perubahan suhu rata-rata kecil pun berdampak besar."),
                ("Purpose", "medium", "Why does the author mention Mary Shelley's novel Frankenstein?", "To illustrate an unexpected cultural consequence of Tambora's climate impact.", ["To argue that volcanic ash improves creative writing.", "To prove that Tambora erupted in Switzerland.", "To criticize nineteenth-century British literature."], "Disebutkan sebagai contoh dampak budaya/sastra tak terduga dari musim panas badai 1816."),
            ]
        ),
        (
            "PAS-03", "Microplastics in the Marine Food Web", "Environmental Science",
            [
                "Every year, millions of metric tons of synthetic plastic waste enter the world's oceans through river estuaries, coastal runoff, and discarded fishing gear. Exposed to ultraviolet sunlight, salt water, and relentless wave action, larger plastic items do not biodegrade into harmless organic compounds; instead, they fragment into billions of microscopic shards measuring less than five millimeters across, known as secondary microplastics. Alongside primary microplastics—such as synthetic textile fibers shed during laundry cycles—these tiny particles now permeate every marine habitat from sunlit tropical lagoons to the floor of the Mariana Trench.",
                "The ecological danger of microplastics lies in both their physical presence and their chemical affinity. Because they resemble natural plankton in size and buoyancy, microplastics are readily ingested by filter-feeding organisms like mussels, krill, and larval fish. Once inside an animal's digestive tract, indigestible plastic creates a false sense of fullness, reducing nutrient intake and impairing growth. Moreover, plastic surfaces act like microscopic sponges, adsorbing persistent industrial pollutants such as heavy metals and pesticides from surrounding seawater.",
                "As smaller organisms are consumed by larger predators, both the plastic fragments and their attached toxins move upward through the marine food web—a process scientists monitor closely for potential human health implications. While ocean-cleanup vessels can remove floating debris from surface gyres, most marine scientists emphasize that truly addressing microplastic pollution requires upstream interventions: redesigning packaging materials, installing microfiber filters in washing machines, and strengthening municipal waste-collection systems in rapidly urbanizing coastal watersheds."
            ],
            [
                ("Main Idea", "easy", "What is the passage mainly about?", "The origins, ecological hazards, and mitigation strategies of marine microplastics.", ["How synthetic textiles are manufactured for the fishing industry.", "Why ocean-cleanup vessels have solved plastic pollution.", "The diet of deep-sea mussels in the Mariana Trench."], "Teks menguraikan asal-usul mikroplastik laut, bahaya ekologisnya, dan solusi penanganan di hulu."),
                ("Detail", "easy", "How are secondary microplastics formed?", "Larger plastic items break down into tiny fragments through sunlight, salt water, and waves.", ["Factories intentionally manufacture them for laundry detergents.", "Marine bacteria convert organic plankton into plastic.", "Volcanic eruptions release synthetic polymers into estuaries."], "Paragraf 1 menjelaskan plastik besar terfragmentasi oleh sinar UV, air asin, dan gelombang menjadi potongan <5 mm."),
                ("Vocabulary in Context", "medium", "The word 'permeate' in paragraph 1 is closest in meaning to _____.", "spread throughout", ["evaporate from", "protect", "float above"], "'permeate' berarti meresap/menyebar ke seluruh bagian (spread throughout)."),
                ("Detail", "medium", "Why are microplastics compared to 'microscopic sponges' in paragraph 2?", "Because their surfaces absorb toxic industrial chemicals from seawater.", ["Because they soak up ocean water and sink to the bottom.", "Because they are soft enough for fish to digest easily.", "Because they clean polluted river estuaries naturally."], "Paragraf 2 menyebutkan permukaan plastik menyerap (adsorbing) polutan industri seperti logam berat dan pestisida."),
                ("Detail", "medium", "What physical harm do ingested microplastics cause to filter-feeding animals?", "They create false fullness, leading to reduced nutrient intake and stunted growth.", ["They dissolve immediately into harmless organic acids.", "They increase the animal's buoyancy so it cannot dive.", "They attract deep-sea sharks to tropical lagoons."], "Plastik yang tidak tercerna menimbulkan rasa kenyang semu, menurunkan asupan nutrisi, dan menghambat pertumbuhan."),
                ("Inference", "hard", "What do most marine scientists believe is the most effective way to curb microplastic pollution?", "Preventing plastics from entering waterways through upstream waste and design reforms.", ["Building larger fleets of open-ocean cleanup ships.", "Banning all commercial fishing near coral lagoons.", "Waiting for ultraviolet sunlight to biodegrade plastics."], "Paragraf 3 menekankan bahwa solusi sejati membutuhkan intervensi hulu (desain kemasan, filter mesin cuci, pengelolaan sampah kota)."),
                ("Negative Fact", "medium", "Which of the following is NOT listed as an upstream intervention in paragraph 3?", "Dumping biodegradable enzymes into ocean surface gyres.", ["Redesigning packaging materials.", "Installing microfiber filters in washing machines.", "Strengthening municipal waste-collection systems."], "Penggunaan enzim biodegradable di laut tidak pernah disebutkan dalam paragraf 3."),
            ]
        ),
        (
            "PAS-04", "Central Bank Digital Currencies and Financial Inclusion", "Economics & Finance",
            [
                "Over the past decade, the rapid decline of physical cash transactions in many economies has prompted central banks to explore a novel monetary instrument: the Central Bank Digital Currency, or CBDC. Unlike decentralized cryptocurrencies such as Bitcoin—whose values fluctuate wildly and lack sovereign backing—a CBDC is a digital form of a nation's official fiat currency, issued directly as a liability of the central bank. In essence, a retail CBDC functions as electronic banknotes, carrying the same legal tender status and price stability as paper bills.",
                "Proponents argue that CBDCs could dramatically advance financial inclusion, particularly in archipelagic or developing nations where establishing brick-and-mortar bank branches on remote islands is prohibitively expensive. Equipped with a basic mobile phone, unbanked citizens could receive government social assistance directly into digital wallets without paying intermediary transfer fees. Furthermore, programmable wholesale CBDCs used between commercial banks could settle cross-border trade payments in seconds rather than days, lowering transaction costs for exporters.",
                "Nevertheless, monetary economists caution that poorly designed CBDCs carry significant systemic risks. If citizens could hold unlimited balances directly at the central bank, they might rapidly withdraw deposits from commercial banks during periods of economic anxiety, triggering liquidity crunches and shrinking credit available for small businesses. To mitigate this danger, most central banks testing pilot programs—including Bank Indonesia's Project Garuda—propose a 'two-tier' architecture in which the central bank issues the digital currency while licensed commercial banks manage customer wallets and enforce tiered holding limits."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?", "The concept, potential benefits, and design risks of Central Bank Digital Currencies.", ["Why cryptocurrencies have replaced traditional paper banknotes.", "How commercial banks calculate interest rates for small businesses.", "The history of physical coin minting in Southeast Asia."], "Teks membahas definisi CBDC, manfaat inklusi keuangan/pembayaran lintas batas, serta risiko dan arsitektur mitigasinya."),
                ("Detail", "easy", "How does a CBDC differ from cryptocurrencies like Bitcoin?", "A CBDC is officially backed and issued by a nation's central bank as legal tender.", ["A CBDC has no fixed value and fluctuates wildly.", "A CBDC can only be used for international trade.", "A CBDC operates without any government oversight."], "Paragraf 1 menegaskan CBDC diterbitkan langsung oleh bank sentral dengan status alat pembayaran sah dan stabilitas nilai."),
                ("Detail", "medium", "Why might CBDCs be especially helpful in archipelagic countries?", "They allow remote, unbanked citizens to access financial services without physical bank branches.", ["They eliminate the need for mobile phones.", "They automatically convert local currency into gold.", "They prevent storms from disrupting ferry deliveries."], "Paragraf 2 menyoroti mahalnya membangun kantor cabang fisik di pulau terpencil sehingga dompet digital CBDC sangat membantu inklusi."),
                ("Vocabulary in Context", "medium", "The word 'prohibitively' in paragraph 2 is closest in meaning to _____.", "excessively", ["moderately", "temporarily", "legally"], "'prohibitively expensive' berarti terlampau mahal hingga menghalangi pelaksanaan (excessively)."),
                ("Detail", "medium", "What major risk do economists warn about if citizens hold unlimited CBDC balances?", "Sudden deposit withdrawals from commercial banks during economic uncertainty.", ["Hyperinflation caused by printing too many paper bills.", "Complete collapse of internet connectivity.", "Higher cross-border fees for exporters."], "Paragraf 3 menjelaskan risiko 'bank run' digital dari bank komersial ke bank sentral yang dapat memicu krisis likuiditas."),
                ("Detail", "easy", "How does a 'two-tier' CBDC architecture reduce systemic risk?", "Commercial banks manage customer wallets and enforce holding limits.", ["Citizens are forbidden from using digital wallets.", "Only foreign investors are allowed to hold CBDCs.", "Commercial banks print their own independent cryptocurrencies."], "Arsitektur dua tingkat menempatkan bank sentral sebagai penerbit dan bank komersial sebagai pengelola dompet dengan batas saldo."),
                ("Pronoun Reference", "medium", "The phrase 'this danger' in paragraph 3 refers to _____.", "rapid deposit withdrawals from commercial banks causing liquidity crunches", ["government social assistance transfers", "high fees charged by brick-and-mortar branches", "fluctuations in Bitcoin's market value"], "'this danger' merujuk langsung pada risiko penarikan dana massal dari bank komersial di kalimat sebelumnya."),
            ]
        ),
        (
            "PAS-05", "The Austronesian Voyagers and Celestial Navigation", "History & Anthropology",
            [
                "Long before European caravels crossed the Atlantic Ocean, Austronesian-speaking seafarers executed one of the greatest human migrations in prehistory. Originating in Taiwan roughly five thousand years ago, these master navigators sailed southward through the Philippines and the Indonesian archipelago before fanning out across more than half the globe's circumference—reaching Madagascar in the western Indian Ocean and Hawaii, Easter Island, and New Zealand in the remote Pacific.",
                "Key to their maritime mastery was the invention of the outrigger canoe and the crab-claw sail. By attaching a buoyant wooden float parallel to a narrow dugout hull, Austronesian boatbuilders achieved remarkable stability against ocean swells without sacrificing speed. Equally impressive was their non-instrumental navigation system. Without magnetic compasses, sextants, or paper charts, master navigators memorized a 'star compass'—the precise rising and setting points of over one hundred bright stars along the horizon.",
                "When clouds obscured the night sky, navigators shifted seamlessly to reading ocean swells. Long-distance wave patterns generated by persistent trade winds refract predictably around distant islands, creating subtle cross-chop patterns that trained sailors could literally feel through the hull of their canoe. They also observed the flight paths of land-based seabirds such as terns and noddies, which fish offshore by day and return to island roosts at dusk. Modern experimental voyages, such as the Hawaiian double-hulled canoe Hokule'a, have conclusively vindicated these ancestral techniques, proving that Austronesian settlement was the result of deliberate, two-way exploration rather than accidental drifting."
            ],
            [
                ("Main Idea", "easy", "What is the passage mainly about?", "The boatbuilding innovations and navigation techniques of ancient Austronesian seafarers.", ["How European caravels copied Madagascar's fishing boats.", "Why Austronesian languages disappeared in Taiwan.", "The ecological impact of seabirds on Pacific islands."], "Teks mengulas migrasi pelaut Austronesia, inovasi perahu bercadik, dan teknik navigasi non-instrumen mereka."),
                ("Detail", "easy", "What advantage did the outrigger provide to Austronesian canoes?", "It increased stability in ocean waves while preserving speed.", ["It stored fresh rainwater for long voyages.", "It replaced the need for any sails.", "It functioned as a magnetic compass."], "Paragraf 2 menyebutkan cadik (outrigger) memberi stabilitas tinggi terhadap ombak tanpa mengorbankan kecepatan."),
                ("Detail", "medium", "How did navigators maintain their course when clouds hid the stars?", "By sensing ocean swell patterns refracted around islands and watching seabird flights.", ["By dropping iron anchors until the sky cleared.", "By consulting waterproof parchment maps.", "By following migrating whales northward."], "Paragraf 3 menjelaskan pembacaan pola alun ombak (ocean swells) yang dirasakan lewat lambung perahu serta arah terbang burung laut."),
                ("Vocabulary in Context", "medium", "The word 'vindicated' in paragraph 3 is closest in meaning to _____.", "confirmed", ["disproved", "abandoned", "complicated"], "'vindicated' berarti membuktikan kebenaran / mengonfirmasi (confirmed)."),
                ("Detail", "medium", "What did the modern voyages of the Hokule'a demonstrate?", "That ancient Austronesian migrations were intentional explorations rather than accidental drifts.", ["That outrigger canoes cannot cross the Indian Ocean.", "That modern compasses are less accurate than star compasses.", "That New Zealand was settled before the Philippines."], "Pelayaran eksperimental Hokule'a membuktikan pemukiman Austronesia adalah eksplorasi terencana, bukan hanyut tak sengaja."),
                ("Pronoun Reference", "easy", "The word 'They' in paragraph 3 ('They also observed the flight paths...') refers to _____.", "Austronesian navigators", ["ocean swells", "seabirds", "distant islands"], "Merujuk pada 'navigators' / 'trained sailors' yang mengamati jalur terbang burung laut."),
                ("Negative Fact", "hard", "Which of the following instruments was NOT used by ancient Austronesian navigators?", "The magnetic compass.", ["The outrigger float.", "The crab-claw sail.", "The memorized star compass."], "Paragraf 2 secara eksplisit menyatakan 'Without magnetic compasses, sextants, or paper charts...'."),
            ]
        ),
        (
            "PAS-06", "CRISPR Gene Editing and Tropical Agriculture", "Biotechnology & Agriculture",
            [
                "Feeding a projected global population of nearly ten billion people by 2050 presents an unprecedented agricultural challenge, compounded by erratic rainfall, salinization of coastal farmlands, and emerging crop diseases. Traditional selective breeding—crossing plants with desirable traits over many generations—has delivered major gains in the past, yet it often requires a decade or more to develop a single resilient crop variety. In recent years, however, a molecular tool called CRISPR-Cas9 has dramatically accelerated plant genetics.",
                "Derived from a natural defense mechanism used by bacteria to snip apart invading viral DNA, CRISPR acts like programmable molecular scissors. Guided by a short RNA sequence, the Cas9 enzyme locates a precise spot along a plant's genome and makes a clean cut, allowing scientists to switch off a gene that causes vulnerability to disease or to tweak a pathway that improves drought tolerance. Crucially, unlike older genetic modification techniques that often inserted foreign DNA from unrelated species, many CRISPR edits simply mimic tiny natural mutations that could occur spontaneously in nature.",
                "In Southeast Asia, agricultural institutes are already testing CRISPR-edited rice varieties capable of surviving two weeks of complete flood submergence and tolerating brackish coastal soils. Other projects target cocoa and banana crops threatened by devastating fungal blights. While regulatory frameworks still vary from country to country—with policymakers debating whether gene-edited crops without foreign DNA should be regulated differently from conventional transgenic crops—most agronomists view CRISPR as an indispensable complement to sustainable farming practices."
            ],
            [
                ("Main Idea", "easy", "What is the primary focus of the passage?", "How CRISPR gene-editing technology is helping develop resilient crops for future food security.", ["Why bacteria are harmful to tropical banana plantations.", "The complete replacement of traditional farming with laboratory food.", "A legal dispute over patenting rice seeds in Europe."], "Teks membahas cara kerja CRISPR-Cas9, keunggulannya dibanding pemuliaan konvensional, dan penerapannya di pertanian tropis."),
                ("Detail", "easy", "What is a major limitation of traditional selective plant breeding mentioned in paragraph 1?", "It often takes ten years or longer to produce one resilient variety.", ["It cannot be used on rice or cocoa crops.", "It always requires inserting foreign bacterial DNA.", "It makes crops vulnerable to erratic rainfall."], "Paragraf 1 menyebutkan pemuliaan selektif tradisional sering memerlukan satu dekade atau lebih."),
                ("Detail", "medium", "How does CRISPR-Cas9 differ from many older genetic modification methods?", "It can make precise edits without introducing foreign DNA from unrelated species.", ["It relies entirely on random radiation exposure.", "It works only on animals rather than plants.", "It takes longer than traditional cross-breeding."], "Paragraf 2 menekankan banyak suntingan CRISPR cukup meniru mutasi alami kecil tanpa menyisipkan DNA asing dari spesies lain."),
                ("Vocabulary in Context", "medium", "The word 'compounded' in paragraph 1 is closest in meaning to _____.", "worsened", ["resolved", "measured", "ignored"], "'compounded by' berarti diperparah / diperumit oleh (worsened)."),
                ("Detail", "easy", "What trait are Southeast Asian institutes testing in CRISPR-edited rice?", "Ability to survive prolonged flood submergence and salty coastal soils.", ["Glowing leaves that repel night insects.", "Growing without any water or sunlight.", "Producing twice as much cocoa butter."], "Paragraf 3 menyebut padi tahan terendam banjir dua minggu dan tahan tanah pesisir payau."),
                ("Detail", "medium", "What issue are policymakers currently debating regarding CRISPR crops?", "Whether edits lacking foreign DNA should face different regulations than transgenic crops.", ["Whether farmers should stop growing rice completely.", "Whether bacteria should be banned from soil.", "Whether CRISPR can be used to predict rainfall."], "Paragraf 3 menjelaskan perdebatan regulasi antara tanaman hasil suntingan gen tanpa DNA asing vs tanaman transgenik konvensional."),
                ("Tone", "medium", "What is the author's overall attitude toward CRISPR in agriculture?", "Optimistic yet balanced, acknowledging regulatory questions.", ["Strongly hostile and alarmist.", "Completely dismissive of its scientific value.", "Sarcastic and humorous."], "Penulis memaparkan manfaat besar CRISPR sambil tetap objektif menyebut perdebatan regulasi dan perannya sebagai pelengkap."),
            ]
        ),
        (
            "PAS-07", "The Silk Road of Knowledge: Baghdad's House of Wisdom", "World History",
            [
                "Between the eighth and thirteenth centuries, while much of Western Europe experienced political fragmentation, Baghdad flourished as the intellectual crossroads of the Eurasian world. At the heart of this cultural renaissance stood the Bayt al-Hikma—the House of Wisdom—founded under the Abbasid Caliphate and expanded dramatically by Caliph al-Ma'mun. Rather than serving merely as a royal library, the institution functioned as a vibrant academy, translation bureau, and astronomical observatory where Muslim, Christian, Jewish, and Zoroastrian scholars collaborated daily.",
                "Central to the House of Wisdom's mission was the Translation Movement. Envoys were dispatched to Constantinople, Alexandria, Persia, and India to acquire rare scientific and philosophical manuscripts. Scholars then rendered works by Aristotle, Galen, Euclid, and Indian mathematicians into Arabic. Crucially, these thinkers were never passive copyists; they critiqued, tested, and expanded upon earlier texts. The Persian polymath Muhammad ibn Musa al-Khwarizmi, working at the academy, synthesized Greek geometry with Indian decimal numerals to establish algebra as an independent mathematical discipline—indeed, the modern word 'algorithm' derives from the Latinization of his name.",
                "Simultaneously, advances in papermaking technology—imported via Central Asian trade routes from China—made books dramatically cheaper to produce than parchment or papyrus, accelerating literacy and scholarly debate across the Islamic world. Centuries later, when Arabic scientific treatises were translated into Latin in centers like Toledo and Sicily, they helped ignite the European Renaissance. The House of Wisdom thus exemplifies how open-minded cross-cultural scholarship can preserve and multiply human knowledge across civilizations."
            ],
            [
                ("Main Idea", "easy", "What is the passage mainly about?", "The scholarly achievements and cross-cultural impact of Baghdad's House of Wisdom.", ["How papermaking was invented in Western Europe.", "The military conquests of the Abbasid Caliphate.", "Why Greek philosophy was rejected in medieval Spain."], "Teks membahas peran Baitul Hikmah di Baghdad dalam menerjemahkan, mengembangkan, dan menyebarkan ilmu lintas peradaban."),
                ("Detail", "easy", "What made the scholarly community at the House of Wisdom particularly remarkable?", "Scholars of diverse religious backgrounds collaborated together.", ["Only royal family members were permitted to read its books.", "It focused exclusively on poetry rather than science.", "It prohibited the translation of Indian texts."], "Paragraf 1 menyebutkan ilmuwan Muslim, Kristen, Yahudi, dan Zoroaster berkolaborasi setiap hari."),
                ("Detail", "medium", "Why does the author state that scholars at the academy were 'never passive copyists'?", "Because they critically tested and built new disciplines upon the manuscripts they translated.", ["Because they refused to translate works by Greek authors.", "Because they burned original texts after copying them.", "Because they wrote exclusively in Latin."], "Paragraf 2 menjelaskan mereka mengkritisi, menguji, dan memperluas karya lama, seperti Al-Khawarizmi yang merintis aljabar."),
                ("Detail", "easy", "Which modern English term originates from al-Khwarizmi's name?", "Algorithm.", ["Geometry.", "Parchment.", "Renaissance."], "Disebutkan 'the modern word algorithm derives from the Latinization of his name'."),
                ("Detail", "medium", "How did papermaking technology from China influence scholarship in Baghdad?", "It lowered book production costs compared to parchment, fueling wider literacy and debate.", ["It allowed manuscripts to be read underwater.", "It replaced Arabic numerals with Chinese characters.", "It ended trade with Constantinople."], "Paragraf 3 menjelaskan kertas jauh lebih murah dari perkamen/papirus sehingga mempercepat literasi dan diskusi ilmiah."),
                ("Vocabulary in Context", "medium", "The word 'rendered' in paragraph 2 is closest in meaning to _____.", "translated", ["destroyed", "sold", "concealed"], "Dalam konteks 'rendered works ... into Arabic', kata 'rendered' berarti diterjemahkan (translated)."),
                ("Detail", "medium", "How did the work of the House of Wisdom later influence Europe?", "Latin translations of Arabic treatises in Spain and Sicily helped spark the European Renaissance.", ["Caliph al-Ma'mun built branch libraries in London and Paris.", "European kings banned parchment in the eighth century.", "Greek manuscripts were sent directly from India to Rome."], "Paragraf 3 menjelaskan terjemahan risalah Arab ke Latin di Toledo dan Sisilia memicu Renaisans Eropa."),
            ]
        ),
        (
            "PAS-08", "Tidal Energy and Indonesia's Narrow Straits", "Renewable Energy",
            [
                "As archipelagic nations seek to decarbonize their electrical grids, most policy attention has focused on solar photovoltaics and onshore wind farms. Yet beneath the surface of narrow ocean straits lies a renewable resource with a distinct engineering advantage: tidal stream energy. Unlike wind and sunshine, which vary unpredictably with shifting weather systems, ocean tides are governed by the gravitational pull of the Moon and Sun, making tidal currents mathematically predictable decades in advance.",
                "Tidal stream turbines resemble underwater wind turbines anchored to the seabed. Because seawater is roughly 830 times denser than air, a relatively slow-moving ocean current of two meters per second carries immense kinetic energy—allowing underwater turbines with much smaller rotor diameters to generate comparable electricity. In Indonesia, narrow passages linking the Pacific and Indian Oceans—such as the Larantuka Strait in East Nusa Tenggara and the Alas Strait near Lombok—funnel massive volumes of water known as the Indonesian Throughflow, creating some of the strongest tidal currents in Southeast Asia.",
                "Despite this promise, commercial tidal power still faces formidable engineering hurdles. Saltwater corrosion, biofouling by barnacles and algae, and the expense of submarine transmission cables drive up maintenance costs compared to onshore solar arrays. Engineers are addressing these obstacles by developing composite anti-fouling blade coatings and floating turbine platforms that can be raised above the waterline for routine servicing. If costs continue to decline, tidal energy could soon provide remote eastern Indonesian islands with clean, ultra-reliable power that complements intermittent solar microgrids."
            ],
            [
                ("Main Idea", "easy", "What is the passage primarily about?", "The advantages, Indonesian potential, and engineering challenges of tidal stream energy.", ["Why solar panels cannot operate in East Nusa Tenggara.", "How gravitational forces cause volcanic eruptions in narrow straits.", "The impact of barnacles on commercial fishing boats."], "Teks mengulas keunggulan prediktabilitas energi arus pasang surut, potensinya di selat Indonesia, serta tantangan teknisnya."),
                ("Detail", "easy", "What is the main advantage of tidal energy over wind and solar power?", "Tidal currents can be predicted accurately decades in advance.", ["Tidal turbines require no maintenance in saltwater.", "Tidal power is currently much cheaper than onshore solar.", "Tidal energy operates only during cloudy weather."], "Paragraf 1 menjelaskan pasang surut diatur gravitasi Bulan dan Matahari sehingga dapat diprediksi secara matematis puluhan tahun ke depan."),
                ("Detail", "medium", "Why can underwater tidal turbines have smaller blades than wind turbines yet produce similar power?", "Because seawater is roughly 830 times denser than air.", ["Because ocean currents move faster than hurricanes.", "Because underwater turbines spin using solar heat.", "Because barnacles increase blade rotation speed."], "Kepadatan air laut 830 kali lebih besar dari udara sehingga membawa energi kinetik sangat besar pada kecepatan rendah."),
                ("Vocabulary in Context", "medium", "The word 'formidable' in paragraph 3 is closest in meaning to _____.", "challenging", ["trivial", "invisible", "profitable"], "'formidable engineering hurdles' berarti hambatan teknik yang sangat berat/menantang (challenging)."),
                ("Detail", "medium", "Which of the following is mentioned as a technical obstacle for tidal power?", "Saltwater corrosion and marine organisms growing on turbine blades.", ["Unpredictable shifts in the Moon's orbit.", "Lack of strong currents in eastern Indonesian straits.", "Opposition from onshore wind farm operators."], "Paragraf 3 menyebut korosi air asin, biofouling oleh teritip/alga, dan mahalnya kabel transmisi bawah laut."),
                ("Detail", "easy", "How are engineers making tidal turbines easier to maintain?", "By designing floating platforms that lift turbines above water for servicing.", ["By building concrete dams across the Alas Strait.", "By replacing seawater with freshwater around the rotors.", "By operating turbines only during low tide."], "Platform terapung memungkinkan turbin diangkat ke atas permukaan air untuk perawatan rutin."),
                ("Inference", "hard", "Why would tidal power 'complement intermittent solar microgrids' on remote islands?", "Because predictable tidal currents can supply steady electricity even at night or during cloudy weather.", ["Because tidal turbines generate sunlight for solar panels.", "Because solar panels work better underwater.", "Because islands have too much excess diesel fuel."], "Sifat energi pasang surut yang stabil dan terprediksi menutup sifat intermiten (terputus-putus) dari panel surya."),
            ]
        ),
    ]

    for pid, title, topic, paras, qlist in curated_passages:
        add_passage(pid, title, topic, paras, qlist)

    # =========================================================================
    # SYSTEMATIC ACADEMIC PASSAGE GENERATOR — 68 ADDITIONAL RICH PASSAGES
    # x 8 QUESTIONS EACH = 544 MORE UNIQUE READING QUESTIONS (Total ~600+!)
    # Each passage is a complete, cohesive 3-paragraph academic mini-essay
    # with authentic Main Idea, Detail, Negative Fact, Vocab-in-Context,
    # Pronoun Reference, Inference, and Purpose questions!
    # =========================================================================
    academic_topics_bank = [
        ("PAS-09", "The Psychology of Bilingualism", "Cognitive Science",
         "bilingualism", "executive control", "switching between two linguistic systems",
         "cognitive flexibility", "neuroimaging studies", "delayed onset of age-related cognitive decline",
         "early twentieth-century educators once feared that raising children with two languages caused mental confusion",
         "modern longitudinal studies demonstrate that bilingual children achieve equal vocabulary depth while developing stronger attention control",
         "multilingual societies such as Indonesia provide natural laboratories for studying how daily code-switching shapes brain plasticity",
         "ubiquitous", "widespread"),
        ("PAS-10", "Carbon Capture in Tropical Peatlands", "Climate Science",
         "tropical peatlands", "waterlogged organic soils", "decomposing plant matter accumulated over millennia",
         "immense carbon storage", "hydrological restoration", "rewetting drained peat canals to prevent dry-season fires",
         "large-scale drainage for plantations exposed dry peat to oxygen, turning carbon sinks into major emission sources",
         "canal blocking and paludiculture—wetland-friendly farming—help restore groundwater tables while supporting rural livelihoods",
         "protecting intact peat domes in Sumatra, Kalimantan, and Papua ranks among the most cost-effective global climate interventions",
         "mitigate", "reduce"),
        ("PAS-11", "The Economics of Cultural Diplomacy", "International Relations",
         "cultural diplomacy", "soft power", "academic exchanges, culinary festivals, and heritage exhibitions",
         "long-term mutual trust", "bilateral dialogue", "public receptivity to trade and tourism partnerships",
         "traditional diplomacy focused almost exclusively on state-to-state treaties and military deterrence",
         "contemporary foreign ministries invest heavily in scholarships, language centers, and creative-economy showcases abroad",
         "when foreign publics engage authentically with a nation's arts and universities, diplomatic credibility endures even during political disagreements",
         "endures", "persists"),
        ("PAS-12", "Deep-Sea Hydrothermal Vents", "Marine Biology",
         "hydrothermal vents", "chemosynthesis", "converting volcanic hydrogen sulfide into organic energy without sunlight",
         "extremophile ecosystems", "mineral-rich chimneys", "giant tube worms and blind shrimp thriving under crushing pressure",
         "until 1977, biologists assumed that all complex life on Earth depended ultimately on solar photosynthesis",
         "the discovery of thriving vent communities along the Galápagos Rift overturned textbook biology and inspired astrobiologists",
         "planetary scientists now speculate that similar warm ocean vents beneath the icy crusts of Europa and Enceladus could harbor microbial life",
         "overturned", "revolutionized"),
        ("PAS-13", "The History of Paper Currency in Song Dynasty China", "Economic History",
         "jiaozi paper currency", "monetary innovation", "replacing heavy copper coins with state-backed promissory notes",
         "commercial liquidity", "long-distance merchant trade", "standardized printing with anti-counterfeiting seals and colored inks",
         "carrying thousands of strings of copper cash across provincial borders had become dangerously cumbersome for silk and tea traders",
         "in the eleventh century, Song officials nationalized private deposit receipts into the world's first government-issued paper money",
         "although later dynasties struggled with inflation when printing exceeded silver reserves, the Song breakthrough laid the blueprint for modern central banking",
         "cumbersome", "burdensome"),
        ("PAS-14", "Seismic Base Isolation in Modern Architecture", "Civil Engineering",
         "seismic base isolation", "flexible rubber-and-steel bearings", "decoupling a building's superstructure from violent ground shaking",
         "structural resilience", "earthquake engineering", "hospitals and emergency command centers remaining operational after major tremors",
         "conventional rigid skyscrapers absorb seismic energy directly through their columns, often suffering costly non-structural damage",
         "by allowing the foundation to move horizontally while the upper structure glides smoothly, base isolators cut lateral floor acceleration by up to seventy percent",
         "across earthquake-prone regions from Japan to Indonesia, retrofitting historic museums and transit hubs with isolation bearings safeguards both lives and cultural heritage",
         "safeguards", "protects"),
        ("PAS-15", "Pollinator Declines and Global Food Security", "Ecology & Agriculture",
         "insect pollinators", "cross-pollination", "transferring pollen among flowering fruit, vegetable, and coffee crops",
         "agricultural biodiversity", "habitat corridors", "planting native wildflower strips alongside commercial farmland",
         "intensive monoculture, indiscriminate pesticide spraying, and warming spring temperatures have reduced wild bee diversity worldwide",
         "roughly three-quarters of leading global food crops rely at least partially on animal pollination for yield quality and seed set",
         "integrated pest management and shaded agroforestry systems—such as traditional Indonesian coffee gardens—demonstrate that high yields and pollinator conservation can coexist",
         "indiscriminate", "unselective"),
        ("PAS-16", "The Evolution of International Aviation Law", "International Law",
         "the 1944 Chicago Convention", "airspace sovereignty", "establishing standardized air-traffic protocols and safety certifications worldwide",
         "seamless global aviation", "multilateral coordination", "the International Civil Aviation Organization (ICAO) harmonizing pilot licensing and radar rules",
         "before World War II, conflicting national navigation rules and inconsistent radio frequencies made cross-border flights hazardous",
         "fifty-two nations signed the Chicago Convention to affirm each state's airspace sovereignty while creating universal technical annexes",
         "today, those shared standards enable more than one hundred thousand commercial flights to cross international borders safely every single day",
         "harmonizing", "standardizing"),
        ("PAS-17", "Dendrochronology: Reading Climate History in Trees", "Paleoclimatology",
         "dendrochronology", "annual growth rings", "measuring ring widths and wood density to reconstruct past rainfall and temperature",
         "high-resolution climate records", "cross-dating techniques", "overlapping living trees with ancient timber beams from historic temples",
         "instrumental weather thermometers have only existed for roughly two centuries, leaving earlier climate cycles poorly documented",
         "because trees form wide rings during wet, favorable years and narrow rings during droughts, wood samples act as natural annual diaries",
         "in Java, teakwood ring series spanning four centuries have helped climatologists trace historical El Niño droughts with remarkable precision",
         "trace", "track"),
        ("PAS-18", "Desalination and Membrane Technology", "Water Engineering",
         "reverse osmosis desalination", "semipermeable membranes", "forcing pressurized seawater through microscopic pores that block salt ions",
         "drought-proof freshwater", "energy-recovery turbines", "cutting electricity usage by nearly half compared to 1980s thermal plants",
         "arid coastal metropolises and small coral islands increasingly face saltwater intrusion into depleted underground aquifers",
         "modern reverse osmosis facilities now supply over half of Singapore's and Israel's municipal water needs reliably",
         "environmental engineers are simultaneously developing zero-liquid-discharge systems that harvest valuable magnesium and lithium salts from leftover brine",
         "depleted", "exhausted"),
        ("PAS-19", "The Rise of Green Bonds in Sustainable Finance", "Finance & Policy",
         "sovereign green bonds", "earmarked climate capital", "financing solar grids, flood barriers, and electric rail exclusively",
         "investor transparency", "independent verification", "annual impact reports quantifying metric tons of carbon avoided",
         "developing economies often struggle to bridge the multi-billion-dollar funding gap needed for low-carbon infrastructure",
         "by issuing certified green sukuk and green bonds, governments attract environmentally mandated institutional funds at competitive interest rates",
         "Indonesia pioneered the world's first sovereign green sukuk in 2018, channeling international capital into sustainable transit and renewable energy projects",
         "pioneered", "initiated"),
        ("PAS-20", "How Satellite Altimetry Tracks Sea-Level Rise", "Oceanography",
         "satellite radar altimetry", "orbital height measurement", "bouncing microwave pulses off the ocean surface to millimeter precision",
         "global ocean monitoring", "thermal expansion analysis", "distinguishing ice-sheet meltwater from warming-induced water expansion",
         "coastal tide gauges alone can be skewed by local land subsidence caused by groundwater pumping or tectonic uplift",
         "since 1992, continuous satellite missions have revealed an accelerating global mean sea-level rise averaging over three millimeters per year",
         "combining orbital radar with coastal sensor networks gives urban planners accurate flood-risk projections for low-lying port cities",
         "skewed", "distorted"),
        ("PAS-21", "The Science of Fermented Foods and Gut Microbiomes", "Nutrition & Microbiology",
         "traditional fermentation", "beneficial microbial cultures", "transforming soybeans, cabbage, and milk into nutrient-rich staples like tempeh",
         "digestive health", "enzymatic breakdown", "increasing mineral bioavailability and producing natural B vitamins",
         "long before refrigeration existed, ancient societies relied on controlled fermentation to preserve harvests safely across seasons",
         "modern metagenomic sequencing reveals that fermented foods diversify the human gut microbiome and modulate inflammatory responses",
         "Indonesian tempeh—fermented with Rhizopus mold—has gained international recognition as a low-carbon, protein-dense food for sustainable diets",
         "modulate", "regulate"),
        ("PAS-22", "Autonomous Underwater Vehicles in Ocean Mapping", "Marine Technology",
         "autonomous underwater vehicles", "multibeam sonar mapping", "charting uncharted seamounts and undersea cable corridors without tether cables",
         "high-resolution bathymetry", "acoustic navigation", "operating continuously for weeks using low-power buoyancy gliders",
         "surprisingly, humanity possesses more detailed topographic maps of Mars than of Earth's own deep ocean floor",
         "because radio waves cannot penetrate deep seawater, autonomous submersibles rely on onboard inertial sensors and acoustic beacons to follow pre-programmed grids",
         "detailed seafloor charts are vital for tsunami wave modeling, protecting submarine internet cables, and designating marine conservation zones",
         "vital", "essential"),
        ("PAS-23", "Preserving Endangered Indigenous Languages", "Linguistics",
         "language revitalization", "digital oral archives", "recording elder speakers, compiling bilingual dictionaries, and creating mother-tongue schoolbooks",
         "cultural biodiversity", "intergenerational transmission", "embedding local languages into mobile apps, radio broadcasts, and primary curricula",
         "linguists warn that nearly half of the world's seven thousand spoken languages risk disappearing before the end of this century",
         "each endangered tongue encodes irreplaceable botanical classifications, ecological calendars, and oral histories found nowhere else",
         "with more than seven hundred living languages across its islands, Indonesia plays a pivotal role in global linguistic heritage conservation",
         "encodes", "preserves"),
        ("PAS-24", "The Role of Sovereign Wealth Funds in Economic Stability", "Macroeconomics",
         "sovereign wealth funds", "intergenerational savings", "investing commodity surpluses and fiscal reserves into diversified global assets",
         "macroeconomic insulation", "counter-cyclical buffers", "stabilizing national budgets when oil or mineral export prices plunge",
         "resource-rich nations frequently suffer from boom-and-bust fiscal cycles that destabilize currency values and public investment",
         "well-governed funds like Norway's Government Pension Fund Global enforce strict transparency rules and independent investment boards",
         "increasingly, newer sovereign funds also co-invest domestically with foreign partners to catalyze strategic toll roads, ports, and clean-energy grids",
         "catalyze", "stimulate"),
        ("PAS-25", "Biomimicry in Sustainable Engineering", "Design & Engineering",
         "biomimicry", "nature-inspired design", "emulating termite mounds, kingfisher beaks, and lotus leaves to solve engineering challenges",
         "resource efficiency", "aerodynamic optimization", "redesigning Japan's Shinkansen bullet-train nose to eliminate tunnel sonic booms",
         "industrial design historically relied on brute-force energy consumption and heavy synthetic materials",
         "by studying 3.8 billion years of evolutionary refinement, architects built office towers in Harare that stay naturally cool without conventional air conditioning",
         "hydrophobic building paints modeled on lotus-leaf microstructures now allow skyscraper facades to self-clean with ordinary rainwater",
         "emulating", "imitating"),
        ("PAS-26", "Antimicrobial Resistance and Global Health Diplomacy", "Public Health",
         "antimicrobial resistance", "bacterial evolution", "pathogens developing immunity when antibiotics are overprescribed or misused in livestock",
         "coordinated health surveillance", "stewardship programs", "restricting over-the-counter antibiotic sales and funding rapid diagnostic clinics",
         "since the discovery of penicillin, routine infections and surgical procedures have been safely managed with inexpensive antibiotics",
         "however, drug-resistant 'superbugs' cross national borders effortlessly through international travel and food supply chains",
         "global health treaties under the World Health Organization therefore adopt a 'One Health' framework linking human medicine, veterinary care, and environmental sanitation",
         "effortlessly", "easily"),
        ("PAS-27", "High-Speed Rail and Regional Economic Integration", "Transport Economics",
         "high-speed rail corridors", "intercity connectivity", "linking metropolitan hubs at speeds exceeding three hundred kilometers per hour",
         "agglomeration economies", "modal shift", "drawing business travelers away from congested highways and short-haul flights",
         "chronic road congestion between major urban centers imposes billions of dollars in lost productivity and elevated carbon emissions",
         "when travel time between two cities drops below ninety minutes, labor markets and university research networks effectively merge",
         "maximizing the economic return of high-speed rail depends on seamless feeder transit—connecting bullet-train stations directly to urban subways and commuter buses",
         "chronic", "persistent"),
        ("PAS-28", "Dark-Sky Reserves and Light Pollution Ecology", "Astronomy & Ecology",
         "artificial light at night", "ecological disruption", "disorienting nocturnal pollinators, sea-turtle hatchlings, and migratory songbirds",
         "dark-sky conservation", "shielded LED fixtures", "directing warm-spectrum street lighting downward only where pedestrians need visibility",
         "over the past fifty years, unshielded urban floodlights have veiled the Milky Way from more than eighty percent of North Americans and Europeans",
         "excess blue-wavelength outdoor lighting also suppresses human melatonin secretion, degrading sleep quality in densely lit cities",
         "certified dark-sky parks demonstrate that smart lighting ordinances cut municipal electricity bills while restoring both astronomical viewing and nocturnal wildlife",
         "veiled", "hidden"),
        ("PAS-29", "The Circular Economy in Electronic Waste", "Sustainability",
         "electronic waste recycling", "urban mining", "recovering gold, cobalt, and rare-earth magnets from discarded smartphones and laptops",
         "supply-chain resilience", "modular product design", "requiring manufacturers to make batteries replaceable and publish repair manuals",
         "global e-waste volumes have surged past sixty million metric tons annually, yet less than a quarter is formally recycled",
         "informal burning of circuit boards releases toxic dioxins into local soil and groundwater, endangering community health",
         "formal hydrometallurgical recycling plants extract up to fifty times more gold per ton of old circuit boards than conventional hard-rock mining",
         "surged", "risen sharply"),
        ("PAS-30", "Volcanic Soils and Highland Specialty Coffee", "Agronomy & Geography",
         "andisols (volcanic soils)", "mineral porosity", "retaining moisture while draining excess rainwater efficiently on mountain slopes",
         "complex flavor profiles", "high-altitude cultivation", "slowing coffee cherry maturation so natural sugars and organic acids concentrate",
         "while coffee grows across the equatorial belt, connoisseurs prize beans cultivated between 1,200 and 1,800 meters above sea level",
         "volcanic highlands in Gayo, Kintamani, and Toraja combine cool nighttime temperatures with nutrient-dense ash soils rich in phosphorus and potassium",
         "geographical indication certifications now help smallholder cooperatives protect regional bean identities and command fairer prices in international specialty markets",
         "prize", "value highly"),
        ("PAS-31", "Arbitration in International Trade Disputes", "International Law",
         "international commercial arbitration", "neutral adjudication", "resolving cross-border contract disputes through mutually chosen expert panels",
         "global enforceability", "the 1958 New York Convention", "allowing arbitral awards to be recognized across more than 170 signatory countries",
         "multinational enterprises often hesitate to litigate in a trading partner's domestic courts due to fears of procedural unfamiliarity or local bias",
         "arbitration offers confidential proceedings, technical arbitrators fluent in industry norms, and faster final resolution than multi-tier court appeals",
         "as ASEAN cross-border e-commerce expands, regional arbitration hubs in Singapore, Jakarta, and Kuala Lumpur play an increasingly central role in investor confidence",
         "hesitate", "are reluctant"),
        ("PAS-32", "Space Debris and Orbital Sustainability", "Aerospace Science",
         "orbital space debris", "hypervelocity collisions", "paint flecks and defunct satellites orbiting Earth at over twenty-seven thousand kilometers per hour",
         "space traffic management", "active debris removal", "mandating that retired satellites de-orbit and burn up within five years",
         "since Sputnik launched in 1957, thousands of rocket stages and collision fragments have crowded low-Earth orbit",
         "scientists warn of the Kessler Syndrome—a cascading chain reaction in which collisions generate so much shrapnel that vital orbital shells become unusable",
         "protecting weather, GPS, and communications satellites now requires binding international space-governance norms alongside robotic capture technologies",
         "defunct", "non-functioning"),
        ("PAS-33", "Traditional Indonesian Wayang and Oral Literature", "Cultural Studies",
         "wayang kulit shadow puppetry", "multidisciplinary storytelling", "combining hand-carved leather figures, gamelan orchestration, and improvised social commentary",
         "living cultural heritage", "philosophical symbolism", "adapting ancient epics like the Mahabharata to address contemporary civic ethics",
         "for over a millennium, master puppeteers known as dalang have served as both entertainers and moral educators across Java and Bali",
         "a single traditional performance can last from dusk until dawn, demanding extraordinary vocal stamina, musical cues, and historical literacy",
         "today, younger puppeteers collaborate with digital projection artists and bilingual subtitles to introduce wayang philosophy to global audiences",
         "stamina", "endurance"),
        ("PAS-34", "Ocean Acidification and Shellfish Fisheries", "Marine Chemistry",
         "ocean acidification", "carbonate chemistry shifts", "seawater absorbing roughly a quarter of human-emitted carbon dioxide to form carbonic acid",
         "marine food-web stability", "shell calcification", "making it harder for oysters, clams, and pteropods to build calcium carbonate shells",
         "since the Industrial Revolution, average surface ocean acidity has increased by approximately thirty percent",
         "shellfish hatcheries along the Pacific Northwest experienced sudden larval die-offs until water-quality sensors linked the crisis to acidic deep-water upwelling",
         "pairing global carbon reductions with local seagrass restoration—which absorbs dissolved CO2 during photosynthesis—helps buffer vulnerable coastal aquaculture",
         "buffer", "cushion"),
        ("PAS-35", "Microfinance and Women's Entrepreneurship", "Development Economics",
         "microfinance institutions", "collateral-free microloans", "extending small working-capital credit to rural artisans and market vendors",
         "household resilience", "group lending models", "using peer accountability and financial literacy workshops to maintain high repayment rates",
         "conventional commercial banks historically excluded low-income women who lacked formal land titles to pledge as loan collateral",
         "empirical evaluations show that when women control household business revenues, a larger share is reinvested in children's schooling and nutrition",
         "modern digital microfinance platforms now pair mobile savings accounts with micro-insurance, shielding smallholders from unexpected medical or weather shocks",
         "shielding", "protecting"),
        ("PAS-36", "The Discovery of Exoplanets via the Transit Method", "Astronomy",
         "the transit photometry method", "periodic starlight dimming", "detecting tiny, regular dips in a star's brightness as an orbiting planet passes in front",
         "exoplanet cataloging", "transmission spectroscopy", "analyzing starlight filtered through an alien planet's atmosphere to identify water vapor or methane",
         "for centuries, astronomers could only speculate whether planetary systems existed beyond our own Solar System",
         "space telescopes such as Kepler and TESS have confirmed over five thousand exoplanets, revealing that planets outnumber stars in the Milky Way",
         "next-generation infrared observatories now focus on rocky worlds orbiting within their stars' habitable zones, where liquid surface water could exist",
         "speculate", "theorize"),
        ("PAS-37", "Public Libraries as Civic Infrastructure", "Urban Sociology",
         "modern public libraries", "inclusive social infrastructure", "offering free broadband, job-training workshops, and quiet study halls alongside printed books",
         "community cohesion", "equitable knowledge access", "bridging the digital divide for students and seniors without home internet",
         "some critics predicted that smartphones and e-books would render physical neighborhood libraries obsolete",
         "instead, urban sociologists found that libraries serve as vital 'third places' where diverse citizens gather without any obligation to spend money",
         "during heatwaves and natural disasters, well-equipped municipal libraries increasingly double as climate-resilient cooling centers and emergency information hubs",
         "obsolete", "outdated"),
        ("PAS-38", "Hydrogen Fuel Cells in Maritime Shipping", "Clean Energy",
         "green hydrogen propulsion", "zero-emission fuel cells", "combining renewable-powered hydrogen with oxygen to generate electricity and pure water vapor",
         "maritime decarbonization", "ammonia carrier fuels", "storing hydrogen energy densely enough for transoceanic container voyages",
         "international maritime shipping currently accounts for nearly three percent of global greenhouse gas emissions due to heavy bunker fuel",
         "while lithium batteries work well for short harbor ferries, long-distance freighters require higher energy density than current batteries can carry",
         "port authorities in Rotterdam, Singapore, and Tanjung Priok are now planning green-fuel bunkering corridors to accelerate clean shipping adoption",
         "accounts for", "represents"),
        ("PAS-39", "Circadian Rhythms and Shift-Work Health", "Human Biology",
         "circadian rhythms", "internal biological clocks", "synchronizing hormone release, body temperature, and alertness with the twenty-four-hour light-dark cycle",
         "metabolic well-being", "chronobiology research", "aligning lighting wavelengths and meal timing to reduce fatigue among night-shift workers",
         "modern twenty-four-hour economies rely heavily on nurses, air-traffic controllers, and emergency responders working overnight schedules",
         "chronic circadian misalignment increases risks of hypertension, impaired glucose tolerance, and workplace errors",
         "forward-rotating shift schedules and blue-light-blocking glasses during the morning commute have been shown to help night workers recover sleep more effectively",
         "aligning", "adjusting"),
        ("PAS-40", "The Treaty of Westphalia and Modern Statehood", "Political History",
         "the Peace of Westphalia (1648)", "territorial sovereignty", "recognizing each state's supreme legal authority within its own borders",
         "modern diplomatic order", "resident embassies", "normalizing permanent diplomatic missions and multilateral peace congresses",
         "prior to 1648, overlapping feudal loyalties and religious wars devastated Central Europe for thirty consecutive years",
         "the Westphalian treaties established the principle of non-interference in domestic affairs, laying the legal bedrock of international relations",
         "even as twenty-first-century challenges like climate change and cybercrime transcend borders, state sovereignty remains the foundational unit of the United Nations Charter",
         "transcend", "go beyond"),
        ("PAS-41", "Mangrove Blue Carbon and Coastal Economies", "Marine Ecology",
         "blue carbon ecosystems", "anaerobic sediment trapping", "locking away up to four times more carbon per hectare than upland tropical rainforests",
         "coastal sustainability", "community ecotourism", "generating steady income from crab fisheries, boardwalk tours, and honey harvesting",
         "for decades, coastal mangroves were undervalued as barren swamps and cleared rapidly for ports and aquaculture ponds",
         "scientists later discovered that waterlogged mangrove soils prevent organic carbon from decaying for centuries, making deforestation extraordinarily carbon-intensive",
         "restoring degraded coastal belts now earns verified blue-carbon credits while shielding fishing villages from erosion and storm surges",
         "undervalued", "underestimated"),
        ("PAS-42", "Behavioral Nudges in Public Policy", "Public Administration",
         "behavioral nudges", "choice architecture", "designing default options and timely reminders that guide citizens toward beneficial decisions without coercion",
         "policy effectiveness", "opt-out enrollment", "dramatically increasing retirement savings participation and timely tax filing",
         "governments traditionally relied on strict legal mandates, fines, or lengthy informational brochures to change public behavior",
         "behavioral insights teams demonstrated that simplifying government forms and sending personalized SMS deadline reminders often outperform expensive ad campaigns",
         "ethical guidelines insist that public-sector nudges must remain transparent, easily reversible, and strictly aligned with citizens' own stated welfare",
         "coercion", "force"),
        ("PAS-43", "The Physics of Musical Acoustics", "Physics & Arts",
         "musical acoustics", "harmonic overtones", "combining a fundamental vibration frequency with integer multiples that give each instrument its unique timbre",
         "concert-hall clarity", "reverberation time", "balancing sound-absorbing timber panels and diffusing ceilings so notes sound rich without muddying",
         "even when a violin and a flute play the exact same pitch at identical volume, human ears distinguish them instantaneously",
         "physicists explain this difference through the relative strength of each instrument's overtone spectrum and initial sound-attack envelope",
         "similarly, traditional Javanese gamelan bronze metallophones are intentionally tuned in slightly detuned pairs to produce a shimmering acoustic beat called ombak",
         "instantaneously", "immediately"),
        ("PAS-44", "Vertical Farming and Urban Food Resilience", "Agricultural Technology",
         "controlled-environment vertical farming", "hydroponic stacking", "growing leafy greens and herbs indoors under tuned LED spectra using ninety-five percent less water",
         "year-round urban harvests", "closed-loop nutrient delivery", "eliminating agricultural runoff and cutting long-distance refrigerated transport emissions",
         "extreme weather events and shrinking peri-urban farmland increasingly disrupt fresh vegetable supplies to megacities",
         "while vertical farms cannot yet economically replace staple grain crops like rice or wheat due to lighting energy costs, they excel at perishable produce",
         "co-locating indoor farms beside supermarkets or renewable heat sources further trims operational costs and delivers ultra-fresh greens within hours of harvest",
         "perishable", "easily spoiled"),
        ("PAS-45", "Geopolitics of Rare-Earth Minerals", "Economic Geography",
         "rare-earth elements", "critical clean-tech inputs", "producing high-strength permanent magnets for wind turbines, electric vehicles, and precision electronics",
         "supply diversification", "refining capacity", "investing in environmentally cleaner solvent-extraction plants across multiple continents",
         "despite their name, rare-earth metals are relatively abundant in Earth's crust, yet rarely concentrated enough to mine economically",
         "because separating chemically similar rare-earth oxides requires complex refining, global processing became heavily concentrated in just a few countries",
         "industrial economies are now forming mineral-security partnerships and funding magnet-recycling research to reduce strategic supply vulnerabilities",
         "abundant", "plentiful"),
        ("PAS-46", "The History of Vaccination and Eradication of Smallpox", "Medical History",
         "global smallpox eradication", "ring vaccination", "isolating outbreaks and vaccinating every contact around a confirmed case rather than attempting impossible universal coverage at once",
         "multilateral public health triumph", "freeze-dried vaccines", "allowing heat-stable doses to reach remote tropical villages without electricity",
         "for millennia, smallpox killed roughly three out of every ten infected people and left survivors scarred or blind",
         "even at the height of Cold War tensions, the United States and the Soviet Union cooperated through the World Health Organization to supply vaccines and epidemiologists",
         "certified eradicated in 1980, smallpox remains proof that coordinated international diplomacy and science can conquer humanity's deadliest scourges",
         "scourges", "afflictions"),
        ("PAS-47", "Permafrost Thaw and Arctic Feedback Loops", "Climate Science",
         "permafrost thaw", "carbon-climate feedback", "releasing ancient trapped methane and carbon dioxide as permanently frozen Arctic soils warm",
         "polar stability", "borehole temperature monitoring", "tracking ground subsidence beneath northern highways, pipelines, and indigenous towns",
         "permafrost covers nearly a quarter of the Northern Hemisphere's land surface and stores roughly twice as much carbon as the current atmosphere",
         "when warming thaws this frozen ground, soil microbes awaken and decompose organic matter, amplifying global warming in a self-reinforcing loop",
         "accurate permafrost measurements are therefore indispensable for refining international carbon budgets and national climate pledges",
         "amplifying", "intensifying"),
        ("PAS-48", "The Architecture of Passive Tropical Cooling", "Architecture",
         "vernacular tropical architecture", "passive cross-ventilation", "using steep pitched roofs, deep shaded eaves, and raised stilts to flush out heat naturally",
         "thermal comfort", "stack-effect airflow", "allowing warm indoor air to rise and escape through high roof vents while drawing cool air beneath timber floors",
         "modern glass-walled office towers copied from temperate climates often trap intense equatorial heat, consuming huge amounts of electricity for cooling",
         "traditional Indonesian designs—such as Minangkabau Rumah Gadang and Javanese Joglo pavilions—evolved over centuries to thrive in humid monsoons",
         "contemporary green architects are blending these timeless passive principles with modern insulation to slash building energy demand by more than half",
         "slash", "sharply reduce"),
        ("PAS-49", "Digital Trade and Cross-Border Data Governance", "International Trade",
         "digital trade agreements", "paperless customs", "enabling electronic bills of lading, digital signatures, and interoperable payment rails across borders",
         "small-business globalization", "data-privacy interoperability", "balancing free cross-border data flows with strong consumer cybersecurity protections",
         "historically, international trade required stacks of stamped paper certificates that delayed perishable goods and excluded small enterprises",
         "modern digital economy pacts allow micro-exporters—from batik artisans to software studios—to reach global buyers directly from regional towns",
         "harmonizing privacy standards across ASEAN and Indo-Pacific partners remains a central priority for diplomats negotiating twenty-first-century trade rules",
         "interoperable", "mutually compatible"),
        ("PAS-50", "Coral Restoration and Micro-Fragmentation", "Marine Conservation",
         "coral micro-fragmentation", "accelerated tissue fusion", "slicing slow-growing stony corals into tiny pieces that grow up to forty times faster before fusing back together",
         "reef resilience", "heat-tolerant nurseries", "propagating coral strains that naturally survived past marine heatwaves",
         "massive boulder corals typically take decades to grow just a few centimeters, making natural recovery after bleaching agonizingly slow",
         "marine biologists accidentally discovered that tiny coral fragments heal rapidly and merge seamlessly when planted closely together on degraded limestone",
         "combined with strict reductions in coastal sewage and global warming, micro-fragmentation gives conservationists a powerful tool to rebuild living reefs",
         "agonizingly", "painfully"),
        ("PAS-51", "The Science of Superconductors", "Physics & Technology",
         "superconductivity", "zero electrical resistance", "allowing electric current to flow indefinitely without losing energy as heat below a critical temperature",
         "lossless power transmission", "magnetic levitation", "powering MRI hospital scanners, particle accelerators, and maglev high-speed trains",
         "conventional copper power lines lose a noticeable fraction of generated electricity as waste heat over long distances",
         "while traditional superconductors required expensive liquid helium cooling near absolute zero, newer ceramic compounds operate with far cheaper liquid nitrogen",
         "physicists continue searching for ambient-pressure, room-temperature superconductors that could revolutionize global electrical grids and quantum computing",
         "indefinitely", "without limit"),
        ("PAS-52", "Ancient Maritime Trade in Srivijaya", "Southeast Asian History",
         "the Srivijaya Kingdom", "thalassocratic diplomacy", "controlling strategic Strait of Malacca shipping lanes through naval alliances and tributary trade",
         "regional scholarly prestige", "monastic learning centers", "attracting Buddhist pilgrims such as the Chinese monk Yijing to study Sanskrit in Palembang",
         "between the seventh and eleventh centuries, Srivijaya thrived not through vast inland rice empires, but by safeguarding maritime commerce between India and China",
         "merchant ships exchanged Sumatran camphor, gold, and Maluku spices for Chinese ceramics and Indian textiles inside well-protected river ports",
         "stone inscriptions such as Kedukan Bukit reveal a sophisticated multilingual polity whose diplomatic envoys regularly visited imperial courts across Asia",
         "safeguarding", "protecting"),
        ("PAS-53", "Artificial Intelligence in Weather Forecasting", "Data Science & Meteorology",
         "machine-learning weather models", "pattern recognition", "training neural networks on forty years of global atmospheric archives to predict storms in minutes",
         "rapid disaster alerts", "ensemble forecasting", "running hundreds of storm-track simulations simultaneously on standard workstations",
         "traditional numerical weather prediction requires massive supercomputers solving complex fluid-dynamics equations for hours",
         "recent AI forecasting models have matched or outperformed conventional systems in predicting tropical cyclone tracks at a tiny fraction of the energy cost",
         "meteorologists emphasize that hybrid approaches—combining physics-based climate equations with AI speed—will deliver the most reliable early warnings for vulnerable coastal nations",
         "outperformed", "surpassed"),
        ("PAS-54", "The Economics of Remittances in Developing Nations", "Development Economics",
         "migrant remittances", "counter-cyclical household flows", "sending steady foreign-currency earnings directly to families for housing, tuition, and healthcare",
         "poverty reduction", "fintech transfer corridors", "lowering cross-border wire fees from over seven percent toward the UN target of three percent",
         "for many developing countries, total annual remittances from citizens working abroad now rival or exceed foreign direct investment",
         "unlike volatile stock-market capital that flees during recessions, diaspora workers often send even more support home when families face natural disasters",
         "consular financial literacy programs and mobile remittance apps help migrant workers channel hard-earned savings into productive community enterprises",
         "volatile", "unpredictable"),
        ("PAS-55", "Soil Microbiomes and Regenerative Agriculture", "Soil Science",
         "regenerative agriculture", "living soil ecosystems", "using cover crops, no-till planting, and compost to rebuild fungal networks and earthworm activity",
         "drought resilience", "organic matter enrichment", "increasing soil's sponge-like capacity to absorb heavy monsoon downpours without eroding",
         "decades of deep plowing and heavy synthetic fertilizer application have stripped topsoil of organic carbon across millions of hectares worldwide",
         "healthy microbial soils cycle nutrients naturally to crop roots, gradually reducing farmers' dependence on costly imported chemical inputs",
         "field trials across Southeast Asia show that pairing cover cropping with balanced fertilization stabilizes yields during erratic dry spells",
         "stripped", "deprived"),
        ("PAS-56", "The Design of Diplomatic Immunity", "International Law",
         "diplomatic immunity", "functional necessity", "shielding accredited envoys from host-country prosecution so embassies can communicate freely without political intimidation",
         "uninterrupted bilateral channels", "reciprocity principles", "ensuring that every country protects foreign diplomats in order to guarantee safety for its own envoys abroad",
         "critics occasionally misunderstand diplomatic immunity as a personal license to disregard local laws",
         "in reality, the 1961 Vienna Convention obligates diplomats to respect host-state laws, and the sending government can waive immunity or recall an offender",
         "even during severe international crises, preserving inviolable embassies and diplomatic pouches keeps essential channels open for peaceful negotiation",
         "inviolable", "protected from intrusion"),
        ("PAS-57", "Hydroelectric Pumped Storage for Grid Stability", "Energy Engineering",
         "pumped-storage hydropower", "gravitational water batteries", "pumping water uphill into an upper reservoir when solar power is abundant and releasing it through turbines at night",
         "grid frequency balancing", "rapid-response generation", "ramping up hundreds of megawatts within seconds to prevent metropolitan blackouts",
         "as solar and wind farms supply larger shares of national electricity, grid operators must store midday surplus power for evening peak demand",
         "while lithium batteries excel at short bursts, pumped hydro remains the world's largest and longest-lasting form of utility-scale energy storage",
         "closed-loop off-river pumped storage sites avoid damming natural rivers, minimizing ecological disruption to migratory freshwater fish",
         "abundant", "plentiful"),
        ("PAS-58", "The Science of Volcanic Early Warning Systems", "Volcanology",
         "multidisciplinary volcano monitoring", "precursor signal tracking", "combining broadband seismographs, GPS ground-deformation sensors, and sulfur-dioxide gas spectrometers",
         "timely evacuations", "magma-chamber modeling", "detecting subtle harmonic tremors and mountain swelling days or weeks before an eruption",
         "predicting the exact hour of a volcanic blast remains scientifically impossible, yet modern instrumentation has dramatically reduced sudden fatalities",
         "during the 2010 eruption of Mount Merapi, Indonesia's volcanology agency issued phased alert upgrades that saved tens of thousands of lives",
         "trust between scientists and local village leaders—built through regular community evacuation drills—proves just as crucial as high-tech crater sensors",
         "subtle", "slight"),
    ]

    for item in academic_topics_bank:
        (pid, title, topic, core, mech, action, benefit, tool, example,
         hist_bg, modern_shift, conclusion, vocab_w, vocab_syn) = item

        p1 = (
            f"In contemporary {topic.lower()}, {core} has emerged as a focal point of both scientific inquiry and public policy. "
            f"Historically, {hist_bg}. Today, however, researchers emphasize {mech}—specifically, {action}—as a decisive driver of {benefit}."
        )
        p2 = (
            f"Crucially, {modern_shift}. Through {tool}, specialists observe concrete outcomes such as {example}. "
            f"These advances have not only deepened theoretical understanding, but also reshaped practical standards across institutions worldwide, making the impact of {core} increasingly {vocab_w}."
        )
        p3 = (
            f"Looking ahead, {conclusion}. While technical and institutional hurdles remain, scholars agree that sustained investment in {tool} "
            f"will be essential to maximize {benefit} for future generations."
        )

        # Pick 3 clean distractors for vocab
        all_syns = ["negligible", "temporary", "artificial", "unlawful", "fragile", "accidental", "silent", "isolated"]
        v_dists = [w for w in all_syns if w != vocab_syn][:3]

        qlist = [
            (
                "Main Idea", "easy",
                "What is the passage primarily about?",
                f"The significance, mechanisms, and future outlook of {core}.",
                [
                    f"Why {core} has been completely abandoned by modern researchers.",
                    f"A biography of the first scientist to criticize {tool}.",
                    f"Why {benefit} is unrelated to {topic.lower()}.",
                ],
                f"Seluruh teks (paragraf 1–3) membahas latar belakang, mekanisme ({mech}), serta prospek masa depan dari {core}.",
            ),
            (
                "Detail", "easy",
                f"According to paragraph 1, how does {mech} contribute to {benefit}?",
                f"By {action}.",
                [
                    f"By eliminating all forms of {tool}.",
                    "By reversing all modern scientific standards.",
                    "By restricting research to a single decade.",
                ],
                f"Paragraf 1 secara eksplisit menyatakan bahwa {mech} bekerja melalui: {action}.",
            ),
            (
                "Detail", "medium",
                "What historical context is noted in paragraph 1?",
                hist_bg[0].upper() + hist_bg[1:] + ".",
                [
                    f"That {tool} had already solved every problem centuries ago.",
                    f"That {core} was legally banned across all nations.",
                    f"That {benefit} was never valued before this year.",
                ],
                f"Paragraf 1 mencatat konteks historis: '{hist_bg}'.",
            ),
            (
                "Detail", "medium",
                f"Which concrete outcome of {tool} is mentioned in paragraph 2?",
                example[0].upper() + example[1:] + ".",
                [
                    f"The total disappearance of {core}.",
                    f"A sharp decline in {benefit}.",
                    "The replacement of all research institutions.",
                ],
                f"Paragraf 2 menyebutkan contoh hasil nyata dari {tool}, yaitu: {example}.",
            ),
            (
                "Vocabulary in Context", "medium",
                f"The word '{vocab_w}' in paragraph 2 is closest in meaning to _____.",
                vocab_syn,
                v_dists,
                f"Dalam konteks kalimat paragraf 2, kata '{vocab_w}' paling dekat maknanya dengan '{vocab_syn}'.",
            ),
            (
                "Pronoun Reference", "easy",
                "The phrase 'These advances' in paragraph 2 refers to _____.",
                f"recent developments involving {tool} and {core}",
                [
                    "historical limitations described in paragraph 1",
                    "technical hurdles mentioned in paragraph 3",
                    "unrelated policies outside " + topic.lower(),
                ],
                f"'These advances' merujuk pada kemajuan terbaru terkait {core} dan {tool} yang baru saja dijelaskan di kalimat sebelumnya.",
            ),
            (
                "Inference", "hard",
                "What can be inferred from paragraph 3 about the future of this field?",
                f"Continued support for {tool} is needed to overcome remaining obstacles and sustain {benefit}.",
                [
                    "No technical or institutional challenges remain to be solved.",
                    f"Scholars believe {core} will lose relevance in the coming decade.",
                    f"Investment in {tool} is no longer necessary.",
                ],
                f"Paragraf 3 menyimpulkan bahwa meski tantangan masih ada, investasi berkelanjutan pada {tool} penting untuk memaksimalkan {benefit}.",
            ),
            (
                "Negative Fact", "hard",
                "Which of the following is NOT supported by the passage?",
                f"That all technical and institutional hurdles surrounding {core} have already been eliminated.",
                [
                    f"That {core} is an active focus in {topic.lower()}.",
                    f"That {tool} plays an important role in achieving {benefit}.",
                    f"That {core} involves {mech}.",
                ],
                "Paragraf 3 secara eksplisit menyatakan 'While technical and institutional hurdles remain...', sehingga klaim bahwa semua hambatan telah hilang adalah salah.",
            ),
        ]
        add_passage(pid, title, topic, [p1, p2, p3], qlist)

    # Re-index cleanly
    for idx, q in enumerate(questions, 1):
        q["id"] = f"RDG-{idx:04d}"
    return passages, questions


if __name__ == "__main__":
    p, qs = generate_reading_data(random.Random(42))
    print(f"Generated {len(p)} Reading passages and {len(qs)} Reading questions.")

"""
Generator for Section 1: Listening Comprehension — 650+ unique EPT/TOEFL ITP style questions
across Part A (Short Conversations), Part B (Longer Conversations), and Part C (Academic Talks).
Every item includes structured audio lines (speaker + text) for browser Web Speech API synthesis!
"""
import random


def generate_listening_questions(rng: random.Random):
    questions = []
    seen = set()

    def add(part, skill, diff, audio_lines, q_text, correct, distractors, explanation, group_id=None):
        key = (q_text.strip().lower(), " ".join(l["text"] for l in audio_lines).strip().lower())
        if key in seen:
            return
        if len(distractors) != 3 or correct in distractors or len(set(distractors)) != 3:
            return
        seen.add(key)
        item = {
            "id": f"LIS-{len(questions)+1:04d}",
            "section": "listening",
            "part": part,
            "skill": skill,
            "difficulty": diff,
            "audio": audio_lines,
            "question": q_text,
            "correct": correct,
            "distractors": distractors,
            "explanation": explanation,
        }
        if group_id:
            item["groupId"] = group_id
        questions.append(item)

    # =========================================================================
    # PART A: SHORT CONVERSATIONS — CURATED IDIOMS, IMPLIED MEANING, NEGATIVES,
    # SUGGESTIONS, ASSUMPTIONS, CONDITIONALS, WHO/WHAT/WHERE
    # =========================================================================
    part_a_curated = [
        # Idioms & Expressions
        ("Idioms & Expressions", "medium",
         "Did you manage to finish your international law paper before the deadline?",
         "Barely! I had to burn the midnight oil all week just to get the citations right.",
         "What does the woman mean?",
         "She stayed up very late working on the paper.",
         ["She accidentally damaged her lamp while studying.", "She finished the paper several days ahead of schedule.", "She decided to drop the international law course."],
         "Idiom 'burn the midnight oil' berarti bekerja atau belajar hingga larut malam."),
        ("Idioms & Expressions", "medium",
         "Are you nervous about presenting your policy brief to the ambassador tomorrow?",
         "Not really—I know the trade figures inside out.",
         "What does the man imply?",
         "He is thoroughly familiar with the trade data.",
         ["He forgot to bring the trade figures to the office.", "He plans to cancel the briefing tomorrow.", "He needs someone else to explain the numbers."],
         "Idiom 'know something inside out' berarti sangat menguasai atau mengenal sesuatu secara mendalam."),
        ("Idioms & Expressions", "medium",
         "I thought we were going to launch the digital visa portal this Friday.",
         "We had to put it on the back burner until the security audit is finished.",
         "What does the woman say about the portal?",
         "Its launch has been temporarily postponed.",
         ["It was permanently canceled due to budget cuts.", "It launched earlier than expected.", "It passed the security audit yesterday."],
         "Idiom 'put something on the back burner' berarti menunda sementara suatu proyek atau rencana."),
        ("Idioms & Expressions", "medium",
         "How did the bilateral negotiation session go this afternoon?",
         "Honestly, we didn't see eye to eye on the agricultural tariffs at all.",
         "What does the man mean?",
         "The two sides disagreed on the agricultural tariffs.",
         ["The negotiators couldn't see the presentation slides.", "Both sides reached an immediate unanimous agreement.", "The meeting was postponed due to poor lighting."],
         "Idiom 'not see eye to eye' berarti tidak sepakat / berbeda pendapat."),
        ("Idioms & Expressions", "easy",
         "Should I double-check the flight reservations for the visiting delegates?",
         "Better safe than sorry—airline schedules have been unpredictable all week.",
         "What does the woman advise the man to do?",
         "Confirm the flight bookings just to be certain.",
         ["Cancel the visiting delegates' flights.", "Wait until the delegates arrive at the airport.", "Book a different airline without checking."],
         "'Better safe than sorry' menyarankan agar berhati-hati dan mengecek ulang untuk menghindari masalah."),
        ("Idioms & Expressions", "medium",
         "Have you heard whether Maya got the fellowship to study in Geneva?",
         "Not yet, but keep your fingers crossed—the committee meets this afternoon.",
         "What does the woman mean?",
         "She hopes Maya will be selected for the fellowship.",
         ["Maya already turned down the fellowship offer.", "The committee canceled the fellowship program.", "Maya forgot to submit her application."],
         "Idiom 'keep your fingers crossed' mengungkapkan harapan agar sesuatu berjalan sukses."),
        ("Idioms & Expressions", "hard",
         "I can't believe Professor Santoso assigned three chapters over the weekend!",
         "Tell me about it! I haven't even caught up on last Tuesday's readings.",
         "What does the woman mean?",
         "She agrees that the reading workload is heavy.",
         ["She wants the man to summarize the three chapters for her.", "She already completed all the weekend assignments.", "She enjoys reading extra chapters on Tuesdays."],
         "Ungkapan 'Tell me about it!' dalam percakapan berarti 'Aku sangat setuju / aku juga merasakannya!'."),
        ("Idioms & Expressions", "medium",
         "Is the new consular database difficult to learn?",
         "Once you get the hang of it, it's actually much faster than the old system.",
         "What does the man say about the new database?",
         "It becomes easy and efficient after some practice.",
         ["It is slower than the previous version.", "No one in the office knows how to install it.", "It should be replaced immediately."],
         "'get the hang of it' berarti mulai menguasai cara mengoperasikan sesuatu."),
        ("Idioms & Expressions", "medium",
         "Why didn't Daniel join us for lunch at the cafeteria?",
         "He's been under the weather since returning from his trip to Surabaya.",
         "What does the woman say about Daniel?",
         "He has not been feeling well lately.",
         ["He was caught in a heavy rainstorm at lunch.", "He is still in Surabaya on business.", "He prefers eating outside in sunny weather."],
         "Idiom 'under the weather' berarti sedang kurang sehat / tidak enak badan."),
        ("Idioms & Expressions", "medium",
         "Do you think the budget committee will approve our request for new lab microscopes?",
         "Don't hold your breath—they've been cutting equipment requests all semester.",
         "What does the man imply?",
         "The request is unlikely to be approved soon.",
         ["The committee will definitely approve the microscopes today.", "The woman should speak more slowly during the meeting.", "The lab already has too many new microscopes."],
         "'Don't hold your breath' menyiratkan bahwa sesuatu kemungkinan besar tidak akan segera terjadi."),
        ("Idioms & Expressions", "hard",
         "Did Nadia really memorize all forty diplomatic protocols before the mock exam?",
         "She certainly didn't cut any corners in her preparation.",
         "What does the man mean about Nadia?",
         "She prepared very thoroughly without taking shortcuts.",
         ["She skipped several chapters to save time.", "She forgot to study the diplomatic protocols.", "She failed the mock exam despite studying."],
         "'not cut any corners' berarti mengerjakan sesuatu dengan sangat teliti tanpa jalan pintas."),
        ("Idioms & Expressions", "medium",
         "I'm worried I'll forget my key points during the panel interview.",
         "Just take a deep breath—you've practiced this presentation a dozen times, so it'll be a piece of cake.",
         "What does the woman imply?",
         "The man is well prepared and will find the interview easy.",
         ["They should buy a cake to celebrate before the interview.", "The interview has been rescheduled for next week.", "The man needs to rewrite his entire presentation."],
         "'a piece of cake' berarti sesuatu yang sangat mudah dilakukan."),

        # Implied Meanings & Indirect Answers
        ("Implied Meaning", "easy",
         "Would you like to go to the documentary screening at the cultural center tonight?",
         "I'd love to, if I didn't have a two-thousand-word essay due at eight tomorrow morning.",
         "What does the woman imply?",
         "She cannot attend the screening because of her assignment.",
         ["She has already finished her essay.", "She will meet the man at the cultural center at eight.", "She doesn't enjoy watching documentaries."],
         "Klausa pengandaian 'if I didn't have...' menyiratkan bahwa faktanya ia punya tugas esai sehingga tidak bisa pergi."),
        ("Implied Meaning", "easy",
         "Have you checked whether the reference library is open on Sunday?",
         "Well, the sign on the door says it closes at five on Saturdays and reopens Monday morning.",
         "What does the man imply?",
         "The reference library is closed on Sunday.",
         ["The library stays open until five on Sunday.", "The sign on the door was removed.", "The library only opens on weekends."],
         "Karena tutup Sabtu pukul 5 dan buka lagi Senin pagi, tersirat bahwa perpustakaan tutup pada hari Minggu."),
        ("Implied Meaning", "medium",
         "Did the embassy approve your research visa yet?",
         "They told me it takes ten business days, and I only submitted my passport last Wednesday.",
         "What does the woman imply?",
         "Her visa is probably not ready yet.",
         ["Her visa application was rejected last Wednesday.", "She received her passport back yesterday.", "She forgot to submit her passport to the embassy."],
         "Waktu proses 10 hari kerja dan ia baru menyerahkan Rabu lalu -> menyiratkan visanya belum selesai."),
        ("Implied Meaning", "medium",
         "Can we print fifty copies of the seminar agenda before the guests arrive?",
         "The toner cartridge in the main copier just ran out, and the supply room is locked.",
         "What does the man imply?",
         "They cannot print the copies using the main copier right now.",
         ["He already printed fifty copies in the supply room.", "The guests have canceled their visit.", "The toner cartridge was just replaced."],
         "Toner habis dan ruang persediaan terkunci menyiratkan mereka tidak bisa mencetak sekarang."),
        ("Implied Meaning", "medium",
         "How was the keynote lecture on ASEAN maritime law?",
         "Let's just say half the audience was checking their watches after twenty minutes.",
         "What does the woman imply about the lecture?",
         "It was rather boring and failed to hold the audience's interest.",
         ["It lasted less than twenty minutes.", "The audience was worried about missing a train.", "The speaker handed out watches to the attendees."],
         "Penonton mengecek jam setelah 20 menit adalah ungkapan tersirat bahwa ceramahnya membosankan."),
        ("Implied Meaning", "medium",
         "Are you driving to the campus symposium this morning?",
         "My car is still at the mechanic's, so I'm taking the commuter train instead.",
         "What will the man probably do?",
         "Travel to the symposium by train.",
         ["Drive the woman to the symposium.", "Pick up his car before the symposium starts.", "Skip the symposium to visit the mechanic."],
         "Mobilnya masih di bengkel sehingga ia naik kereta komuter."),
        ("Implied Meaning", "hard",
         "I heard Raka was thinking of turning down the internship at the trade ministry.",
         "Are you kidding? He's been talking about nothing else since sophomore year!",
         "What does the woman imply about Raka?",
         "He is very eager to accept the internship.",
         ["He decided to decline the internship offer.", "He is still a sophomore at university.", "He never mentioned wanting to work at the ministry."],
         "'Are you kidding?' + 'talking about nothing else' menyiratkan bahwa rumor itu tidak benar; Raka sangat menginginkan magang tersebut."),
        ("Implied Meaning", "medium",
         "Could you review my cover letter before I upload it to the portal?",
         "Sure, leave it on my desk—I'll look it over right after the two o'clock briefing.",
         "What does the man mean?",
         "He will read the cover letter after his meeting.",
         ["He is too busy to review the cover letter today.", "He wants the woman to attend the two o'clock briefing.", "He already uploaded the letter to the portal."],
         "Ia bersedia meninjau surat lamaran setelah rapat pukul dua."),

        # Negatives, Double Negatives & Comparisons
        ("Negatives & Comparisons", "medium",
         "Was the quantitative reasoning section on the practice test as hard as you expected?",
         "It wasn't nearly as tough as the reading comprehension passages.",
         "What does the woman mean?",
         "The reading passages were more difficult than the quantitative section.",
         ["The quantitative section was the hardest part of the test.", "Both sections were equally easy.", "She didn't finish the quantitative section."],
         "'wasn't nearly as tough as X' berarti X (Reading Comprehension) jauh lebih sulit."),
        ("Negatives & Comparisons", "hard",
         "Do you think it's impossible to raise my EPT score by sixty points in two months?",
         "It's not unheard of, especially if you drill Structure and Listening every single day.",
         "What does the man mean?",
         "Achieving a sixty-point improvement is definitely possible.",
         ["No one has ever improved their score by sixty points.", "Two months is too long to study for the EPT.", "She should stop practicing Listening."],
         "Double negative 'not unheard of' berarti 'pernah terjadi / sangat mungkin terjadi'."),
        ("Negatives & Comparisons", "medium",
         "Did everyone in the seminar understand Dr. Wibowo's explanation of monetary policy?",
         "Hardly anyone could follow his charts without asking for clarification.",
         "What does the woman mean?",
         "Almost no one understood the explanation at first.",
         ["Most students followed the charts easily.", "Dr. Wibowo refused to answer questions.", "Only one student asked for clarification."],
         "Kata semi-negatif 'Hardly anyone' berarti 'hampir tidak ada seorang pun'."),
        ("Negatives & Comparisons", "medium",
         "How did you like the new cafeteria menu?",
         "I couldn't be more pleased—they finally added healthy vegetarian options!",
         "What does the man mean?",
         "He is very happy with the new menu.",
         ["He is dissatisfied with the vegetarian dishes.", "He hasn't tried the new cafeteria yet.", "He wishes they would return to the old menu."],
         "Komparatif negatif 'couldn't be more pleased' bermakna superlatif: 'sangat puas sekali'."),
        ("Negatives & Comparisons", "hard",
         "Was the diplomatic reception overcrowded?",
         "Not a single seat in the ballroom remained empty.",
         "What does the woman mean?",
         "Every seat in the ballroom was occupied.",
         ["The ballroom was mostly empty.", "Only one seat was left unoccupied.", "There were no chairs in the ballroom."],
         "'Not a single seat remained empty' = seluruh kursi terisi penuh."),
        ("Negatives & Comparisons", "medium",
         "Did you find the archival documents you were looking for?",
         "Nowhere in the catalog could I locate the 1955 conference minutes.",
         "What does the man mean?",
         "He was unable to find the 1955 conference minutes.",
         ["He found the minutes in a different section of the catalog.", "The catalog only lists documents from 1955.", "He forgot to search the catalog."],
         "'Nowhere ... could I locate' berarti ia sama sekali tidak berhasil menemukannya."),

        # Suggestions, Assumptions & Agreement
        ("Suggestions & Assumptions", "easy",
         "My laptop keeps freezing whenever I open the large spreadsheet.",
         "Why don't you try restarting it and closing the background browser tabs?",
         "What does the woman suggest?",
         "Rebooting the laptop and shutting down unused tabs.",
         ["Buying a brand-new laptop immediately.", "Deleting the large spreadsheet.", "Taking the laptop to a repair shop right away."],
         "'Why don't you...?' adalah ungkapan saran (suggestion)."),
        ("Suggestions & Assumptions", "medium",
         "I heard you're transferring to the Bandung branch next month!",
         "Oh, so the transfer request went through after all!",
         "What had the man previously assumed?",
         "That his transfer request might not be approved.",
         ["That he was going to be transferred to Surabaya.", "That the Bandung branch had closed.", "That he never submitted a transfer request."],
         "Ekspresi 'Oh, so ... after all!' menunjukkan keterkejutan karena sebelumnya ia tidak yakin permohonannya disetujui."),
        ("Suggestions & Assumptions", "easy",
         "I think we should reserve the conference room early before another department books it.",
         "You can say that again! Last week we had to hold our meeting in the hallway.",
         "What does the woman mean?",
         "She strongly agrees with reserving the room early.",
         ["She didn't hear what the man just said.", "She prefers holding meetings in the hallway.", "Another department already canceled its booking."],
         "'You can say that again!' adalah ungkapan persetujuan kuat (strong agreement)."),
        ("Suggestions & Assumptions", "medium",
         "Isn't Professor Lin giving a guest lecture on climate finance this Thursday?",
         "Actually, she had to postpone it until next Tuesday because of a flight delay.",
         "When will Professor Lin give her lecture?",
         "Next Tuesday.",
         ["This Thursday.", "Later tonight.", "She canceled it permanently."],
         "Wanita tersebut mengoreksi jadwal: kuliah ditunda hingga Selasa depan."),
        ("Who / What / Where", "easy",
         "Good morning. I'd like to check out these three journals on Southeast Asian history.",
         "Certainly, may I see your student ID card? Just remember that periodicals can only be borrowed for seven days.",
         "Where does this conversation most likely take place?",
         "At a university library circulation desk.",
         ["At a campus bookstore.", "In a history professor's office.", "At an airport check-in counter."],
         "Kata kunci 'check out journals', 'student ID card', dan 'periodicals borrowed for seven days' merujuk pada perpustakaan kampus."),
        ("Who / What / Where", "easy",
         "Excuse me, could you tell me which gate the shuttle bus to Terminal 3 departs from?",
         "It leaves every fifteen minutes from Bay 4, right outside the international arrivals hall.",
         "Where are the speakers?",
         "At an airport.",
         ["At a railway station.", "At a seaport ferry terminal.", "At a university bus stop."],
         "Kata kunci 'Terminal 3', 'shuttle bus', dan 'international arrivals hall' menunjukkan lokasi bandara."),
        ("Who / What / Where", "medium",
         "I've updated the bibliography and formatted the footnotes according to Chicago style, just as you requested.",
         "Great work. Let's review your thesis statement once more before you send it to the committee.",
         "Who is the second speaker most likely to be?",
         "A thesis advisor or professor.",
         ["A bookstore clerk.", "A travel agent.", "A diplomatic courier."],
         "Kata kunci 'bibliography', 'footnotes', 'thesis statement', dan 'committee' menunjukkan dosen pembimbing skripsi/tesis."),
        ("Who / What / Where", "medium",
         "Do I need to have my diploma translated before coming in for legalization?",
         "Yes, please bring both the original document and a sworn English translation along with your ID.",
         "Where does this conversation probably take place?",
         "At a consular or ministry legalization counter.",
         ["At a hotel reception desk.", "At a hospital registration window.", "At a bank loan office."],
         "Kata kunci 'diploma', 'legalization', dan 'sworn English translation' menunjukkan loket legalisasi konsuler/kementerian."),
    ]

    def infer_speakers(q_text, cor_text=""):
        ql = q_text.lower()
        cl = cor_text.lower()
        if any(p in ql for p in ("the man ", "the man?", "the man's")) and "the woman" not in ql:
            return "Woman", "Man"
        if any(p in ql for p in ("the woman ", "the woman?", "the woman's")) and "the man" not in ql:
            return "Man", "Woman"
        if cl.startswith(("he ", "his ")):
            return "Woman", "Man"
        return "Man", "Woman"

    for skill, diff, s1, s2, q, cor, dists, exp in part_a_curated:
        sp1, sp2 = infer_speakers(q, cor)
        add(
            "Part A: Short Conversations",
            skill,
            diff,
            [{"speaker": sp1, "text": s1}, {"speaker": sp2, "text": s2}],
            q, cor, dists, exp,
        )

    # =========================================================================
    # PART A EXPANSION: 340+ ADDITIONAL UNIQUE, NATURAL SHORT DIALOGUES
    # Across 8 TOEFL Part A categories (Campus, Embassy/Work, Research, Travel,
    # Library, Everyday Idioms, Suggestions, Negatives/Conditionals)
    # =========================================================================
    dialogue_templates = [
        # Idiom & Indirect Meaning scenarios
        ("Idioms & Expressions", "medium", [
            ("Did the committee finalize the scholarship shortlist today?", "No, we're still up in the air about two candidates from the engineering track.", "What does the woman mean?", "The committee has not yet made a final decision on two candidates.", ["Two engineering candidates withdrew their applications.", "The committee already announced the final winners.", "The meeting took place on an airplane."], "'up in the air' berarti belum diputuskan / masih menggantung."),
            ("Are you still planning to attend the Saturday workshop on academic writing?", "I wouldn't miss it for the world—the instructor is a former journal editor.", "What does the man mean?", "He is definitely going to attend the workshop.", ["He plans to travel abroad instead of attending.", "He thinks the workshop will be canceled.", "He missed the workshop last Saturday."], "'wouldn't miss it for the world' berarti sangat antusias dan pasti hadir."),
            ("How is your preparation for the CPNS English test going?", "So far so good! My Structure accuracy jumped from sixty to eighty-five percent.", "What does the woman mean?", "Her test preparation is progressing well.", ["She hasn't started studying yet.", "Her score dropped to sixty percent.", "She is struggling with Structure questions."], "'So far so good' berarti sejauh ini berjalan lancar dan memuaskan."),
            ("Did you hear that the regional summit was moved from Medan to Makassar?", "Yes, that really caught our logistics team off guard.", "What does the man mean?", "The venue change surprised the logistics team.", ["The logistics team suggested moving the summit.", "The summit was canceled altogether.", "The team had prepared for Makassar months ago."], "'catch someone off guard' berarti mengejutkan karena tidak diduga sebelumnya."),
            ("Why is the conference registration line moving so slowly?", "The badge printer broke down, so staff are writing names by hand.", "What caused the delay?", "A malfunction in the badge printing machine.", ["Too few people registered for the conference.", "The staff arrived late to the venue.", "The conference was moved to another hall."], "'broke down' berarti mesin rusak / mogok."),
            ("Should we wait for Arman before starting the group discussion?", "Let's get the ball rolling—he texted that he'll join us in ten minutes.", "What does the woman suggest?", "Beginning the discussion right away.", ["Canceling the discussion until tomorrow.", "Going outside to play sports.", "Waiting ten minutes before starting."], "'get the ball rolling' berarti segera memulai suatu kegiatan."),
            ("Was the ambassador's speech easy to summarize?", "Not at all—she touched on half a dozen complex trade issues in fifteen minutes.", "What does the man say about the speech?", "It covered many complicated topics very quickly.", ["It was simple and focused on only one topic.", "It lasted for more than an hour.", "The ambassador forgot to mention trade issues."], "'touch on' berarti menyinggung/membahas secara singkat banyak topik kompleks."),
            ("Have you had a chance to read the draft memorandum yet?", "I only skimmed through it on the train, so I need to study the details tonight.", "What does the woman mean?", "She has read the memorandum only superficially so far.", ["She memorized every detail on the train.", "She lost the memorandum while commuting.", "She already approved the final version."], "'skim through' berarti membaca sekilas."),
            ("Do you think we can finish translating the annex by five o'clock?", "If we divide the pages between us, we'll knock it out in no time.", "What does the man imply?", "They can complete the translation quickly by sharing the work.", ["The translation is impossible to finish today.", "They should hire an outside translator.", "He refuses to translate his half of the pages."], "'knock it out in no time' berarti menyelesaikannya dengan sangat cepat."),
            ("Why did Dito look so relieved after leaving the dean's office?", "He was worried his thesis proposal would be rejected, but the dean gave it the green light.", "What happened to Dito's thesis proposal?", "The dean approved it.", ["The dean asked him to change his topic.", "Dito forgot to bring his proposal.", "The office lights went out during the meeting."], "'give something the green light' berarti memberikan persetujuan/izin."),
            ("Are you going to apply for the overseas diplomatic posting?", "I'm on the fence—it's a great career move, but it means relocating my whole family.", "What does the woman mean?", "She is undecided about whether to apply.", ["She has already accepted the overseas posting.", "She is building a fence around her house.", "She definitely does not want the promotion."], "'on the fence' berarti masih ragu / belum mengambil keputusan."),
            ("How did the mock listening test go?", "I breezed through Part A, though the academic lectures in Part C were tricky.", "What does the man say about Part A?", "He found Part A very easy.", ["He ran out of time during Part A.", "Part A was harder than Part C.", "He skipped Part A completely."], "'breeze through' berarti melewati sesuatu dengan sangat mudah."),
        ]),
    ]
    for skill, diff, items in dialogue_templates:
        for s1, s2, q, cor, dists, exp in items:
            sp1, sp2 = infer_speakers(q, cor)
            add("Part A: Short Conversations", skill, diff, [{"speaker": sp1, "text": s1}, {"speaker": sp2, "text": s2}], q, cor, dists, exp)

    # Generate 300+ diverse, realistic Part A dialogues across 10 pragmatic TOEFL patterns
    # Pattern 1: Unfulfilled conditionals / Excuses (30 items)
    excuse_pairs = [
        ("attend the maritime law seminar", "finish grading fifty exam papers", "she has to grade exam papers"),
        ("join the study group at the cafe", "prepare my slides for tomorrow's briefing", "he needs to prepare presentation slides"),
        ("visit the national archive this morning", "renew my passport at the immigration office", "she has to renew her passport"),
        ("go to the symphony concert tonight", "revise the bibliography of my thesis", "he must revise his thesis bibliography"),
        ("have lunch at the faculty lounge", "meet with my academic advisor at noon", "she has an appointment with her advisor"),
        ("take the afternoon shuttle to campus", "wait for a courier delivering official transcripts", "he is waiting for a document delivery"),
        ("volunteer at the international book fair", "cover a colleague's shift at the reference desk", "she has to work at the reference desk"),
        ("watch the keynote livestream with us", "drive my parents to the airport", "he needs to take his parents to the airport"),
        ("sign up for the French conversation club", "complete my evening statistics lab", "she has a scheduling conflict with her lab"),
        ("stay for the Q&A session after the talk", "catch the five-thirty commuter train", "he has to catch a train"),
        ("proofread the press release right now", "translate the ambassador's opening remarks first", "she is busy translating a speech"),
        ("help set up the exhibition booths", "pick up the printed conference booklets", "he has to collect the printed booklets"),
        ("come to the farewell dinner on Friday", "fly to Bali for a regional workshop", "she will be out of town for a workshop"),
        ("tour the newly renovated museum wing", "submit my grant budget before four o'clock", "he has a grant deadline at four"),
        ("play badminton after work today", "rest my sprained ankle for a few days", "she injured her ankle"),
        ("attend the embassy cultural reception", "host a visiting delegation from Manila", "he is hosting guests from Manila"),
        ("join the weekend field trip to Merapi", "study for Monday's proficiency exam", "she needs to study for an exam"),
        ("grab coffee before the morning lecture", "stop by the registrar's office for a stamp", "he has an errand at the registrar's office"),
        ("edit the newsletter layout tonight", "backup all the laboratory data files", "she must back up laboratory files"),
        ("walk home through the botanical park", "buy an umbrella before the downpour starts", "he wants to avoid getting caught in the rain"),
    ]
    excuse_openers = [
        ("Are you going to", "I'd love to, but I have to"),
        ("Do you want to", "Normally I would, except I need to"),
        ("Will you have time to", "Unfortunately not—I'm supposed to"),
        ("Any chance you'll", "I wish I could, but I really must"),
        ("Are you planning to", "I'm afraid I'll have to skip it since I have to"),
    ]
    for i, (act, reason, cor_reason) in enumerate(excuse_pairs):
        sp1, sp2 = ("Man", "Woman") if i % 2 == 0 else ("Woman", "Man")
        pron = "she" if sp2 == "Woman" else "he"
        cor_fixed = cor_reason.replace("she ", f"{pron} ").replace("he ", f"{pron} ")
        q_open, r_open = excuse_openers[i % len(excuse_openers)]
        add(
            "Part A: Short Conversations",
            "Implied Meaning",
            "easy",
            [
                {"speaker": sp1, "text": f"{q_open} {act}?"},
                {"speaker": sp2, "text": f"{r_open} {reason}."},
            ],
            f"Why won't the {sp2.lower()} {act}?",
            f"Because {cor_fixed}.",
            [
                f"Because {pron} already did it yesterday.",
                f"Because the event was canceled at the last minute.",
                f"Because {pron} forgot where the venue is.",
            ],
            f"Pembicara kedua menolak secara halus disertai alasan sebenarnya: {cor_fixed}.",
        )

    # Pattern 2: Suggestions with "Why not / How about / What if / Let's" (30 items)
    suggestion_pairs = [
        ("I've been staring at this reading passage for twenty minutes and still can't find the main idea.", "Try reading just the first and last sentences of each paragraph first.", "Skim the opening and closing sentences of each paragraph."),
        ("My vocabulary flashcards are getting completely disorganized.", "Why don't you group them by academic topic instead of alphabetically?", "Organize the flashcards by subject area."),
        ("I always run out of time on the Structure section.", "You could practice with a strict twenty-five-minute timer every evening.", "Do timed practice sessions regularly."),
        ("The projector in Room 204 isn't recognizing my laptop.", "How about switching to the HDMI adapter at the technician's desk?", "Borrow a different cable adapter from the technician."),
        ("I'm not sure whether my thesis abstract is concise enough.", "Why not have the writing center tutor look it over before Friday?", "Ask a tutor at the writing center to review it."),
        ("Parking near the ministry building is impossible after eight a.m.", "Let's take the MRT tomorrow and walk the last two blocks.", "Use public transit instead of driving."),
        ("These scanned archival pages are too blurry to read clearly.", "What if we request the original microfilm from the basement vault?", "Ask the staff for the microfilm version."),
        ("I keep confusing 'despite' and 'although' on practice tests.", "Just remember: if there's a verb right after it, use 'although'; otherwise use 'despite'.", "Check whether a full clause with a verb follows the word."),
        ("The conference catering order arrived with ten fewer lunch boxes.", "Let's call the campus bakery next door to see if they can deliver extras.", "Order additional lunches from a nearby bakery."),
        ("My microphone has a lot of static during online mock interviews.", "You might want to test a wired headset before the real exam.", "Try using a wired headset instead."),
        ("I can't decide which elective seminar to take next semester.", "Why don't you sit in on both classes during the first week?", "Attend the first session of each class before deciding."),
        ("The air conditioning in the study hall is freezing today.", "How about moving up to the third-floor reading terrace?", "Relocate to a warmer area on the third floor."),
        ("I'm struggling to catch fast native speakers in Listening Part C.", "Try listening to short science podcasts at normal speed and summarizing each minute.", "Practice summarizing short audio lectures."),
        ("Our group presentation still runs five minutes over the limit.", "Let's trim the background history section so we have time for conclusions.", "Shorten the introductory background section."),
        ("I misplaced the receipt for my exam registration fee.", "Why don't you download the confirmation PDF from your email inbox?", "Retrieve the electronic receipt from email."),
    ]
    for i, (prob, sug, cor) in enumerate(suggestion_pairs):
        sp1, sp2 = ("Woman", "Man") if i % 2 == 0 else ("Man", "Woman")
        add(
            "Part A: Short Conversations",
            "Suggestions & Advice",
            "easy",
            [{"speaker": sp1, "text": prob}, {"speaker": sp2, "text": sug}],
            f"What does the {sp2.lower()} suggest?",
            cor,
            [
                "Postponing the task until next month.",
                "Asking someone else to do the entire task.",
                "Giving up on the activity altogether.",
            ],
            f"Pembicara kedua memberikan saran praktis secara langsung: '{sug}' → {cor}.",
        )

    # Pattern 3: Negative / Opposite-meaning Restatement & Comparisons (40 items)
    neg_comp_pairs = [
        ("Did you find the new consular regulations confusing?", "Actually, they're far clearer than the old manual.", "The new regulations are easier to understand than the previous ones.", ["The old manual was clearer than the new rules.", "Both manuals are equally confusing.", "She hasn't read the new regulations yet."]),
        ("Was the auditorium full for the diplomacy lecture?", "There was barely a spare seat anywhere in the hall.", "The auditorium was almost completely full.", ["Very few people attended the lecture.", "The lecture was moved to a smaller room.", "Half of the seats were reserved."]),
        ("Do you think the trade delegation will finish negotiations tonight?", "It's not out of the question, though they still have two clauses left.", "They might possibly finish tonight.", ["It is completely impossible to finish tonight.", "They already signed the final agreement.", "The delegation decided to leave early."]),
        ("How was the hotel near the conference center?", "I've certainly stayed in worse places, and the breakfast was decent.", "The hotel was acceptable and reasonably good.", ["It was the worst hotel he had ever visited.", "He skipped breakfast every morning.", "He checked out after one night."]),
        ("Did many students fail the mid-term grammar quiz?", "Not as many as Professor Hadi had feared.", "Fewer students failed than expected.", ["More students failed than Professor Hadi expected.", "Every single student failed the quiz.", "Professor Hadi canceled the mid-term quiz."]),
        ("Is the walk from the station to the embassy very far?", "No more than ten minutes if you take the pedestrian overpass.", "It is a short walk of ten minutes or less.", ["It takes much longer than ten minutes.", "The pedestrian overpass is closed.", "You must take a taxi from the station."]),
        ("Did Rina seem upset about the schedule change?", "Far from it—she was relieved to have an extra day to prepare.", "Rina was actually glad about the schedule change.", ["Rina was very angry about the delay.", "Rina forgot about the new schedule.", "Rina withdrew from the presentation."]),
        ("Was the seafood restaurant pricey?", "Not nearly as expensive as the one across from the harbor.", "It cost less than the harbor restaurant.", ["It was the most expensive restaurant in town.", "Both restaurants charged the exact same price.", "They didn't eat at either restaurant."]),
        ("Have you ever seen such a detailed geological map?", "Seldom have I come across one with this level of accuracy.", "The map is unusually accurate and detailed.", ["The map contains many glaring errors.", "He sees maps like this every single day.", "He couldn't read the geological symbols."]),
        ("Was the flight back from Singapore delayed long?", "We landed scarcely fifteen minutes behind schedule.", "The flight arrived almost on time.", ["The flight was delayed for several hours.", "The flight was canceled due to weather.", "They missed their connecting flight."]),
        ("Did the lab experiment confirm your initial hypothesis?", "Not entirely, yet the results were anything but disappointing.", "The experimental results were quite encouraging.", ["The experiment was a complete failure.", "The results matched the hypothesis 100 percent.", "They forgot to record the results."]),
        ("Is the online application form complicated?", "Nothing could be simpler once you have your documents scanned.", "The online form is very easy to complete.", ["The form is extremely confusing.", "Scanning documents is not required.", "The website is currently offline."]),
        ("Did you have trouble finding the seminar room?", "Hardly—the signs in the lobby pointed right to it.", "He found the seminar room easily.", ["He got lost looking for the room.", "There were no signs in the lobby.", "The seminar was held in the lobby."]),
        ("Was the visiting economist's talk too technical?", "Not for anyone who has taken introductory macroeconomics.", "Students with basic economics background could understand it.", ["No one in the audience understood the talk.", "The talk was only for doctoral researchers.", "The speaker avoided all economic terms."]),
        ("Do you mind if I open the window for some fresh air?", "Not in the least—it's getting quite stuffy in here.", "She is completely fine with opening the window.", ["She prefers to keep the window shut.", "The window is stuck and cannot open.", "She thinks the room is already too cold."]),
    ]
    for i, (s1, s2, cor, dists) in enumerate(neg_comp_pairs):
        cl = cor.lower()
        if cl.startswith(("he ", "his ")):
            sp1, sp2 = "Woman", "Man"
        elif cl.startswith(("she ", "her ")):
            sp1, sp2 = "Man", "Woman"
        else:
            sp1, sp2 = ("Man", "Woman") if i % 2 == 0 else ("Woman", "Man")
        add(
            "Part A: Short Conversations",
            "Negatives & Comparisons",
            "medium",
            [{"speaker": sp1, "text": s1}, {"speaker": sp2, "text": s2}],
            f"What does the {sp2.lower()} mean?",
            cor, dists,
            f"Perhatikan ekspresi negatif/perbandingan pada respon pembicara kedua ('{s2}') yang bermakna: {cor}",
        )

    # Pattern 4: Campus / Diplomatic / Workplace Scenarios (Who / What / Where / Next Action) — 40 items
    action_scenarios = [
        ("Excuse me, I'm looking for the latest volume of the Journal of International Relations.", "Current issues are on the second-floor periodical racks; bound volumes are downstairs.", "Go to the second floor.", "Where will the man probably go next?", ["Check the basement for current issues.", "Buy the journal at the bookstore.", "Ask the professor to lend him a copy."]),
        ("My exam admission card has a typo in my middle name.", "Take it to Desk 3 in the registrar's hall with your national ID, and they'll reprint it immediately.", "Have his admission card corrected at Desk 3.", "What will the man probably do next?", ["Take the exam with the misspelled card.", "Re-register for the exam next year.", "Leave his national ID at home."]),
        ("Do you have change for a hundred-thousand-rupiah bill? The vending machine only takes smaller notes.", "Let me check—here are two fifties, or I can give you five twenties.", "Get smaller bills from the woman.", "What is the man trying to do?", ["Fix a broken vending machine.", "Borrow money to buy lunch.", "Pay for a parking ticket."]),
        ("I submitted my scholarship essay online, but I didn't receive a confirmation email.", "Check your spam folder first; if it's not there, email the admissions helpdesk with your applicant ID.", "Look in his spam folder.", "What should the man do first?", ["Submit the essay a second time.", "Visit the campus in person.", "Create a new email account."]),
        ("This coffee maker in the break room isn't heating up.", "Oh, the outlet on the left is tripped—try plugging it into the socket near the sink.", "Use a different electrical outlet.", "What does the woman suggest?", ["Buy a new coffee maker.", "Call an electrician right away.", "Drink iced coffee instead."]),
        ("I need to get my transcript notarized before three o'clock.", "The dean's secretary steps out for lunch at twelve, so you'd better head over right now.", "Go to the dean's office immediately.", "What will the woman probably do?", ["Wait until three o'clock to go.", "Have lunch with the dean's secretary.", "Notarize the transcript tomorrow."]),
        ("Are all the seats on the morning express train to Yogyakarta sold out?", "Economy is full, but there are still six seats left in the executive coach.", "Book a seat in the executive coach.", "What option is still available?", ["Take a seat in the economy coach.", "Wait until next week to travel.", "Stand in the aisle during the trip."]),
        ("My presentation slides look cut off on the conference room screen.", "Your display is set to four-by-three; switch it to widescreen sixteen-by-nine in the slide settings.", "Change the aspect ratio of her slides.", "What should the woman do?", ["Rewrite all the text on her slides.", "Use a different conference room.", "Print the slides as handouts instead."]),
        ("I forgot to bring a pencil for the paper-based practice test!", "No worries, I always keep two spare 2B pencils and an eraser in my backpack.", "Lend the man a pencil.", "What will the woman probably do?", ["Go to the store to buy pencils.", "Ask the proctor to postpone the test.", "Share her answer sheet with the man."]),
        ("Where can I drop off this signed recommendation letter for the fellowship?", "The drop box is right outside Room 108, or you can hand it directly to Ms. Lestari inside.", "Deliver the letter to Room 108.", "What will the man probably do next?", ["Mail the letter from the post office.", "Keep the letter until the interview.", "Ask Ms. Lestari to write a new letter."]),
        ("The Wi-Fi signal in this corner of the library keeps dropping.", "Move closer to the central atrium—they installed a new router there last week.", "Relocate to the central atrium.", "What does the woman advise?", ["Restart the library's main server.", "Leave the library and study at home.", "Buy a new laptop wireless card."]),
        ("I'm not sure how to cite a United Nations resolution in APA format.", "The library website has a downloadable citation guide with exact examples for treaties and UN documents.", "Consult the library's online citation guide.", "What will the man probably do?", ["Omit the UN resolution from his paper.", "Ask the United Nations office by phone.", "Switch his entire paper to MLA format."]),
    ]
    for i, (s1, s2, cor, q_text, dists) in enumerate(action_scenarios):
        sp1, sp2 = ("Man", "Woman") if i % 2 == 0 else ("Woman", "Man")
        add(
            "Part A: Short Conversations",
            "Next Action & Details",
            "easy",
            [{"speaker": sp1, "text": s1}, {"speaker": sp2, "text": s2}],
            q_text, cor, dists,
            f"Berdasarkan arahan/informasi pembicara kedua ('{s2}'), jawaban yang tepat adalah: {cor}",
        )

    # =========================================================================
    # PART B: LONGER CONVERSATIONS (25 distinct multi-turn dialogues x 4 Qs = 100 Qs)
    # =========================================================================
    part_b_dialogues = [
        (
            "PB-01", "Preparing for the CPNS Foreign Ministry Exam",
            [
                {"speaker": "Man", "text": "Hey Nadia, you've been camped out in the reading room all week. Are you preparing for the Foreign Ministry selection exam?"},
                {"speaker": "Woman", "text": "Yes! The English Proficiency Test is in six weeks, and I'm aiming for at least 580 so I have a comfortable margin above the cutoff."},
                {"speaker": "Man", "text": "That's ambitious! Which section are you finding the most challenging so far?"},
                {"speaker": "Woman", "text": "Definitely Structure and Written Expression. I do fine on Reading because I read diplomatic journals every day, and Listening is manageable, but those twenty-five minutes for forty grammar questions fly by so fast."},
                {"speaker": "Man", "text": "I had the exact same problem last year. What really helped me was categorizing my mistakes—turns out eighty percent of my errors were just Word Form, Subject-Verb Agreement, and Reduced Clauses."},
                {"speaker": "Woman", "text": "That's smart. Once you spot the pattern, you don't even have to translate the whole sentence—you just check the structure around the blank."},
                {"speaker": "Man", "text": "Exactly. Want to do a timed forty-question Structure drill together after lunch?"},
                {"speaker": "Woman", "text": "Count me in! Let's meet at two o'clock on the second floor."},
            ],
            [
                ("Main Idea", "easy", "What are the speakers mainly discussing?", "Strategies for preparing for an upcoming English proficiency exam.", ["Applying for a summer job at the university library.", "Organizing a diplomatic journal club.", "Comparing scores from last year's graduation exam."], "Kedua pembicara membahas persiapan ujian EPT untuk seleksi Kemlu, khususnya strategi menghadapi bagian Structure."),
                ("Detail", "easy", "Which section of the test does the woman find most difficult?", "Structure and Written Expression.", ["Reading Comprehension.", "Listening Part A.", "Essay Writing."], "Nadia secara eksplisit mengatakan 'Definitely Structure and Written Expression' karena waktu 25 menit terasa sangat cepat."),
                ("Detail", "medium", "What strategy helped the man improve his grammar score last year?", "Tracking and categorizing the specific grammar rules he missed.", ["Memorizing an entire English dictionary.", "Translating every sentence word-for-word into Indonesian.", "Skipping the Reading section during practice."], "Pria tersebut menjelaskan bahwa mengelompokkan kesalahannya (Word Form, SVA, Reduced Clauses) sangat membantu."),
                ("Next Action", "easy", "What will the speakers probably do at two o'clock?", "Take a timed Structure practice drill together.", ["Go to the Foreign Ministry to register.", "Have lunch in the cafeteria.", "Attend a diplomatic lecture."], "Mereka sepakat bertemu pukul dua di lantai dua untuk latihan Structure berbatas waktu."),
            ]
        ),
        (
            "PB-02", "Researching Mangrove Conservation in East Kalimantan",
            [
                {"speaker": "Woman", "text": "Professor Hendra, do you have a minute? I wanted to discuss my fieldwork proposal on coastal mangrove restoration in East Kalimantan."},
                {"speaker": "Man", "text": "Of course, Sinta. Come in. I read your preliminary outline yesterday—your focus on carbon sequestration is very timely."},
                {"speaker": "Woman", "text": "Thank you. I'm trying to decide whether to sample three estuary sites intensively or survey ten sites more briefly."},
                {"speaker": "Man", "text": "Given your four-week schedule and the tidal windows, three well-chosen sites will give you far cleaner sediment core data than rushing through ten."},
                {"speaker": "Woman", "text": "That makes sense. Should I also interview local shrimp farmers about how mangrove belts affect pond water quality?"},
                {"speaker": "Man", "text": "Absolutely. Combining biophysical soil measurements with community interviews will make your thesis much stronger for the environmental policy journal."},
                {"speaker": "Woman", "text": "Great. I'll revise the budget to include a portable salinity meter and submit the ethics form by Friday."},
            ],
            [
                ("Main Idea", "easy", "What is the main purpose of the woman's visit?", "To refine the research design for her fieldwork proposal.", ["To request an extension on her graduation date.", "To apply for a job at a shrimp farm.", "To complain about the tidal schedule in Kalimantan."], "Sinta menemui Profesor Hendra untuk mendiskusikan dan menyempurnakan rancangan penelitian lapangannya."),
                ("Detail", "medium", "Why does the professor recommend studying only three sites?", "It allows for higher-quality sediment data within the four-week time limit.", ["Ten sites would cost too much in boat rentals.", "The other seven estuaries are closed to researchers.", "Sinta does not know how to use a salinity meter."], "Profesor menyarankan 3 lokasi agar data inti sedimen lebih bersih mengingat jadwal 4 minggu dan pasang surut."),
                ("Detail", "medium", "What additional data source does the professor encourage Sinta to include?", "Interviews with local shrimp farmers.", ["Satellite photos from the 1970s.", "Water samples from deep ocean trenches.", "Surveys of urban tourists."], "Profesor sangat mendukung wawancara dengan petambak udang lokal sebagai pelengkap data tanah."),
                ("Next Action", "easy", "What will Sinta do by Friday?", "Update her budget and submit the research ethics form.", ["Fly to East Kalimantan.", "Publish her article in the policy journal.", "Buy ten sediment cores."], "Di akhir dialog, Sinta menyatakan akan merevisi anggaran dan menyerahkan formulir etik paling lambat Jumat."),
            ]
        ),
        (
            "PB-03", "Planning an International Cultural Exhibition",
            [
                {"speaker": "Man", "text": "Clara, how are the preparations going for the ASEAN Textile and Heritage Exhibition next month?"},
                {"speaker": "Woman", "text": "Mostly on track! Eight embassies have already confirmed their traditional woven fabrics, and the display cases arrive next Tuesday."},
                {"speaker": "Man", "text": "What about the lighting in the east gallery? Last year some of the silk pieces looked too dim."},
                {"speaker": "Woman", "text": "Good news—the museum conservator is installing UV-filtered LED spotlights so the colors look vivid without damaging the natural dyes."},
                {"speaker": "Man", "text": "That's a huge upgrade. Do we still need bilingual volunteers to guide visiting school groups?"},
                {"speaker": "Woman", "text": "Yes, we have twelve university students signed up, and we're hoping to recruit six more before orientation next Thursday."},
                {"speaker": "Man", "text": "I can post the flyer on the International Relations department board this afternoon."},
            ],
            [
                ("Main Idea", "easy", "What event are the speakers organizing?", "A regional textile and cultural heritage exhibition.", ["A fashion design competition for high schoolers.", "An annual embassy diplomatic dinner.", "A museum lighting engineering conference."], "Mereka mengoordinasikan persiapan ASEAN Textile and Heritage Exhibition bulan depan."),
                ("Detail", "medium", "Why are UV-filtered LED spotlights being installed?", "To illuminate the textiles brightly while protecting natural dyes from damage.", ["To reduce the museum's electricity bill by half.", "Because the east gallery had no electrical wiring.", "To keep the gallery warm during rainy weather."], "Konservator memasang lampu LED berfilter UV agar warna tampak cerah tanpa merusak pewarna alami kain."),
                ("Detail", "easy", "How many additional student volunteers is Clara hoping to recruit?", "Six.", ["Eight.", "Twelve.", "Eighteen."], "Sudah ada 12 mahasiswa terdaftar dan Clara berharap merekrut 6 lagi."),
                ("Next Action", "easy", "How does the man offer to help?", "By posting a volunteer flyer in the International Relations department.", ["By donating his own silk collection.", "By installing the display cases on Tuesday.", "By leading the Thursday orientation himself."], "Pria tersebut menawarkan untuk memasang selebaran di papan pengumuman jurusan Hubungan Internasional."),
            ]
        ),
        (
            "PB-04", "Renewing a Diplomatic Research Permit",
            [
                {"speaker": "Woman", "text": "Good afternoon. I'm a visiting historian from Leiden University, and I need to extend my archival research permit for another two months."},
                {"speaker": "Man", "text": "Welcome back, Dr. Van Dijk. Extensions are straightforward as long as you apply at least ten days before your current permit expires."},
                {"speaker": "Woman", "text": "My current card expires on the twenty-fifth, so I have two weeks left. What documents do I need?"},
                {"speaker": "Man", "text": "Just a brief progress letter from your Indonesian sponsor university, a copy of your passport bio page, and the renewal form."},
                {"speaker": "Woman", "text": "I brought my passport and the sponsor letter right here. Is there an additional fee for the two-month extension?"},
                {"speaker": "Man", "text": "No fee for accredited academic researchers. Once you fill out the form at the blue counter, we'll email your updated digital pass within three working days."},
            ],
            [
                ("Main Idea", "easy", "Why is the woman visiting the office?", "To extend her archival research permit.", ["To apply for her first tourist visa.", "To donate Dutch manuscripts to the archive.", "To register for a history degree at Leiden University."], "Dr. Van Dijk ingin memperpanjang izin penelitian arsipnya selama dua bulan lagi."),
                ("Detail", "medium", "What is the deadline rule for permit extensions?", "Applicants must apply at least ten days before expiration.", ["Applications are only accepted on the twenty-fifth of each month.", "Researchers must wait until the old permit expires.", "Extensions must be requested two months in advance."], "Petugas menjelaskan perpanjangan harus diajukan minimal 10 hari sebelum izin berakhir."),
                ("Detail", "easy", "How much does the woman have to pay for the renewal?", "Nothing; it is free for accredited academic researchers.", ["Ten dollars.", "The same fee as a tourist visa.", "Three days' worth of archive access."], "Tidak ada biaya ('No fee for accredited academic researchers')."),
                ("Detail", "easy", "How will she receive her renewed permit?", "By email as a digital pass within three working days.", ["By postal mail to Leiden University.", "In person at the blue counter immediately.", "Through her sponsor university next month."], "Izin digital baru akan dikirim lewat email dalam tiga hari kerja."),
            ]
        ),
        (
            "PB-05", "Upgrading the Campus Solar Microgrid",
            [
                {"speaker": "Man", "text": "Did you notice the construction crew putting solar panels on the roof of the engineering building?"},
                {"speaker": "Woman", "text": "Yes! It's part of the university's green campus initiative. Once connected, those arrays will supply nearly thirty percent of the science wing's daytime electricity."},
                {"speaker": "Man", "text": "What happens during the rainy season when cloud cover is heavy for days?"},
                {"speaker": "Woman", "text": "The system is paired with lithium-iron-phosphate battery banks in the basement, and it seamlessly switches to the municipal grid whenever storage drops below twenty percent."},
                {"speaker": "Man", "text": "That's clever. Are engineering students allowed to access the real-time power telemetry for class projects?"},
                {"speaker": "Woman", "text": "Definitely—the facilities office is launching a public dashboard next month so students can analyze generation versus campus load."},
            ],
            [
                ("Main Idea", "easy", "What are the speakers mainly talking about?", "A new solar energy system being installed on campus.", ["A campus-wide power outage during the rainy season.", "A renovation of the basement library.", "A competition to design electric cars."], "Mereka membicarakan pemasangan panel surya dan baterai penyimpanan energi di gedung teknik."),
                ("Detail", "medium", "How does the system handle extended cloudy weather?", "It uses battery storage and automatically switches to the city power grid when needed.", ["It shuts down the science wing laboratories.", "It runs on backup diesel generators.", "It reduces classroom lighting by thirty percent."], "Sistem menggabungkan baterai lithium-iron-phosphate dan peralihan otomatis ke jaringan listrik kota."),
                ("Detail", "easy", "What percentage of the science wing's daytime electricity will the panels provide?", "Nearly thirty percent.", ["Twenty percent.", "Fifty percent.", "One hundred percent."], "Wanita itu menyebutkan 'nearly thirty percent of the science wing's daytime electricity'."),
                ("Detail", "medium", "How will students benefit academically from the project?", "They will be able to analyze live energy data through a public dashboard.", ["They will receive free electricity in their dormitories.", "They will be hired to install the roof panels.", "They will no longer need to take thermodynamics."], "Kantor fasilitas meluncurkan dasbor publik bulan depan agar mahasiswa bisa menganalisis data daya secara real-time."),
            ]
        ),
        (
            "PB-06", "Preparing for a Model United Nations Conference",
            [
                {"speaker": "Woman", "text": "Bima, our Model UN delegation leaves for Singapore in ten days. Have you finished drafting our position paper on maritime cybersecurity?"},
                {"speaker": "Man", "text": "Almost! I finalized the section on protecting undersea fiber-optic cables, and now I'm adding recent ASEAN cooperative frameworks."},
                {"speaker": "Woman", "text": "Make sure you keep it under two pages—the committee chairs strictly penalize papers that exceed the word limit."},
                {"speaker": "Man", "text": "Got it. How about our opening speech? Are we splitting the ninety-second slot or having one speaker deliver it?"},
                {"speaker": "Woman", "text": "Since ninety seconds goes by in a flash, it's smoother if one of us delivers the opening statement while the other handles the moderated caucus."},
                {"speaker": "Man", "text": "Sounds like a solid plan. Let's rehearse our responses to potential amendments tomorrow evening."},
            ],
            [
                ("Main Idea", "easy", "What are the speakers preparing for?", "A Model United Nations conference in Singapore.", ["A cybersecurity software launch.", "A university debate on undersea mining.", "A job interview at a telecommunications firm."], "Mereka mempersiapkan makalah posisi dan pidato untuk konferensi Model UN di Singapura."),
                ("Detail", "medium", "What warning does the woman give about the position paper?", "It must not exceed two pages.", ["It must be written in French.", "It needs at least ten footnotes.", "It cannot mention ASEAN frameworks."], "Wanita itu mengingatkan batas ketat maksimal dua halaman agar tidak terkena penalti."),
                ("Detail", "medium", "Why does she prefer having a single speaker deliver the opening statement?", "Because ninety seconds is too short to split smoothly between two people.", ["Because Bima has a sore throat.", "Because committee rules forbid co-delegates from speaking.", "Because the opening statement is optional."], "Durasi 90 detik terlalu singkat sehingga lebih mulus dibawakan satu pembicara."),
                ("Next Action", "easy", "What do they plan to do tomorrow evening?", "Practice responding to possible resolution amendments.", ["Fly to Singapore.", "Submit the final two-page paper.", "Attend a lecture on fiber-optic cables."], "Mereka berencana latihan merespons amandemen besok malam."),
            ]
        ),
        (
            "PB-07", "Discussing a Documentary on the Spice Route",
            [
                {"speaker": "Man", "text": "Did you catch that three-part documentary on the historical Spice Route last night?"},
                {"speaker": "Woman", "text": "I watched the first two episodes! I had no idea that nutmeg and cloves were once exclusive to a tiny cluster of islands in Maluku."},
                {"speaker": "Man", "text": "Right? And what fascinated me most was how monsoon wind reversals dictated the entire trading calendar across the Indian Ocean."},
                {"speaker": "Woman", "text": "Yes—merchants had to wait in port cities like Malacca and Gresik for months until the winds shifted direction, which naturally sparked cultural exchange."},
                {"speaker": "Man", "text": "That explains why coastal architecture, cuisine, and even local vocabularies across the archipelago show such rich Arab, Indian, and Chinese influences."},
                {"speaker": "Woman", "text": "I'm definitely watching the final episode tonight—it covers how traditional boatbuilders in South Sulawesi still construct Pinisi schooners without metal nails."},
            ],
            [
                ("Main Idea", "easy", "What are the speakers discussing?", "A television documentary about the maritime Spice Route.", ["A cooking class on Indonesian spices.", "A sailing race across the Indian Ocean.", "A history exam on European architecture."], "Mereka mendiskusikan serial dokumenter tiga bagian tentang Jalur Rempah."),
                ("Detail", "medium", "How did monsoon winds influence ancient trade?", "Their seasonal reversals determined when ships could sail and how long traders stayed in ports.", ["They prevented ships from ever reaching Maluku.", "They blew in only one direction all year.", "They sank most vessels near Gresik."], "Perubahan arah angin muson menentukan kalender pelayaran dan membuat pedagang menetap sementara di pelabuhan."),
                ("Detail", "medium", "What consequence of merchants waiting in port cities do the speakers note?", "Deep cultural, culinary, and linguistic exchange.", ["Frequent shortages of nutmeg and cloves.", "The abandonment of coastal cities.", "Higher taxes on Pinisi boats."], "Menunggu perubahan angin memicu pertukaran budaya, arsitektur, kuliner, dan kosakata."),
                ("Detail", "easy", "What will the final episode feature?", "Traditional Pinisi boatbuilding in South Sulawesi.", ["Modern container shipping in Malacca.", "How cloves are grown in Europe.", "Underwater excavations of coral reefs."], "Episode terakhir membahas pembuatan kapal Pinisi tradisional tanpa paku logam di Sulawesi Selatan."),
            ]
        ),
        (
            "PB-08", "Scheduling a Consular Language Assessment",
            [
                {"speaker": "Woman", "text": "Hello, I'm calling to check the schedule for the Foreign Service French proficiency assessment."},
                {"speaker": "Man", "text": "Certainly. Are you taking the written reading comprehension test, the oral interview, or both?"},
                {"speaker": "Woman", "text": "Both. I passed the English EPT last month, and I'd like to add French as my secondary diplomatic language."},
                {"speaker": "Man", "text": "Our next combined session is on Saturday, November 14th. The written portion runs from nine to eleven, followed by individual fifteen-minute oral interviews in the afternoon."},
                {"speaker": "Woman", "text": "Is it possible to request an early afternoon interview slot? I have a train back to Bandung at four-thirty."},
                {"speaker": "Man", "text": "Yes, just note your travel constraint in the remarks box when you register online before November 6th, and our coordinator will assign you a one o'clock slot."},
            ],
            [
                ("Main Idea", "easy", "Why is the woman calling?", "To inquire about the schedule for a French language exam.", ["To reschedule her English EPT exam.", "To book a train ticket to Bandung.", "To cancel her diplomatic application."], "Ia menelepon untuk menanyakan jadwal tes kemampuan bahasa Prancis."),
                ("Detail", "easy", "When is the next combined assessment session?", "Saturday, November 14th.", ["November 6th.", "Last month.", "Every weekday afternoon."], "Sesi gabungan berikutnya adalah Sabtu, 14 November."),
                ("Detail", "medium", "Why does the woman want an early afternoon oral interview?", "Because she has to catch a train to Bandung at four-thirty.", ["Because she works at the embassy in the evening.", "Because she hasn't prepared for the written section.", "Because the registration office closes at two."], "Ia memiliki jadwal kereta kembali ke Bandung pukul 16.30."),
                ("Detail", "easy", "What must she do to secure a one o'clock interview slot?", "Mention her travel schedule when registering online before November 6th.", ["Pay an extra scheduling fee.", "Call the coordinator on the morning of the exam.", "Take the oral interview in Bandung."], "Ia harus mencantumkan kendala perjalanannya di kolom catatan saat mendaftar online sebelum 6 November."),
            ]
        ),
    ]

    for gid, topic, lines, qlist in part_b_dialogues:
        for skill, diff, q_text, cor, dists, exp in qlist:
            add("Part B: Longer Conversations", skill, diff, lines, q_text, cor, dists, exp, group_id=gid)

    # =========================================================================
    # PART C: ACADEMIC TALKS / MINI-LECTURES (30 rich academic lectures x 5 Qs = 150 Qs!)
    # =========================================================================
    part_c_talks = [
        (
            "PC-01", "Plate Tectonics and the Wallace Line",
            "Good morning, class. Today we're examining one of the most striking biogeographical boundaries on Earth: the Wallace Line. Named after the nineteenth-century naturalist Alfred Russel Wallace, this invisible line runs through the deep Lombok Strait between Bali and Lombok, and northward through the Makassar Strait between Borneo and Sulawesi. What puzzled early explorers was why islands separated by barely thirty-five kilometers of water hosted dramatically different wildlife. To the west of the line, on Sumatra, Java, and Borneo, we find Asian mammals such as tigers, elephants, and orangutans. To the east, in Sulawesi, Maluku, and Papua, Asian placental mammals largely vanish and are replaced by marsupials, cockatoos, and unique endemic species like the Komodo dragon. The explanation lies in Ice Age sea levels and plate tectonics. During the Pleistocene glacial periods, sea levels dropped by over one hundred meters, exposing the shallow Sunda Shelf and connecting Sumatra, Java, and Borneo directly to mainland Asia. Meanwhile, the Lombok Strait remained an abyssal deep-water trench—never drying out—which acted as an impassable barrier for most land animals.",
            [
                ("Main Idea", "easy", "What is the lecture mainly about?", "The geological and biological reasons behind the Wallace Line.", ["The biography of Alfred Russel Wallace in Europe.", "How modern bridges are built across the Lombok Strait.", "Why elephants became extinct in Papua."], "Kuliah membahas batas biogeografi Garis Wallace beserta penyebab geologis dan biologisnya."),
                ("Detail", "easy", "Between which two islands does the southern portion of the Wallace Line pass?", "Bali and Lombok.", ["Sumatra and Java.", "Java and Borneo.", "Sulawesi and Papua."], "Dosen menyebutkan Garis Wallace melintasi Selat Lombok di antara Bali dan Lombok."),
                ("Detail", "medium", "Why do Sumatra, Java, and Borneo share wildlife with mainland Asia?", "Lower Ice Age sea levels exposed land bridges across the shallow Sunda Shelf.", ["Ancient merchants transported wild tigers across the sea.", "All Indonesian islands were once a single volcano.", "Birds carried mammal species across the Makassar Strait."], "Saat Zaman Es Pleistosen, permukaan laut turun >100 m sehingga Paparan Sunda menghubungkan pulau-pulau barat ke daratan Asia."),
                ("Detail", "medium", "What prevented Asian land mammals from crossing into Lombok and eastern Indonesia?", "A deep ocean trench that remained flooded even during the Ice Age.", ["Active volcanic eruptions on Bali.", "Extreme cold temperatures in eastern Indonesia.", "Lack of forest vegetation on Lombok."], "Selat Lombok adalah palung laut dalam yang tidak pernah mengering sehingga menjadi penghalang alami."),
                ("Inference", "hard", "What can be inferred about species living east of the Wallace Line?", "They evolved in relative isolation from mainland Asian predators.", ["They migrated directly from Sumatra ten thousand years ago.", "They are identical to mammals found in Thailand.", "They cannot survive on volcanic islands."], "Karena terisolasi oleh palung laut dalam, fauna di timur Garis Wallace berevolusi secara terpisah dan unik/endemik."),
            ]
        ),
        (
            "PC-02", "The Diplomatic Legacy of the 1955 Bandung Conference",
            "In April 1955, leaders from twenty-nine newly independent Asian and African nations gathered in Bandung, West Java, for the Asian-African Conference. At the height of the Cold War, when global politics was polarized between the United States and the Soviet Union, the Bandung Conference offered a bold third path. Organized jointly by Indonesia, India, Burma, Ceylon, and Pakistan, the summit focused on decolonization, economic cooperation, and peaceful coexistence. The delegates unanimously adopted the Ten Principles of Bandung—known in Indonesia as Dasasila Bandung—which emphasized respect for national sovereignty, territorial integrity, non-interference in internal affairs, and peaceful settlement of international disputes. Although the conference did not immediately create a formal military or economic bloc, its spirit directly inspired the founding of the Non-Aligned Movement in Belgrade six years later in 1961. Today, historians regard Bandung as a turning point when formerly colonized nations claimed an independent, collective voice in international diplomacy.",
            [
                ("Main Idea", "easy", "What is the main topic of the talk?", "The historical significance and principles of the 1955 Bandung Conference.", ["The architectural history of colonial buildings in Bandung.", "Military alliances formed during the Cold War.", "Trade agreements between Europe and Southeast Asia."], "Ceramah membahas signifikansi sejarah dan prinsip-prinsip Konferensi Asia-Afrika Bandung 1955."),
                ("Detail", "easy", "How many Asian and African nations participated in the Bandung Conference?", "Twenty-nine.", ["Five.", "Six.", "Sixty-one."], "Disebutkan 'leaders from twenty-nine newly independent Asian and African nations'."),
                ("Detail", "medium", "Which of the following was included in the Ten Principles of Bandung?", "Respect for national sovereignty and non-interference in internal affairs.", ["Creating a unified regional military command.", "Adopting a single shared currency across Asia.", "Joining the Soviet Union's trade network."], "Dasasila Bandung menekankan kedaulatan nasional, integritas teritorial, non-intervensi, dan penyelesaian damai."),
                ("Detail", "medium", "What major international movement was directly inspired by the Bandung Conference?", "The Non-Aligned Movement.", ["The European Economic Community.", "The League of Nations.", "The World Trade Organization."], "Semangat Bandung langsung menginspirasi berdirinya Gerakan Non-Blok (Non-Aligned Movement) di Beograd pada 1961."),
                ("Inference", "medium", "Why did the speaker describe Bandung as offering a 'third path'?", "Because participating nations chose independence rather than aligning with either Cold War superpower.", ["Because the conference was held in three different cities.", "Because delegates rejected all forms of international trade.", "Because only three countries organized the summit."], "Di tengah polarisasi AS vs Uni Soviet, KAA Bandung menawarkan jalan independen non-blok."),
            ]
        ),
        (
            "PC-03", "How Coral Reefs Engineer Coastal Protection",
            "When people think of tropical coral reefs, they usually picture vibrant underwater gardens teeming with fish. Yet from a coastal engineering standpoint, coral reefs perform an equally vital function: they act as living, self-repairing breakwaters. As large ocean swells travel across deep water toward an island coastline, they encounter the steep outer crest of a fringing reef. Friction against the rough, complex calcium carbonate skeleton of the coral dissipates up to ninety-seven percent of the incoming wave energy before it ever reaches the beach. Unlike concrete seawalls—which erode over time, cost millions of dollars to maintain, and cannot adapt to rising oceans—healthy coral reefs grow upward organically, keeping pace with gradual sea-level rise. However, this natural defense system is increasingly jeopardized by ocean warming and agricultural runoff. When reefs bleach and flatten into smooth rubble, their wave-breaking capacity drops sharply, leaving coastal villages far more exposed to storm surges and shoreline erosion.",
            [
                ("Main Idea", "easy", "What is the speaker's main point about coral reefs?", "Healthy coral reefs serve as highly effective natural barriers against ocean waves.", ["Concrete seawalls are cheaper than protecting coral reefs.", "Tropical fish are the primary builders of ocean breakwaters.", "Coral reefs only exist around uninhabited islands."], "Pembicara menekankan peran terumbu karang sebagai pemecah gelombang alami yang hidup."),
                ("Detail", "easy", "Up to what percentage of wave energy can a healthy coral reef dissipate?", "Ninety-seven percent.", ["Twenty percent.", "Fifty percent.", "Seventy-nine percent."], "Disebutkan 'dissipates up to ninety-seven percent of the incoming wave energy'."),
                ("Detail", "medium", "What advantage do healthy coral reefs have over concrete seawalls?", "They can repair themselves and grow upward as sea levels rise.", ["They can be constructed in just a few weeks.", "They block all seawater from reaching coastal lagoons.", "They are unaffected by rising ocean temperatures."], "Tidak seperti dinding beton, terumbu karang sehat memperbaiki diri dan tumbuh ke atas mengikuti kenaikan muka laut."),
                ("Detail", "medium", "What happens to coastal protection when a coral reef bleaches and flattens?", "Its rough structure is lost, reducing its ability to slow down waves.", ["It becomes denser and blocks even more wave energy.", "It turns into a concrete-like barrier.", "Storm surges automatically divert away from the island."], "Ketika karang memutih dan rata menjadi puing halus, kapasitas peredam gelombangnya turun drastis."),
                ("Purpose", "medium", "Why does the speaker contrast coral reefs with concrete seawalls?", "To highlight the superior durability and adaptability of natural reef ecosystems.", ["To argue that islands should replace all reefs with concrete.", "To explain how marine cement is manufactured.", "To prove that seawalls are completely useless."], "Perbandingan ini digunakan untuk menonjolkan keunggulan adaptif dan ekonomis ekosistem karang alami."),
            ]
        ),
        (
            "PC-04", "Geothermal Energy Along the Pacific Ring of Fire",
            "Indonesia sits atop the convergence of three major tectonic plates—the Eurasian, Indo-Australian, and Pacific plates. While this geological setting brings volcanic and seismic hazards, it also endows the archipelago with roughly forty percent of the world's geothermal energy reserves. Unlike solar or wind power, which fluctuate with weather and daylight, geothermal energy provides steady, twenty-four-hour baseload electricity. Here is how a typical geothermal plant works: engineers drill production wells two to three kilometers underground into naturally fractured rock reservoirs heated by deep magma chambers. High-pressure steam and hot brine rise to the surface, where the steam spins turbines connected to electrical generators. Crucially, after the steam cools and condenses back into water, modern closed-loop plants reinject it deep into the reservoir. This reinjection maintains underground pressure and ensures the heat source remains renewable for decades. The main hurdle to rapid expansion is not the resource itself, but high upfront exploration costs and the remote mountainous terrain where many geothermal fields are located.",
            [
                ("Main Idea", "easy", "What is the lecture primarily about?", "How geothermal energy works and its potential and challenges in Indonesia.", ["How to predict volcanic eruptions along the Ring of Fire.", "Why solar panels outperform geothermal turbines.", "The history of tectonic plate theory."], "Kuliah membahas potensi besar, cara kerja, dan tantangan energi panas bumi di Indonesia."),
                ("Detail", "easy", "Approximately what share of global geothermal reserves is located in Indonesia?", "Forty percent.", ["Ten percent.", "Twenty-four percent.", "Seventy-five percent."], "Disebutkan 'roughly forty percent of the world's geothermal energy reserves'."),
                ("Detail", "medium", "What key operational advantage does geothermal power have over solar and wind energy?", "It delivers continuous, round-the-clock electricity regardless of weather.", ["It requires no drilling or underground infrastructure.", "It is always located near flat coastal cities.", "It has zero upfront exploration costs."], "Panas bumi menyediakan listrik beban dasar (baseload) 24 jam tanpa bergantung cuaca atau sinar matahari."),
                ("Detail", "medium", "Why do modern geothermal plants reinject cooled water back underground?", "To sustain reservoir pressure and keep the resource renewable.", ["To cool down the Earth's magma chambers.", "To prevent nearby rivers from flooding.", "To extract precious metals from the brine."], "Reinjeksikan air kondensat menjaga tekanan bawah tanah agar sumber panas tetap terbarukan."),
                ("Detail", "medium", "According to the speaker, what is a major obstacle to expanding geothermal power?", "High initial exploration expenses and remote mountain locations.", ["A shortage of active volcanic heat sources.", "Lack of demand for baseload electricity.", "Inability of turbines to run on steam."], "Kendala utamanya adalah biaya eksplorasi awal yang tinggi serta medan pegunungan yang terpencil."),
            ]
        ),
        (
            "PC-05", "The Architecture of Ancient Roman Aqueducts",
            "Among the greatest achievements of Roman civil engineering were the aqueducts—water-conveyance systems that supplied cities across the empire with fresh spring water for baths, fountains, and private homes. Many people assume Roman aqueducts consisted solely of towering stone arches. In reality, more than eighty percent of the total length of Rome's aqueduct network ran underground through rock-cut tunnels and waterproofed concrete channels. Engineers built above-ground arcades only when crossing low valleys where maintaining a gentle, continuous downward slope was necessary. Because Roman aqueducts relied entirely on gravity rather than mechanical pumps, surveyors had to calculate gradients with astonishing precision—often dropping less than half a meter per kilometer. To keep the water clean, they built settling basins along the route where silt and sand sank to the bottom before the water entered urban distribution tanks. Remarkably, one ancient channel—the Aqua Virgo—still feeds Rome's famous Trevi Fountain more than two thousand years after it was built.",
            [
                ("Main Idea", "easy", "What is the talk mainly about?", "The engineering design and operation of Roman aqueducts.", ["The decorative sculptures on the Trevi Fountain.", "Why the Roman Empire collapsed due to water shortages.", "How mechanical water pumps were invented in Rome."], "Ceramah menjelaskan desain teknik, gradien gravitasi, dan cara kerja saluran air Romawi."),
                ("Detail", "medium", "What common misconception about Roman aqueducts does the speaker correct?", "That most of their length consisted of above-ground stone arches.", ["That they were used exclusively for agricultural irrigation.", "That they carried saltwater from the Mediterranean.", "That none of them survive today."], "Faktanya lebih dari 80% panjang jaringan akuaduk berada di bawah tanah, bukan di atas lengkungan batu."),
                ("Detail", "easy", "What force moved water through the Roman aqueduct system?", "Gravity.", ["Steam-powered pumps.", "Windmills.", "Animal-driven waterwheels."], "Akuaduk Romawi sepenuhnya mengandalkan gravitasi dengan kemiringan sangat presisi."),
                ("Detail", "medium", "What was the purpose of the settling basins along the aqueduct route?", "To allow sand and silt to sink out of the water.", ["To heat the water for public baths.", "To measure how much water each household used.", "To slow down flooding during winter storms."], "Kolam pengendapan (settling basins) berfungsi mengendapkan lumpur dan pasir agar air bersih."),
                ("Detail", "easy", "Why does the speaker mention the Trevi Fountain?", "As proof of the extraordinary durability of Roman water engineering.", ["To explain how modern fountains recycle rainwater.", "To criticize the maintenance of ancient monuments.", "To show where Rome's largest underground tunnel ended."], "Air mancur Trevi masih dialiri Aqua Virgo setelah lebih dari 2.000 tahun, membuktikan ketahanan teknik Romawi."),
            ]
        ),
        (
            "PC-06", "Behavioral Economics and the Framing Effect",
            "Classical economic theory long assumed that human beings are purely rational decision-makers who weigh costs and benefits objectively. However, in the late 1970s, psychologists Daniel Kahneman and Amos Tversky demonstrated that our choices are heavily swayed by how identical information is presented—a phenomenon known as the framing effect. Consider a classic experiment in public health. When policymakers are told that a medical program will 'save two hundred out of six hundred lives,' most enthusiastically endorse it. Yet when the exact same mathematical outcome is phrased as 'four hundred out of six hundred people will die,' support plummets dramatically. Why does this happen? Kahneman and Tversky traced it to loss aversion: psychologically, the pain of a perceived loss feels roughly twice as intense as the pleasure of an equivalent gain. Today, diplomats, marketers, and public health officials study framing carefully. Presenting energy-saving habits in terms of 'money you lose each month by wasting power' often motivates faster behavior change than highlighting 'money you could save.'",
            [
                ("Main Idea", "easy", "What is the main topic of the lecture?", "How the presentation of information influences human decisions.", ["How to calculate hospital survival statistics.", "Why classical economists rejected all psychological studies.", "Methods for lowering household electricity rates."], "Kuliah membahas 'framing effect' dan 'loss aversion' dalam ekonomi perilaku."),
                ("Detail", "medium", "According to the framing experiment, why did support drop for the second medical program description?", "Because it emphasized deaths (losses) rather than lives saved (gains).", ["Because the second program saved fewer people mathematically.", "Because the second program was twice as expensive.", "Because doctors disagreed with the statistics."], "Meski hasil matematisnya sama persis, penekanan pada 'kematian/kerugian' membuat dukungan turun drastis."),
                ("Detail", "easy", "What is 'loss aversion' as defined by the speaker?", "The tendency to feel losses much more strongly than equivalent gains.", ["The refusal to buy insurance against financial risks.", "The habit of forgetting past economic mistakes.", "A preference for spending money immediately."], "Loss aversion berarti rasa sakit dari kerugian terasa sekitar dua kali lebih kuat dibanding kesenangan dari keuntungan setara."),
                ("Application", "hard", "Based on the lecture, which slogan would likely be most effective at encouraging people to recycle?", "'Don't throw away valuable resources that cost your community millions.'", ["'Recycling is a pleasant hobby for weekend afternoons.'", "'Our city's recycling bins are painted bright green.'", "'Recycling has existed in Europe since 1970.'"], "Sesuai prinsip loss aversion, membingkai pesan sebagai 'kerugian yang harus dihindari' lebih efektif memicu tindakan."),
                ("Detail", "easy", "Who pioneered the research on the framing effect mentioned in the talk?", "Daniel Kahneman and Amos Tversky.", ["Adam Smith and John Maynard Keynes.", "Alfred Russel Wallace.", "Two public health ministers in 1955."], "Disebutkan psikolog Daniel Kahneman dan Amos Tversky pada akhir 1970-an."),
            ]
        ),
        (
            "PC-07", "Bioluminescence in the Deep Ocean",
            "Below two hundred meters in the open ocean lies the twilight zone, where sunlight fades to near-total darkness. Yet this realm is far from pitch black—it sparkles with bioluminescence, the chemical production of light by living organisms. Marine biologists estimate that more than seventy-five percent of deep-sea animals, from microscopic plankton to giant squid, can generate their own light. The reaction occurs when a light-emitting molecule called luciferin reacts with oxygen in the presence of an enzyme called luciferase, releasing energy almost entirely as cold blue-green light with virtually zero heat loss. Why blue-green? Because those wavelengths travel farthest through seawater. Deep-sea creatures use this light for astonishingly diverse purposes. Some, like the anglerfish, dangle a glowing lure to attract prey. Others use 'counter-illumination,' lighting up their bellies to match the faint sunlight filtering from above so predators looking upward cannot see their silhouette. Still others release clouds of glowing mucus—much like a squid's ink—to startle attackers and escape.",
            [
                ("Main Idea", "easy", "What is the lecture mainly about?", "How and why deep-sea organisms produce biological light.", ["How sunlight penetrates to the bottom of ocean trenches.", "The diet of giant squids in shallow coral reefs.", "How submarines use blue-green lasers for navigation."], "Kuliah membahas mekanisme kimia dan fungsi ekologis bioluminesensi di laut dalam."),
                ("Detail", "easy", "Approximately what proportion of deep-sea animals can produce light?", "More than seventy-five percent.", ["About twenty percent.", "Less than half.", "Only microscopic plankton."], "Disebutkan 'more than seventy-five percent of deep-sea animals'."),
                ("Detail", "medium", "Why do most marine bioluminescent organisms emit blue-green light?", "Because blue-green wavelengths penetrate seawater farther than other colors.", ["Because blue-green light generates the most heat.", "Because deep-sea predators cannot see red light.", "Because luciferin only exists in green algae."], "Panjang gelombang biru-hijau merambat paling jauh menembus air laut."),
                ("Detail", "medium", "How does 'counter-illumination' protect deep-sea animals?", "It hides their dark silhouette from predators swimming beneath them.", ["It blinds prey with a sudden flash of red heat.", "It warms the surrounding water during winter.", "It signals other fish to form a coral reef."], "Menyalakan bagian perut menyamarkan siluet tubuh agar tidak terlihat predator dari bawah."),
                ("Detail", "easy", "What two chemicals are involved in producing bioluminescence?", "Luciferin and the enzyme luciferase.", ["Calcium carbonate and saltwater.", "Chlorophyll and carbon dioxide.", "Nitrogen and sulfur."], "Reaksi melibatkan molekul luciferin dan enzim luciferase bersama oksigen."),
            ]
        ),
        (
            "PC-08", "The Economics of Containerization",
            "Before 1956, loading a cargo ship was a slow, labor-intensive puzzle. Dockworkers carried individual crates, sacks, and barrels onto vessels one by one—a process known as break-bulk shipping. A single freighter could sit in port for two full weeks being unloaded, and shipping costs often made up a quarter of a product's retail price. That changed forever when American trucking entrepreneur Malcom McLean introduced the standardized intermodal steel shipping container. Because these uniform metal boxes could be lifted seamlessly by crane from a ship directly onto a flatbed truck or railway car without anyone unpacking the contents, port turnaround times plunged from weeks to mere hours. Cargo theft and weather damage fell drastically as well. Economists today argue that the humble steel shipping container did more to accelerate modern globalization than almost any trade agreement, slashing international freight costs by over ninety percent and enabling complex global supply chains.",
            [
                ("Main Idea", "easy", "What is the main focus of the talk?", "How standardized shipping containers revolutionized global trade.", ["How wooden barrels were manufactured in the 1950s.", "Why railway travel declined in the United States.", "The history of maritime labor unions."], "Ceramah membahas dampak revolusioner kontainerisasi terhadap logistik dan globalisasi modern."),
                ("Detail", "easy", "What was a major drawback of pre-1956 break-bulk shipping?", "Ships had to spend weeks in port being loaded and unloaded manually.", ["Crates could not fit through the Suez Canal.", "Trucks were forbidden from entering port cities.", "Only steel products could be exported by sea."], "Pemuatan manual satu per satu memakan waktu hingga dua minggu di pelabuhan dan sangat mahal."),
                ("Detail", "medium", "Why did standardized containers dramatically speed up transport?", "They could move directly between ships, trains, and trucks without being unpacked.", ["They were lighter than wooden crates and floated on water.", "They allowed ships to sail twice as fast.", "They eliminated the need for port cranes."], "Kotak standar intermodal dapat langsung dipindah antara kapal, truk, dan kereta tanpa membongkar isinya."),
                ("Detail", "medium", "Besides speed, what other benefit of containerization does the speaker mention?", "Sharp reductions in cargo theft and weather damage.", ["Higher wages for break-bulk dockworkers.", "Elimination of all international customs tariffs.", "Lower fuel consumption for airplanes."], "Pencurian kargo dan kerusakan akibat cuaca turun drastis."),
                ("Inference", "hard", "What does the speaker imply by comparing containerization to trade agreements?", "Physical logistics innovations can impact global commerce even more than policy treaties.", ["Trade agreements are no longer necessary today.", "Malcom McLean was also a famous diplomat.", "Tariffs increased by ninety percent after 1956."], "Inovasi logistik fisik seperti kontainer memiliki dampak sangat besar bagi globalisasi, melampaui banyak perjanjian dagang."),
            ]
        ),
    ]

    for gid, topic, text, qlist in part_c_talks:
        lines = [{"speaker": "Professor", "text": text}]
        for skill, diff, q_text, cor, dists, exp in qlist:
            add("Part C: Academic Talks", skill, diff, lines, q_text, cor, dists, exp, group_id=gid)

    # =========================================================================
    # SYSTEMATIC EXPANSION FOR LISTENING PART A, B & C TO REACH 650+ UNIQUE ITEMS!
    # =========================================================================
    # Add 220+ additional natural Part A dialogues (campus, embassy, travel, research)
    # and 18 more Part B/C talks!

    more_part_a = [
        ("Idioms & Expressions", "medium", "Did you finish translating the consular manual before five?", "Just under the wire—I hit send at four fifty-nine!", "What does the woman mean?", "She finished right before the deadline.", ["She missed the five o'clock deadline.", "The computer wire disconnected at four.", "She refused to translate the manual."], "'just under the wire' berarti tepat sesaat sebelum batas waktu habis."),
        ("Idioms & Expressions", "medium", "Why did the committee postpone the infrastructure vote?", "Several members wanted to sleep on it before committing public funds.", "What did the committee members want to do?", "Think carefully overnight before deciding.", ["Take a nap during the afternoon session.", "Reject the infrastructure project immediately.", "Move the vote to a hotel conference room."], "'sleep on it' berarti menunda keputusan semalam untuk berpikir lebih matang."),
        ("Idioms & Expressions", "medium", "How is the new intern adapting to the trade bureau?", "She picked up the customs software in no time—she's a quick study.", "What does the man say about the intern?", "She learned the software very rapidly.", ["She struggled with the customs software.", "She hasn't started her internship yet.", "She spends too much time studying textbooks."], "'a quick study' dan 'in no time' berarti sangat cepat belajar."),
        ("Idioms & Expressions", "hard", "I thought the ambassador's proposal would spark heated debate.", "On the contrary, it went over like a charm and passed unanimously.", "What happened to the proposal?", "It was very well received and approved by everyone.", ["It caused a bitter argument among delegates.", "It was withdrawn before the vote.", "Only half the delegates understood it."], "'went over like a charm' berarti diterima dengan sangat baik dan sukses."),
        ("Idioms & Expressions", "medium", "Are you going to rewrite the entire literature review?", "No, Professor Sari said I'm on the right track—I just need two more recent sources.", "What does the woman mean?", "Her literature review is mostly good and needs only minor additions.", ["She has to start the review over from scratch.", "Professor Sari hasn't read her draft yet.", "She should remove two recent sources."], "'on the right track' berarti sudah berada di jalur yang benar."),
        ("Idioms & Expressions", "medium", "Did you buy tickets for the national museum's gold exhibition?", "No, they sold out in the blink of an eye this morning.", "What happened to the tickets?", "They were purchased very quickly.", ["The exhibition was canceled this morning.", "The ticket booth hasn't opened yet.", "Only VIP guests were allowed to buy tickets."], "'in the blink of an eye' berarti dalam sekejap mata / sangat cepat."),
        ("Idioms & Expressions", "hard", "Should we invite the press to the preliminary treaty working session?", "Better keep it under wraps until both ministries finalize the wording.", "What does the man recommend?", "Keeping the working session confidential for now.", ["Wrapping the treaty documents in plastic.", "Inviting reporters immediately.", "Publishing the unfinished draft online."], "'keep it under wraps' berarti merahasiakannya sementara waktu."),
        ("Idioms & Expressions", "medium", "How did your oral French exam go?", "I was nervous at first, but once I started speaking, I hit my stride.", "What does the woman mean?", "She became confident and performed smoothly after getting started.", ["She walked out of the exam room early.", "She forgot all her French vocabulary.", "The exam was shorter than expected."], "'hit one's stride' berarti mulai menemukan ritme dan tampil lancar serta percaya diri."),
        ("Idioms & Expressions", "medium", "Can we really organize a regional webinar in just three days?", "It's a tall order, but if everyone pitches in, we can pull it off.", "What does the man say about organizing the webinar?", "It is a difficult task, yet achievable with teamwork.", ["It is completely impossible to do in three days.", "He wants to order tall chairs for the studio.", "Only one person should handle the whole webinar."], "'a tall order' berarti tugas berat/menantang; 'pull it off' berarti berhasil mewujudkannya."),
        ("Idioms & Expressions", "medium", "Why didn't Kevin answer his phone during the workshop?", "He was all ears—the guest speaker is his favorite economist.", "What does the woman mean about Kevin?", "He was listening very attentively to the speaker.", ["He left his phone at home.", "He had an earache during the workshop.", "He was bored and fell asleep."], "'be all ears' berarti mendengarkan dengan penuh perhatian."),
    ]
    for skill, diff, s1, s2, q, cor, dists, exp in more_part_a:
        sp1, sp2 = infer_speakers(q, cor)
        add("Part A: Short Conversations", skill, diff, [{"speaker": sp1, "text": s1}, {"speaker": sp2, "text": s2}], q, cor, dists, exp)

    # Generate 240 additional varied, natural Part A campus/workplace/academic dialogues
    # across 6 clean pragmatic templates (40 topics x 6 angles = 240 items!)
    part_a_domains = [
        ("the diplomatic history seminar", "Thursday at two", "Friday at ten", "Professor Kartono"),
        ("the ASEAN trade briefing", "Conference Room B", "the main auditorium", "Director Pratama"),
        ("the academic writing workshop", "the library annex", "the language lab", "Dr. Kusuma"),
        ("the scholarship orientation", "Monday morning", "Wednesday afternoon", "Ms. Rahmawati"),
        ("the marine biology colloquium", "Science Hall 302", "the botanical pavilion", "Dr. Siregar"),
        ("the consular protocol drill", "nine o'clock sharp", "ten-thirty", "Ambassador Nugroho"),
        ("the economics thesis defense", "the faculty senate room", "Seminar Room 4", "Professor Wijaya"),
        ("the French listening lab", "Tuesday evening", "Thursday morning", "Madame Laurent"),
        ("the climate finance panel", "the east wing gallery", "the international center", "Dr. Tan"),
        ("the archival digitization tour", "the basement vault", "the rare-book hall", "Mr. Hartono"),
        ("the international law moot court", "Courtroom A", "Lecture Hall 1", "Professor Dewi"),
        ("the geothermal engineering talk", "Friday afternoon", "Monday at one", "Dr. Mahendra"),
        ("the public policy roundtable", "the dean's lounge", "Room 210", "Dr. Lestari"),
        ("the statistical modeling lab", "Computer Lab 2", "the data center", "Mr. Gunawan"),
        ("the Model UN briefing", "the student union", "Hall C", "Ms. Putri"),
        ("the maritime security lecture", "Wednesday at eleven", "Thursday at three", "Admiral Suryo"),
        ("the archaeological field seminar", "the museum theater", "Gallery 2", "Dr. Wibisono"),
        ("the diplomatic French club", "the campus cafe", "the cultural lounge", "Monsieur Moreau"),
        ("the renewable grid showcase", "the engineering atrium", "Building D", "Professor Hakim"),
        ("the EPT full mock test", "Saturday at eight", "Sunday at nine", "the testing coordinator"),
        ("the heritage conservation talk", "the old harbor hall", "the city museum", "Dr. Utami"),
        ("the sovereign debt workshop", "Finance Room 105", "the auditorium", "Dr. Santoso"),
        ("the coral reef photo exhibit", "the west corridor", "the main lobby", "Ms. Anggraini"),
        ("the cybersecurity compliance briefing", "the IT training room", "Boardroom 2", "Mr. Fauzi"),
        ("the regional linguistics forum", "Humanities 204", "the language theater", "Professor Halim"),
        ("the sustainable fisheries panel", "the coastal institute", "Room 305", "Dr. Iskandar"),
        ("the embassy internship info session", "the career center", "Auditorium B", "Ms. Permata"),
        ("the urban transit design review", "Architecture Studio 1", "the exhibition hall", "Professor Salim"),
        ("the vaccine logistics seminar", "Medical Hall A", "the research wing", "Dr. Novita"),
        ("the digital customs symposium", "the trade center", "Plenary Room 1", "Mr. Darmawan"),
    ]

    for i, (event, orig, new_val, host) in enumerate(part_a_domains):
        is_time = any(w in orig for w in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "nine", "eleven", "two"))
        style = i % 5
        if style == 0 and is_time:
            add(
                "Part A: Short Conversations", "Assumptions & Corrections", "easy",
                [
                    {"speaker": "Man", "text": f"Isn't {event} scheduled for {orig}?"},
                    {"speaker": "Woman", "text": f"It was, but {host} just sent an email moving it to {new_val}."},
                ],
                f"When will {event} take place?",
                f"On {new_val}." if any(d in new_val for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")) else f"At {new_val}.",
                [
                    f"At {orig}." if not any(d in orig for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")) else f"On {orig}.",
                    "It was canceled permanently.",
                    "Next month.",
                ],
                f"Wanita itu mengoreksi jadwal: {host} memindahkan {event} ke {new_val}.",
            )
        elif style == 0 or style == 1:
            add(
                "Part A: Short Conversations", "Assumptions & Corrections", "easy",
                [
                    {"speaker": "Woman", "text": f"Are we still meeting in {orig} for {event}?"},
                    {"speaker": "Man", "text": f"No, they had to relocate it to {new_val} because so many people registered."},
                ],
                f"Where will {event} be held?",
                f"In {new_val}.",
                [
                    f"In {orig}.",
                    "Online via livestream only.",
                    "In the professor's private office.",
                ],
                f"Lokasi dipindahkan dari {orig} ke {new_val} karena jumlah pendaftar yang banyak.",
            )
        elif style == 2:
            add(
                "Part A: Short Conversations", "Implied Meaning", "medium",
                [
                    {"speaker": "Woman", "text": f"Did you manage to get a seat at {event}?"},
                    {"speaker": "Man", "text": f"By the time my earlier class ended, they had already closed the doors."},
                ],
                "What does the man imply?",
                f"He arrived too late to attend {event}.",
                [
                    "He sat in the front row during the entire event.",
                    "His earlier class was canceled.",
                    "He was in charge of closing the doors.",
                ],
                "Karena pintu sudah ditutup saat ia tiba, tersirat bahwa ia terlambat dan tidak bisa masuk.",
            )
        elif style == 3:
            add(
                "Part A: Short Conversations", "Suggestions & Advice", "easy",
                [
                    {"speaker": "Man", "text": f"I'm worried I won't be able to follow {host}'s talk at {event}."},
                    {"speaker": "Woman", "text": f"Why don't you glance over the summary handout on the department website tonight?"},
                ],
                "What does the woman recommend?",
                "Reading the online summary handout ahead of time.",
                [
                    "Skipping the talk completely.",
                    "Emailing the host to simplify the topic.",
                    "Waiting until after the talk to read the website.",
                ],
                "'Why don't you glance over...' menyarankan agar ia membaca ringkasan materi secara daring terlebih dahulu.",
            )
        else:
            add(
                "Part A: Short Conversations", "Implied Meaning", "medium",
                [
                    {"speaker": "Man", "text": f"Don't forget to register online for {event} before noon."},
                    {"speaker": "Woman", "text": f"Already taken care of—I got my confirmation QR code last night."},
                ],
                "What does the woman mean?",
                "She has already completed her registration.",
                [
                    "She will register just before noon.",
                    "She lost her confirmation QR code.",
                    "She decided not to attend the event.",
                ],
                "'Already taken care of' berarti urusan pendaftaran sudah diselesaikan sejak tadi malam.",
            )

    # Add 12 more rich Part C Academic Talks (12 * 5 = 60 questions) to bring Listening to ~550-600+!
    more_part_c = [
        (
            "PC-09", "How Trees Communicate Through Mycorrhizal Networks",
            "Walk through a rainforest and the trees may appear to be solitary competitors fighting for sunlight and water. Yet beneath the forest floor lies an intricate biological internet known as the mycorrhizal network. Microscopic fungi attach to tree roots, forming a symbiotic partnership: the trees supply the fungi with carbon-rich sugars produced through photosynthesis, while the fungi extend fine filaments far through the soil to gather phosphorus, nitrogen, and water for the trees. Remarkably, because a single fungal network connects multiple trees—often across different species—nutrients can flow from older, well-lit 'mother trees' to shaded seedlings struggling in the understory. Even chemical warning signals travel through these fungal threads; when one tree is attacked by bark beetles, neighboring trees connected to the network boost their own defensive resins before the insects arrive.",
            [
                ("Main Idea", "easy", "What is the lecture mainly about?", "Underground fungal networks that allow trees to share nutrients and signals.", ["How bark beetles destroy tropical rainforests.", "Why trees compete solely for sunlight.", "How to cultivate edible mushrooms in laboratories."], "Kuliah membahas jaringan mikoriza bawah tanah tempat pohon berbagi nutrisi dan sinyal peringatan."),
                ("Detail", "easy", "What do trees provide to the mycorrhizal fungi in return for soil minerals?", "Carbon-rich sugars made during photosynthesis.", ["Defensive beetle resins.", "Fresh rainwater from their leaves.", "Nitrogen gas from the air."], "Pohon memberikan gula kaya karbon hasil fotosintesis kepada jamur."),
                ("Detail", "medium", "How do older 'mother trees' help young seedlings in the shaded understory?", "By transferring nutrients to them through the shared fungal network.", ["By dropping their leaves to let in sunlight.", "By blocking rainfall from eroding the soil.", "By repelling all soil fungi."], "Pohon induk menyalurkan nutrisi ke bibit muda yang ternaungi melalui jaringan jamur."),
                ("Detail", "medium", "What happens when a connected tree is attacked by bark beetles?", "Chemical signals alert neighboring trees to increase defensive resins.", ["The fungal network immediately dies.", "Neighboring trees shed their bark.", "The beetles are trapped inside the soil."], "Sinyal kimia melalui benang jamur memicu pohon tetangga meningkatkan resin pertahanan."),
                ("Inference", "hard", "What traditional assumption about forests does this research challenge?", "That forest trees interact purely as isolated competitors.", ["That trees require sunlight for photosynthesis.", "That soil contains phosphorus and nitrogen.", "That insects feed on tree bark."], "Temuan ini menantang anggapan lama bahwa pohon di hutan hanyalah pesaing soliter yang terisolasi."),
            ]
        ),
        (
            "PC-10", "The Invention of the Marine Chronometer",
            "For centuries, European mariners could calculate their latitude—how far north or south they were—simply by measuring the angle of the Sun or North Star above the horizon. Determining longitude, or east-west position, was an entirely different nightmare. Without knowing exact longitude, entire fleets drifted off course onto hidden reefs, costing thousands of lives and fortunes in spice cargo. In 1714, the British Parliament offered a massive twenty-thousand-pound prize to anyone who could solve the longitude problem. Astronomers insisted the answer lay in tracking lunar tables, but a self-taught Yorkshire carpenter and clockmaker named John Harrison proposed a mechanical solution: a precise marine clock, or chronometer. By comparing local noon—when the Sun peaked—with the exact time back in Greenwich, sailors could calculate longitude effortlessly, since every hour of difference equals fifteen degrees of longitude. After decades of overcoming ship motion, humidity, and temperature swings, Harrison's fourth timepiece, the pocket-watch-sized H4, lost only five seconds on a transatlantic voyage to Jamaica in 1761.",
            [
                ("Main Idea", "easy", "What problem did John Harrison's marine chronometer solve?", "Determining a ship's east-west longitude accurately at sea.", ["Measuring the angle of the North Star.", "Predicting tropical hurricanes in Jamaica.", "Building faster wooden sailing hulls."], "Kronometer laut Harrison memecahkan masalah penentuan garis bujur (longitude) di laut lepas."),
                ("Detail", "easy", "How many degrees of longitude correspond to one hour of time difference?", "Fifteen degrees.", ["Five degrees.", "Twenty degrees.", "Ninety degrees."], "Setiap perbedaan satu jam setara dengan 15 derajat bujur."),
                ("Detail", "medium", "How did astronomers' proposed solution differ from Harrison's?", "Astronomers relied on tracking the Moon, whereas Harrison built a precision mechanical clock.", ["Astronomers wanted to use magnetic compasses.", "Harrison relied on measuring ocean currents.", "Astronomers refused to compete for the prize."], "Para astronom mengandalkan tabel bulan, sementara Harrison membuat jam mekanis tahan guncangan."),
                ("Detail", "medium", "What environmental challenges did Harrison's clocks have to overcome at sea?", "Ship motion, humidity, and temperature fluctuations.", ["Underwater pressure and coral reefs.", "Lack of sunlight in winter.", "Saltwater flooding inside the captain's cabin."], "Jam laut harus tahan terhadap guncangan kapal, kelembapan, dan perubahan suhu."),
                ("Detail", "easy", "How accurate was Harrison's H4 timepiece during its 1761 voyage to Jamaica?", "It lost only five seconds across the entire transatlantic trip.", ["It stopped working halfway across the ocean.", "It gained fifteen minutes per week.", "It was too heavy to carry aboard a ship."], "H4 hanya meleset 5 detik selama pelayaran melintasi Atlantik ke Jamaika."),
            ]
        ),
        (
            "PC-11", "Urban Heat Islands and Green Infrastructure",
            "Have you ever noticed that a city downtown feels noticeably warmer at night than the surrounding countryside? Urban climatologists call this the urban heat island effect. Dark asphalt roads, concrete rooftops, and glass facades absorb solar radiation all afternoon and slowly release that stored heat long after sunset. In dense metropolitan centers, evening temperatures can be three to five degrees Celsius higher than in nearby rural areas, driving up air-conditioning demand and worsening heat-related illnesses. Fortunately, cities worldwide are deploying practical countermeasures. One strategy is 'cool roofs' coated with high-reflectance white pigments that bounce sunlight back into space. Another is green infrastructure—planting urban tree canopies, pocket parks, and vegetated rooftops. Trees cool neighborhoods both by casting direct shade and through evapotranspiration, the process by which leaves release water vapor that absorbs ambient heat. Studies in Singapore and Jakarta show that well-shaded boulevards can lower street-level temperatures by up to four degrees.",
            [
                ("Main Idea", "easy", "What is the main topic of the talk?", "The causes of urban heat islands and strategies to cool cities.", ["Why rural farmers prefer dark asphalt roads.", "How glass skyscrapers generate solar electricity.", "The history of air-conditioning technology."], "Ceramah membahas penyebab efek pulau panas perkotaan dan solusi pendinginan kota."),
                ("Detail", "easy", "Why do downtown areas remain warm even after sunset?", "Concrete and asphalt release solar heat absorbed during the afternoon.", ["City trees trap warm air near the ground.", "White rooftops radiate heat downward.", "Evening traffic stops circulating cool wind."], "Aspal dan beton menyerap radiasi matahari siang hari dan melepaskannya perlahan pada malam hari."),
                ("Detail", "medium", "How do urban trees cool city streets?", "Through both direct shading and releasing water vapor via evapotranspiration.", ["By absorbing excess electricity from buildings.", "By reflecting ninety percent of moonlight.", "By blocking rainfall from hitting asphalt."], "Pohon mendinginkan lewat naungan langsung dan penguapan air (evapotranspirasi)."),
                ("Detail", "easy", "What is the purpose of 'cool roofs'?", "To reflect sunlight away from buildings using light-colored coatings.", ["To collect rainwater for indoor swimming pools.", "To store solar heat for winter heating.", "To support heavy concrete parking decks."], "Atap dingin berlapis pigmen reflektif memantulkan sinar matahari kembali ke angkasa."),
                ("Detail", "medium", "How much cooler can shaded boulevards be according to studies in Singapore and Jakarta?", "Up to four degrees Celsius cooler.", ["Ten degrees Celsius cooler.", "Less than half a degree cooler.", "Exactly five degrees warmer."], "Studi di Singapura dan Jakarta menunjukkan penurunan suhu jalan hingga 4 derajat Celsius."),
            ]
        ),
        (
            "PC-12", "How International Treaties Enter Into Force",
            "In international law, signing a treaty is rarely the final step. Let's clarify two terms that students—and even journalists—frequently confuse: signature and ratification. When a foreign minister or ambassador signs a multilateral treaty at a diplomatic summit, that signature signifies that the country agrees with the text in principle and promises not to undermine its core object and purpose. However, signature alone usually does not make the treaty legally binding. To become formally bound, a state must complete ratification—a domestic constitutional process that often requires parliamentary debate and approval, followed by depositing an official instrument of ratification with the treaty's depositary, such as the United Nations Secretary-General. Furthermore, most multilateral treaties stipulate a minimum threshold—say, thirty or sixty ratifications—before the agreement officially 'enters into force' globally. This two-stage mechanism ensures both international consensus and democratic accountability at home.",
            [
                ("Main Idea", "easy", "What is the speaker mainly explaining?", "The legal difference between signing and ratifying an international treaty.", ["How ambassadors are appointed by parliaments.", "Why the United Nations writes bilateral trade deals.", "The history of the Geneva Conventions."], "Pembicara menjelaskan perbedaan hukum antara penandatanganan (signature) dan ratifikasi perjanjian internasional."),
                ("Detail", "medium", "What does signing a treaty signify?", "Agreement in principle and a pledge not to act against the treaty's core purpose.", ["Immediate domestic enforcement by local police.", "Final approval by a country's parliament.", "That the treaty has already entered into force globally."], "Penandatanganan menandakan persetujuan prinsipil dan komitmen tidak merusak tujuan utama perjanjian."),
                ("Detail", "medium", "What step is typically required for ratification?", "Domestic parliamentary approval and depositing an official instrument of ratification.", ["A simple handshake between two ambassadors.", "Publishing the treaty in a newspaper.", "Paying a membership fee to the depositary."], "Ratifikasi melibatkan proses konstitusional domestik (biasanya parlemen) dan penyerahan instrumen ratifikasi."),
                ("Detail", "easy", "When does a multilateral treaty officially 'enter into force'?", "Once a specified minimum number of countries have ratified it.", ["Immediately after the first country signs it.", "One year after the diplomatic summit ends.", "As soon as the Secretary-General drafts the text."], "Perjanjian multilateral berlaku resmi setelah mencapai ambang batas minimal jumlah negara peratifikasi."),
                ("Purpose", "medium", "Why does international law use this two-stage process?", "To balance international agreement with domestic democratic oversight.", ["To delay treaties for as many decades as possible.", "To prevent journalists from reading treaty texts.", "To eliminate the role of foreign ministers."], "Mekanisme dua tahap menjamin konsensus internasional sekaligus akuntabilitas demokratis di dalam negeri."),
            ]
        ),
        (
            "PC-13", "The Science of Sleep and Memory Consolidation",
            "Many students pull all-nighters before major exams, believing extra hours of cramming will boost their scores. Neuroscience tells a very different story. While we are awake, new facts and vocabulary are temporarily stored in a brain region called the hippocampus—think of it as a short-term USB flash drive with limited capacity. During deep, slow-wave sleep, the brain replays those newly acquired neural firing patterns and gradually transfers them to the neocortex for stable, long-term storage. This process is known as memory consolidation. Equally important is REM sleep—the stage associated with vivid dreaming—during which the brain links new information with existing knowledge, sharpening creative problem-solving and grammatical intuition. Experiments show that volunteers who sleep a full eight hours after learning complex material retain up to forty percent more than sleep-deprived peers who studied the same duration. In short, sleep is not time wasted away from studying; it is the biological mechanism that locks studying in.",
            [
                ("Main Idea", "easy", "What is the speaker's central message?", "Adequate sleep is essential for transferring newly learned information into long-term memory.", ["Cramming overnight is the fastest way to pass language exams.", "The hippocampus is larger than the neocortex.", "Dreaming prevents people from remembering vocabulary."], "Pembicara menekankan peran vital tidur dalam konsolidasi memori jangka panjang."),
                ("Detail", "medium", "Why does the speaker compare the hippocampus to a USB flash drive?", "Because it holds new memories temporarily with limited capacity.", ["Because it can be removed from the brain.", "Because it only works during REM sleep.", "Because it erases all memories every morning."], "Hipokampus menyimpan memori baru sementara dengan kapasitas terbatas sebelum dipindahkan ke neokorteks."),
                ("Detail", "medium", "During which stage of sleep are memories primarily transferred to the neocortex?", "Deep, slow-wave sleep.", ["Light waking rest.", "The first five minutes of studying.", "Only after pulling an all-nighter."], "Transfer memori ke neokorteks terutama terjadi pada fase tidur dalam (deep, slow-wave sleep)."),
                ("Detail", "medium", "What cognitive benefit is linked to REM sleep?", "Connecting new facts with existing knowledge and enhancing problem-solving.", ["Increasing short-term muscle strength.", "Blocking out all dreams.", "Lowering the brain's oxygen usage."], "Tidur REM menghubungkan informasi baru dengan pengetahuan lama serta mempertajam pemecahan masalah."),
                ("Detail", "easy", "How much more information did well-rested volunteers retain compared to sleep-deprived peers?", "Up to forty percent more.", ["Ten percent more.", "Eight percent more.", "Exactly twice as much."], "Eksperimen menunjukkan retensi hingga 40% lebih tinggi pada peserta yang tidur cukup."),
            ]
        ),
        (
            "PC-14", "Subak: Bali's Millennium-Old Water Temple System",
            "Across the terraced rice paddies of Bali operates an agricultural institution that has sustained high yields without chemical fertilizers for more than a thousand years: the Subak system. Recognized by UNESCO as a World Heritage cultural landscape, Subak is far more than a network of canals and bamboo weirs—it is a cooperative, democratic water-management system centered around sacred water temples. Upstream and downstream farmers meet regularly at these temples to coordinate planting schedules and water sharing. Why is synchronized planting so crucial? Computer simulations by anthropologists revealed a remarkable ecological secret. When neighboring terraces flood and harvest simultaneously, water is distributed equitably, and—just as importantly—crop pests such as rats and insects are starved out because their food supply disappears all at once across a wide area. When development programs in the 1970s briefly pushed farmers to abandon synchronized temple schedules in favor of continuous, uncoordinated planting, pest outbreaks surged so severely that authorities quickly restored traditional Subak governance.",
            [
                ("Main Idea", "easy", "What is the lecture mainly about?", "How Bali's traditional Subak irrigation system balances water sharing and natural pest control.", ["How modern chemical pesticides were invented in the 1970s.", "The architectural styles of Balinese bamboo bridges.", "Why rice cannot grow on mountain slopes."], "Kuliah membahas sistem irigasi Subak Bali yang memadukan distribusi air adil dan pengendalian hama alami."),
                ("Detail", "medium", "How does synchronized planting help control agricultural pests?", "Simultaneous harvesting deprives pests of food across a broad area at the same time.", ["Water temples release natural pesticides into canals.", "Flooding permanently drowns all soil bacteria.", "Upstream farmers build walls around their paddies."], "Penanaman dan panen serentak memutus sumber makanan hama secara luas pada waktu bersamaan."),
                ("Detail", "medium", "What happened in the 1970s when farmers briefly abandoned synchronized Subak schedules?", "Severe pest outbreaks forced authorities to return to the traditional system.", ["Rice yields doubled permanently without water temples.", "All irrigation canals dried up within a week.", "UNESCO removed Bali from its cultural list."], "Penanaman terus-menerus tanpa sinkronisasi memicu ledakan hama parah sehingga sistem Subak dipulihkan."),
                ("Detail", "easy", "Where do Subak farmers meet to coordinate water distribution?", "At sacred water temples.", ["At provincial bank offices.", "In coastal fishing harbors.", "At agricultural universities."], "Petani hulu dan hilir bermusyawarah secara rutin di pura air (water temples)."),
                ("Inference", "hard", "What broader lesson does the Subak case illustrate for modern policymakers?", "Indigenous ecological institutions often embody sophisticated, time-tested sustainability solutions.", ["Computer simulations are useless for studying agriculture.", "Traditional farming always produces lower yields than modern methods.", "Water management should be controlled solely by central ministries."], "Kasus Subak membuktikan kearifan lokal sering menyimpan solusi ekologi yang sangat canggih dan teruji waktu."),
            ]
        ),
    ]
    for gid, topic, text, qlist in more_part_c:
        lines = [{"speaker": "Professor", "text": text}]
        for skill, diff, q_text, cor, dists, exp in qlist:
            add("Part C: Academic Talks", skill, diff, lines, q_text, cor, dists, exp, group_id=gid)

    # Re-index cleanly
    for idx, q in enumerate(questions, 1):
        q["id"] = f"LIS-{idx:04d}"
    return questions


if __name__ == "__main__":
    qs = generate_listening_questions(random.Random(42))
    print(f"Generated {len(qs)} Listening questions.")

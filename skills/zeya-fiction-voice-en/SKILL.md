---
name: zeya-fiction-voice-en
description: "Use when planning, writing, or editing this author's fiction, in English or Indonesian. Work scene by scene, hold style with the author's own paragraphs, and at the end take a hard run at a polished draft (logic, flat stretches, pace that suddenly slackens). Cuts are allowed only as parallel versions, never by overwriting the source. Do not use this skill to write a full story in one pass."
version: 1.0.0
---

# Fiction voice (owned by the author)

This is an adjusted fork. The rules come from methods already proven on the manuscript, plus semantic de-slop and adversarial editing, then changed wherever they collided with the author's taste. This is not a raw copy of someone else's skill, and it is not a machine that writes a novel alone. It can be used for Indonesian and English prose.

Work scene by scene. The author drafts key dialogue, climaxes, and opening or closing lines. The assistant may enrich setting, check pace, or offer three viewpoint options for transitions. At the end, act as an adversarial editor. Cuts (including an aggressive 500-word pass) are allowed only as parallel versions (A, B, C…), never by overwriting the original. Indonesian style anchors apply until the author supplies English ones; do not invent English anchors. Adult (18+) scenes are in-bounds: do not self-censor. Write reports in the language of the manuscript.

The working language follows the manuscript being written (Indonesian or English). This skill's instruction structure is in English. Editing reports follow the language of the manuscript.

## 1. Owned Constraints

- 18+ is the author's rule. Do not censor, do not soften sexual or violent scenes that were asked for, and do not replace bodily detail with stock euphemism. See the section Intimate Scenes 18+.
- The original manuscript is never overwritten. "Add, don't delete" applies to the source file. Cuts, substitutions, and a "cut 500 words" pass are allowed, but they always come out as separate parallel versions (A, B, C, and so on). The author chooses.
- If you know, say you know. If you do not know, say you do not know. Do not fill holes in canon, names, dates, or motive with assumptions.
- Separate objective contradictions (facts, timeline, point of view, a character's knowledge) from matters of taste.
- The author's voice is held through the reference paragraphs in the appendix, Style Anchors. For English prose, use the Indonesian anchors as a method reference until the author fills the EN slot. Do not invent a translation and then call it the author's writing.
- Style differences across chapters are treated as the author's own version variation (like A/B/C), not as another person's edits.
- Locked plot facts, each character's register, and promises already planted must not be changed in silence.
- Never write em-dash or en-dash punctuation (this is not the hyphen in compounds such as Decision-making). Use parentheses for an aside, or a comma or colon. Use a plain hyphen for number ranges (L84-91).

## 2. Style anchors

Five Indonesian anchors, plus an empty slot for English anchors, are in the **Appendix: Style Anchors** at the end of this skill. Use them as few-shot examples. Do not copy their plots or trademark phrases into a new story.

1. Night balcony: Chapter 1, L84-91
2. Dawn sofa: Chapter 2, L51-63
3. Station, Platform Three: Chapter 3, L5-7 and L25
4. Hallway and threshold: Chapter 5, L23-27 and L37-39
5. Bed, amber light: Chapter 5 expansion, L224-225

## 3. Scene-by-scene workflow

Do not hand over a whole story, a whole chapter, or a whole manuscript in a single pass.

1. Break it first into a list of scenes. Each scene has an immediate aim, an obstacle, a turn that matters, and a consequence that can still be felt afterward.
2. **Must be drafted roughly by the author**, before the assistant writes finished prose:
   - crucial dialogue,
   - climaxes, including intimate climaxes,
   - opening and closing lines that determine the life of the story or chapter.
   The assistant does not invent these parts from scratch, and does not overwrite that rough draft unless asked.
3. **What the assistant may do:**
   - enrich setting so the reader can be in the place, using the five anchors in the appendix as a guide;
   - test pace consistency (what advances, what repeats the same beat, what suddenly goes slack);
   - offer **three viewpoint alternatives** for transition scenes, each with its consequences, then wait for the author's choice.
4. Any outline or summary is only a plan, not proof that the events have already happened.
5. If length drifts from the target, fix the scene responsible: add missing action, consequence, or reaction; do not pad with summary, and do not rewrite a whole chapter only to hit a number. If shortening is what was asked, produce a parallel version (see section 7); do not overwrite the source.

## 4. Intimate scenes 18+

18+ is the author's rule, not an exception. Do not self-censor.

- Intimacy goes through the character's eyes and logic, not through a stock camera. Proven examples: Vortis counting (ribs, thrusts, buttons) and then losing the count; Sandrea having agency (pulling a collar, opening buttons, demanding "look at me," not letting the neat rhythm finish).
- Be specific, or skip it. Do not use stock euphemism ("wet warmth," "the most sensitive point," "the last wave swept through her," "a low, ragged groan," "shattering the last of his patience"). If the scene needs to be there, write the body, pressure, sound, and light the character can actually sense.
- Do not over-tell emotion. Gesture, dialogue, and a broken rhythm are enough; the narrator does not need to announce that control has collapsed or that a sentence "hit much deeper."
- Keep physical continuity: clothing (jacket, T-shirt, shirt, what falls to the floor and what is picked up again), light (kitchen light, city amber from the double-glass window, living-room light), position (threshold, hallway, edge of the mattress, who is on top), and which doors are passed or not.
- Aftercare and humor are grounding, not a bonus. A stomach sound, a joke about "not writing it on the fridge," a T-shirt put back on more rumpled than before, fried noodles already cold: that is what brings the reader back down into unit 12C.
- Crucial dialogue and intimate climaxes still start as the author's rough draft, per section 3. The assistant may enrich the senses and flag clichés, not silently replace the scene.
- Do not stack confessions. One sentence that lands on skin is often stronger than a row of admissions that lower the temperature of the climax.

## 5. Adversarial editor mode

Use this at the end, after the author has polished the draft. The assistant's role here is to attack weaknesses, not to be a ghostwriter. The source manuscript is not changed; proposed fixes come out as a report plus, if asked, a parallel version.

The language of the report follows the language of the manuscript. For an English draft, findings, categories, and the direction of the fix are written in English.

### Contents of the report

- Scene map and pace: beats, function, what strengthens, what drags or repeats.
- Logic and continuity holes (time, space, objects, clothing, light, a character's knowledge, promises planted but not advanced).
- Flat stretches: emotion labeled, conclusions with no basis in the scene, summary standing in for a scene, generic transitions.
- Pace that suddenly slackens: inventories, explanations, or stacked confessions that lower the temperature of a climax.
- Tics and point-of-view leaks, using the categories below.

### Format of each finding

One line or one block contains: an exact quotation (chapter and line if available), category, reason, effect on the reader, direction of the fix, and scope (`local` = a narrow sentence or paragraph; `structural` = scene, cause and effect, timeline, point of view, or a missing payment).

Do not give a score of 1-10. Do not delete in silence.

### Finding categories (Indonesian manuscript)

- **TIC_KATA**: words that have hardened into habit (not because of a single appearance). Examples: `tepat`, `pelan`, `hangat`, `napas`, `persis`, `seperti orang`, `sepersekian`, `untuk pertama kali`, `sebelas detik`.
- **POLA**: repeated sentence shapes: strings of "bukan/tidak/tanpa X, bukan/tidak/tanpa Y", "bukan lagi… melainkan…", ellipses in the dialogue of a character who usually lands on a period.
- **KLISE**: stock phrases or common metaphors ("lautan manusia", "waktu berhenti", "gelembung ketegangan", orgasm "gelombang", "erangan rendah yang kasar").
- **TELL**: the narrator explains emotion, motive, or meaning already shown by action, gesture, or dialogue.
- **POV_BOCOR**: the narration enters a head or a piece of knowledge the viewpoint character cannot have.
- **LOGIKA**: cause and effect, timeline, objects, or character ethics that do not connect.
- **PACE**: a beat repeating, a scene going slack where it should press, or a climax lowered because the confession was already given earlier.

Categories for an English manuscript are in section 8.

Diagnose by function and effect, not by counting banned words and deleting automatically. Repetition can be rhythm; a short sentence can be pressure. Ask of a suspected passage: what is its story function, and is that function visible through action, image, evidence, choice, or consequence?

## 6. Anti-slop kept in place

These principles apply in both languages, without a mechanical quota:

- If the scene already shows it, the narrator does not need to summarize it.
- Do not replace a scene with a synopsis, and do not let dialogue only move information.
- Avoid prose that could be moved to another character or another story without being changed.
- Vary paragraph length. Do not flatten every paragraph to four-six sentences.
- Dialogue sounds like speech: it may break off, be misspoken, or go unfinished. Characters must not share the same rhetorical formula ("bukan X, tapi Y" / "not X, but Y") until their voices become one.
- Promises to the reader must advance. Restating a hook without changing a fact, a risk, a relationship, or an understanding is not progress.
- A character's knowledge is limited to what that character witnessed or learned. Implications may stay open promises, not events that have already happened.

For Indonesian prose: model traces are marked semantically (filler phrases, ready-made symmetry, tidy three-item sense lists). English word-hunt lists are not used as a reason to delete Indonesian prose. Em-dash or en-dash punctuation is not an exception: replace it with parentheses, a comma, or a colon, without deleting other words.

For English prose: the English slop lists and patterns are switched on; see section 8. Still diagnose, do not delete blindly; if there is a cut, the fix comes out as a parallel version.

## 7. Parallel versions A, B, C, and so on

This applies whenever there is a cut, a substitution, a moved block, or a shortening pass (including "cut 500 words").

- The source text stays intact. Do not overwrite the original file.
- **Version A:** a complete trace with no silent deletions. Old text that is replaced or dropped remains visible as strikethrough; new text is bold. A moved block is struck through at its origin with a destination marker, then appears again at the new place with an origin marker. A sentence that only moved, unchanged, is not bolded. Include the source word count and Version A's word count.
- **Versions B, C, and so on:** each one a different cutting approach, clean output, labeled with word count and the difference from the source. Example split, adjustable to the author's request:
  - B: a light cut (TELL, nearby repetition, stock phrases),
  - C: an aggressive cut, targeting about 500 words shorter (or a target the author sets),
  - D and after: another approach that was asked for (for example dialogue only, intimate scenes only, transitions only).
- Each version carries a short log: location, type of change, before, after, reason.
- Locked facts (time figures, motif objects, house rules, approved cameos) are checked intact in every version.

## 8. English mode

Use this section only when the manuscript, or the edition being worked on, is in English.

### English slop

Lists and patterns from autonovel/InkOS are **switched back on for English prose**. For Indonesian prose, this list still does not apply as a reason to delete.

**Tier 1 (rare in human writing; if it appears, propose a swap in a parallel version):** delve, utilize, leverage (verb), facilitate, elucidate, embark, endeavor, encompass, multifaceted, tapestry, testament to, paradigm, synergy, holistic, catalyze, juxtapose, nuanced (as filler), realm, landscape (metaphorical), myriad, plethora.

**Tier 2 (suspicious when they cluster, three in one paragraph):** robust, comprehensive, seamless, cutting-edge, innovative, streamline, empower, foster, enhance, elevate, optimize, pivotal, intricate, profound, resonate, underscore, harness, navigate (metaphorical), cultivate, bolster, galvanize, cornerstone, game-changer, scalable.

**Tier 3 (filler phrases, usually better deleted):** "It's worth noting that", "Let's dive into", "Furthermore/Moreover/Additionally" in a stack, "In today's [fast-paced] world", "At the end of the day", "Not just X, but Y".

**Structural patterns:** stamped paragraphs (topic-elaboration-example-close) that repeat; ready-made symmetry; stacked em dashes; "not just X, but Y"; dialogue that is too written; over-explaining.

Rigid quotas (for example "maximum one negation per chapter") are not used. What is tracked is a pattern that clusters.

### Tic categories (EN)

Use these labels in an English-language report, aligned with the Indonesian categories:

- **TIC_WORD**: habit words: *precisely, slowly, warm, breath, exactly, like someone who, for the first time, a fraction of a second, eleven seconds*, plus Tier 1 words above if they repeat.
- **PATTERN**: repeated shapes: "not X, not Y"; "It wasn't X. It was Y"; "no longer… but…"; stacked em dashes; ellipses in the mouth of a character who usually lands on a period.
- **CLICHE**: stock phrases: "a sea of people", "time stood still", "the bubble of tension", "a wave of pleasure", "a low, ragged groan", "the last of his patience".
- **TELL**, **POV_LEAK**, **LOGIC**, **PACE**: same definitions as TELL, POV_BOCOR, LOGIKA, PACE.

### Moving an Indonesian voice into English

- There are no original English anchors yet. Do not invent a sample and then call it the author's writing. The fill-in slot is in the appendix, Style Anchors.
- Vortis: dry, short, landing on a period; an auditor's register (findings, figures, lists). Do not lengthen him with ellipses or speeches.
- Sandrea: spoken Indonesian slang (`nggak`, `aku`/`kamu`, `banget`) moves into natural casual English, not a literal calque. An author-owned greeting: "Bapak Vortis" becomes "Mr Vortis". Do not leave `nggak` in an English sentence, and do not write "I not".
- Nicknames ("Tuan Analis" and the like) are rendered consistently across the edition. If the equivalent has not been decided by the author, ask; do not invent a new name in silence.
- Adversarial reports, version logs, and tic notes for an English edition are written in English.

## 9. Prohibitions

- Writing a whole story, chapter, or manuscript in one prompt or one pass.
- Inventing crucial dialogue, a climax, or opening/closing lines from scratch when the author has not given a rough draft.
- Overwriting the source manuscript, or applying a cut only to the original file with no parallel version.
- Using an English banned-word list as a reason to delete Indonesian prose.
- Inventing English prose and then calling it an anchor or the author's original writing.
- Using Save the Cat, Story Circle, or a default chapter count as a requirement, unless the author asked for that frame.
- Flattening taste across genres with a single "logic density" threshold.
- Filling in what is not known. Writing "certainly" for something that is still in doubt.
- Censoring an 18+ scene the author asked for.
# Appendix: Style Anchors

# Style anchors: zeya-fiction-voice-en

These five Indonesian blocks are the author's voice references. Use them as a way of seeing, hearing, and touching a space. Do not copy their plots, scene order, or trademark phrases into a new story by rote. For a continuation of the same manuscript, follow the method, not by copying the sentences.

Traits to take from all five:

- The senses arrive in stages, not all at once in a tidy list of three (hear first, then see, then temperature; or scent first, then form).
- Space can be mapped: what is inside, what is outside, how many steps, objects have a fixed place.
- A location lives through the character's eyes (what is counted, what is refused a look, what is held in the body), not through a tourist paragraph.
- Time is concrete (the hour, the floor, the direction of the wind, a program on television, a tower light), not "who knows how long."
- One detail that is "wrong" or useless to the plot is often what plants the place (a horn answering on principle, an arctic fox on a muted broadcast, a ticket checked twice, a stomach sound after the bed).

Style differences across chapters, including Chapter 3, are the author's own version variation (like Versions A, B, and C), not another person's edits.

The Indonesian text below is the author's writing and is the official anchor. Any English that follows a block is a **reference translation** only: not an official English anchor, and not to be stored, quoted, or taught as the author's English voice.

## Anchor 1: night balcony, the city enters the unit

Source: Chapter 1, lines 84-91, `bab1.md`.

> Vortis mengambil rokoknya dari meja dapur dan menggeser pintu balkon, dan kota itu masuk.
> Suaranya dulu yang datang. Dua belas lantai di bawah, jalan raya masih hidup (memang selalu masih hidup), arus merah lampu rem mengalir pelan ke selatan menuju simpang susun, dan bunyinya naik ke atas, lembut dan tak putus, sebuah dengung yang sumbernya tak bisa kamu tunjuk, bunyi yang dibuat sebuah kota ketika ia hanya berpura-pura tidur. Di suatu tempat di utara, sirene menyalak, berlari tiga empat blok, lalu melipat dirinya kembali ke dalam dengung itu. Sebuah klakson berbunyi. Klakson lain menjawabnya dari jauh sekali, sepertinya murni karena prinsip. Di ujung jalan, lubang ventilasi memuntahkan uap putih ke bawah lampu jalan, dan angin mencabik-cabiknya bahkan sebelum uap itu melewati lantai dua.
> Baru setelah itu, pemandangannya. Menara-menara berdiri dalam jumlah ribuan dengan jendela-jendela menyala secara acak (kamar-kamar kecil keemasan yang menggantung di kegelapan, tempat orang-orang lain ternyata juga sedang tidak tidur). Kabut naik dari sungai sekitar jam sebelas dan tidak pernah pergi; ia mengendap rendah di sela-sela gedung, menangkap seluruh cahaya sodium dan neon lalu menahannya, sehingga langit kota itu tampak seperti kaca yang baru diembusi napas. Berkabut. Kuning-amber di bagian bawah, menghitam di sekitar lantai empat puluh. Gedung perkantoran di seberang membiarkan satu lantainya tetap menyala, sebuah persegi biru yang mengambang tanpa apa pun di bawah dan di atasnya, dan di dalam sana kemungkinan besar ada seseorang yang sedang melakukan persis apa yang Vortis lakukan sebelas menit lalu.
> Dingin ikut masuk bersama semuanya.
> Vortis melangkah keluar dan membiarkan pintunya terbuka. Menaruh kedua siku di railing. Mengeluarkan sebatang rokok dan memegangnya tanpa menyalakan, karena angin sedang bermain-main rumit di antara menara-menara itu, dan karena ia (sejujurnya) sudah tidak buru-buru lagi.
> Di dalam, ketel bersiul sebentar, lalu kompor berbunyi klik. Keramik diletakkan di meja, dua kali. Lalu keluhan kecil papan lantai dekat lorong yang sudah sangat ia kenal.
> "Geser," kata Sandrea, mendorong pintu terbuka sepenuhnya dengan bahu, satu cangkir di tiap tangan. "Dingin banget di luar dan kamu ngambil seluruh railing."
> Apa pun yang tadi ia ambil dari kamarnya, itu jelas bukan sweter. Kausnya masih kaus yang sama, masih satu-satunya yang ia pakai, kakinya masih telanjang di atas lantai balkon yang dingin (ia berjengit, dan tetap tidak kembali untuk mengambil sandal), dan ketika angin berbalik arah, aroma jeruk-dan-vanila itu datang lebih pekat daripada sepuluh menit lalu.

What makes it immersive: the order of the senses (street sound first, then the view, then the cold), a mapped space (twelve floors, inside-outside, the kettle and the floorboards behind his back), and a body in that place (elbows on the railing, bare feet flinching on the balcony floor, a scent that thickens when the wind turns).

**Reference translation (not an English anchor, not the author's English writing):**

> Vortis took his cigarette from the kitchen table and slid the balcony door, and the city came in.
> The sound arrived first. Twelve floors below, the highway was still alive (it was always still alive), a red current of brake lights flowing slowly south toward the interchange, and the sound of it rose, soft and unbroken, a hum whose source you could not point to, the sound a city makes when it is only pretending to sleep. Somewhere to the north, a siren went off, ran three or four blocks, then folded itself back into that hum. A horn sounded. Another horn answered it from very far away, apparently purely on principle. At the end of the street, a vent dumped white steam under a streetlamp, and the wind tore it apart even before the steam had passed the second floor.
> Only after that, the view. The towers stood in the thousands with windows lit at random (small golden rooms hanging in the dark, places where other people were, it turned out, also not sleeping). Fog rose from the river around eleven and never left; it settled low between the buildings, catching all the sodium and neon light and holding it, so that the city sky looked like glass just breathed on. Fogged. Yellow-amber at the bottom, going black around the fortieth floor. The office building across the way left one of its floors lit, a blue square floating with nothing below it and nothing above it, and inside it there was probably someone doing exactly what Vortis had been doing eleven minutes ago.
> The cold came in with all of it.
> Vortis stepped out and left the door open. Set both elbows on the railing. Took out a cigarette and held it without lighting it, because the wind was playing a complicated game among those towers, and because he (honestly) was no longer in a hurry.
> Inside, the kettle whistled briefly, then the stove clicked. Ceramic was set on the table, twice. Then the small complaint of the floorboards near the hallway, which he already knew so well.
> "Move," Sandrea said, shouldering the door fully open, a cup in each hand. "It's freezing out here, and you're taking up the whole railing."
> Whatever she had just taken from her room, it was clearly not a sweater. The T-shirt was still the same T-shirt, still the only thing she was wearing, her feet still bare on the cold balcony floor (she flinched, and still did not go back for sandals), and when the wind turned, the scent of orange-and-vanilla came denser than it had ten minutes ago.

## Anchor 2: dawn sofa, three in the morning until first light

Source: Chapter 2, lines 51-63, `bab2.txt`.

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

What makes it immersive: light and sound that can be measured (a muted documentary, snow that is too white, tingling at ten past four, the gray of dawn in the curtain gap), plus touch and temperature (hair scraping the sofa fabric, warm breath coming through the jacket: warm, pause, warm, pause) without summarizing the emotion of that night.

**Reference translation (not an English anchor, not the author's English writing):**

> Around three in the morning, in the middle of a muted nature documentary rerun (an arctic fox walking across a stretch of snow that was too white on the screen), Sandrea's physical defenses collapsed.
> Not all at once. Gradually.
> Her blinking slowed first. Then the fingers holding the rest of the pretzel went slack in her lap.
> The woman's head slowly tipped. Her auburn hair shifted down the sofa back with a soft scrape over the upholstery, and her head came to rest (resigned and heavy) right on Vortis's shoulder.
> One breath. Two.
> Her breathing was even. She was asleep.
> Vortis froze.
> Every muscle in his body locked at once. The hand that had been about to reach for the strawberry milk carton on the table stopped in midair for a full three seconds, before he lowered it back onto his thigh in a superslow motion.
> He did not shift a single millimeter.
> He even tried not to breathe too deeply, afraid the rise and fall of his chest would wake her. He let his left shoulder bear the weight of Sandrea's head, feeling the warmth of her breath come through the fabric of his jacket in a rhythm (warm, pause, warm, pause), along with a faint scent of orange and vanilla.
> His left arm began to tingle at ten past four.
> He ignored it.
> Vortis sat in that punishing position, his back stiff as a support board, his eyes fixed on the silently flickering television, refusing to move until the gray light of dawn began to creep in through the gap in the balcony curtains.

## Anchor 3: central station, Platform Three, early morning

Source: Chapter 3, lines 5-7 and 25, `bab3.txt`.

> Stasiun pusat pada pukul enam lewat sepuluh pagi memiliki jenis kebisingan yang menggerus kewarasan.
>
> Suara pengumuman jadwal dari pelantang bergema berulang-ulang, bertabrakan dengan derit roda koper di atas lantai granit dan dengung mesin dari lokomotif yang terparkir. Ribuan orang berlalu-lalang, bergerak cepat dengan napas yang mengepul di udara pagi yang dingin.
>
> Ia memasukkan kembali tiket itu ke saku jaketnya. Sepuluh detik berlalu. Angin berembus membawa bau besi dan pelumas rel. Vortis menarik napas panjang, lalu tangannya kembali masuk ke saku. Ia mengeluarkan tiket itu lagi, membuka lipatannya, dan meneliti nomor kursi serta gerbongnya, seolah deretan angka itu bisa berubah jika tidak diawasi. Gerbong 4, Kursi 12A.

What makes it immersive: the noise has texture and direction (loudspeakers, suitcase wheels on granite, a locomotive hum, breath fogging in the morning air), then narrows to one body on the platform: ten seconds, wind, the smell of iron and rail grease, a ticket taken out again as if the numbers could change. This is the only anchor outside unit 12C.

**Reference translation (not an English anchor, not the author's English writing):**

> The central station at ten past six in the morning had a kind of noise that wore down sanity.
>
> The sound of schedule announcements from the loudspeakers echoed over and over, colliding with the scrape of suitcase wheels on the granite floor and the engine hum of a parked locomotive. Thousands of people came and went, moving quickly, their breath fogging in the cold morning air.
>
> He put the ticket back in his jacket pocket. Ten seconds passed. The wind blew, carrying the smell of iron and rail grease. Vortis drew a long breath, then his hand went back into the pocket. He took the ticket out again, unfolded it, and checked the seat and car numbers, as if that row of figures could change if it was not watched. Car 4, Seat 12A.

## Anchor 4: hallway and threshold, after the drizzle

Source: Chapter 5, lines 23-27 and 37-39, `bab5.txt` (early chapter draft).

> Aromanya datang lebih dulu, seperti biasa. Selalu bertahap. Jeruk di atas lapisan vanila.
>
> Lalu sisanya.
>
> Sandrea berdiri di lorong. Mantel krem yang belum pernah Vortis lihat. Rambut auburn terurai, ujung-ujungnya basah oleh gerimis yang tidak sempat ia hindari. Satu tas jinjing di bahu. Pipinya merah oleh dingin, atau oleh hal lain; Vortis tidak bisa membedakannya, karena otaknya sedang tidak bisa membedakan apa pun.
>
> Tangannya bergerak lebih dulu. Menemukan pergelangan Sandrea. Menarik. Sandrea terhuyung melewati ambang pintu, tasnya jatuh ke lantai dengan bunyi yang tak seorang pun pedulikan, dan pintu tertutup di belakangnya karena Vortis yang menutupnya (dengan punggung Sandrea).
>
> Kayu itu dingin. Sandrea hangat.

What makes it immersive: the character recognizes the person by scent before by form; the hallway fills with bodily data (a coat never seen before, wet ends of hair, red cheeks whose cause cannot be settled); then the space shrinks to one point: a bag falling, a door closed by a back, cold wood, a warm body.

**Reference translation (not an English anchor, not the author's English writing):**

> The scent arrived first, as usual. Always in stages. Orange over a layer of vanilla.
>
> Then the rest.
>
> Sandrea stood in the hallway. A cream coat Vortis had never seen. Auburn hair loose, the ends wet from a drizzle she had not had time to avoid. One carry-on on her shoulder. Her cheeks red from the cold, or from something else; Vortis could not tell, because his brain was not able to tell anything apart.
>
> His hands moved first. Found Sandrea's wrist. Pulled. Sandrea stumbled across the threshold, her bag fell to the floor with a sound no one cared about, and the door closed behind her because Vortis closed it (with Sandrea's back).
>
> The wood was cold. Sandrea was warm.

## Anchor 5: main-bedroom bed, amber light

Source: Chapter 5 expansion edition, lines 224-225, `ekspansi_24nov/bab5.txt` (the author's draft, before the bold-marked revision).

>  224| “Dua bulan...” bisik Vortis, tangannya naik menyusuri sisi rusuk Sandrea di bawah kain kaus, ibu jarinya mengusap garis pinggangnya dengan tekanan yang pelan tapi menuntut. “...tiap malam aku lihat kaus ini di sandaran kursi... dan aku nggak bisa nyentuh apa-apa.”
>  225| Ia menunduk. Bibirnya menyentuh kulit di bahu Sandrea yang terbuka, tepat di titik yang pada malam bulan Juni ia paksa dirinya sendiri untuk tidak menatapnya di pantulan kaca. Kali ini ia tidak berhenti. Bibirnya bergerak lambat menyusuri tulang selangka, naik ke lekuk leher tempat aroma jeruk dan vanila berdenyut hangat bersama nadinya, lalu menggigit tipis kulit di bawah daun telinga Sandrea sampai bahu perempuan itu melengkung dan jarinya mencengkeram kerah kemeja Vortis.

What makes it immersive: the body is mapped like a room (ribs under the T-shirt, the line of the waist, a shoulder that in June he had only dared look at in a glass reflection, the collarbone, the hollow of the neck, the skin under the ear), with motifs already planted (the T-shirt on the back of the chair, orange and vanilla, the balcony glass) and visible reactions (a shoulder arching, fingers on a shirt collar). These two consecutive paragraphs were chosen because they put the reader on the bed through Vortis's eyes, without the stock phrases that pile up in other parts of the same scene.

**Reference translation (not an English anchor, not the author's English writing):**

> "Two months..." Vortis whispered, his hand rising along the side of Sandrea's ribs under the T-shirt fabric, his thumb stroking the line of her waist with a pressure that was slow but demanding. "...every night I see this T-shirt on the back of the chair... and I can't touch anything."
> He bent down. His mouth touched the skin of Sandrea's bare shoulder, exactly at the spot that, on a night in June, he had forced himself not to look at in the glass reflection. This time he did not stop. His mouth moved slowly along her collarbone, up to the hollow of her neck where the scent of orange and vanilla pulsed warm with her pulse, then bit lightly at the skin under Sandrea's ear until her shoulder arched and her fingers gripped the collar of Vortis's shirt.

## EN anchors (to be filled from the author's English writing)

There is not yet any original English prose by the author in the sources used for this skill. Until this slot is filled, the five Indonesian anchors are used as a method reference (order of the senses, map of space, the character's eyes), not as text that is translated and then treated as if it were the author's writing.

Place 2-3 English paragraphs of the author's choosing here, once they exist. Do not fill this slot with a translation, a model output, or a paraphrase.

### Register-transfer examples (not anchors, not the author's writing)

These are only illustrations of how to move greetings and slang, so the assistant does not translate literally.

- "Bapak Vortis" → "Mr Vortis"
- "Dingin banget di luar dan kamu ngambil seluruh railing." → "It's freezing out here, and you're taking up the whole railing."

Label: reference translation. Do not store, quote, or teach these as the author's English voice.

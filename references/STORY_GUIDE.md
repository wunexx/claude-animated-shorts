# STORY_GUIDE: pick the idea, research it, write the script (SKILL.md steps 1-2)

The agent does the WHOLE story itself: no ChatGPT draft, no user-pasted story. Read this file before step 1, work
through it top to bottom, and fill the score sheet at the end into `SCRIPT.md` before any voice is generated.
SKILL.md steps 1-2 still hold (sources, hook checks, ledger); this file says HOW to get there.

**FORMAT RULE (user 2026-11-28): every short is a SMALL DRAMA, never an explainer.** "People want drama." One
person with a goal; a rival, doubters or nosy neighbours; a problem with a deadline; rising stakes; a twist at ~60 %;
the consequence landing on the last line. The real fact, custom or mechanism is the ENGINE of the plot: it decides
who wins or loses, and it is revealed as the punchline in one or two sentences, never taught as a lesson. If the
fact cannot drive a conflict between people, it is not a short: pick another idea.

Built 2026-11-28 from a word-timed + frame study of 5 private style references (`$SHORTS_LIBRARY/StyleReference/`):
two new 3D cartoon shorts the user "froze" on (**R-Grave**: a buried man with a bell on his finger, 59.6 s;
**R-Coaster**: a man who bends a roller-coaster loop, 63.2 s) and three older 2D map/meme explainers (R-Sea, R-Paraguay,
R-Balkans), plus the CurioMotion channel numbers. Study files (transcripts, numbers, contact sheets) are in
`$STUDIO/out/refstory/` (git-ignored; re-run `python scripts/ref_story_study.py "$SHORTS_LIBRARY/StyleReference" out/refstory` from `$STUDIO`
if they are gone).
**Private study material:** never copy their stories, lines, characters, names or shots. Learn the shape, not the content.

---

## 0. What the numbers say (keep in mind while writing)

| | R-Grave | R-Coaster | R-Sea / Paraguay / Balkans (2D) | our 17k + 13k shorts |
|---|---|---|---|---|
| hook | 12 words, 0.0-2.98 s, 4.0 w/s | 8 words, 0.0-2.26 s, 3.5 w/s | 15-25 words, 4.3-5.9 s | 13-14 words, ~3.1 s |
| 2nd sentence opens with | "You see," (the custom) | "You see," (stakes: "cost him everything") | "Nope, wrong" / "No, I'm not talking about" / "Well, because" | "The thing is," |
| overall rate | 3.71 w/s | 3.76 w/s | 2.8-3.1 w/s | ~3.5 w/s |
| sentences / mean words | 17 / 12.9 | 17 / 13.9 | 15-21 / 11-15 | 15-17 / 13-14 |
| hard cuts | 2 (both at the twist, 39-41 s) | 0 (all whip-pans / fly-throughs / dissolves) | 19-27 per min | |
| frames moving | 91 % | 93 % | 73-91 % | |
| biggest picture change | 66 % (twist) | 71 % (the ride) | 23-43 % | |
| tail after last word | 0.32 s | 0.36 s | 0.17-0.31 s | |
| twist / payoff | twist 60 % ("Wait, practiced?"), motive 91 % (last line) | mechanism 65 % (car analogy), consequence = last line | list-reveal at 50-60 % | payoff 70-80 % |

**The two the user froze on are a different genre from the three older ones**: not "topic explained" but **a tiny
drama**: one person, one goal, one rival or crowd, a ticking problem, a twist, and the mechanism or motive arrives as
the punchline. The old 2D explainers (many cuts, maps, meme asides, 2.8-3.1 w/s) are the style to move AWAY from.

**Channel (2026-11-28):** 17k = "He Turned a TWO-TON Lens With ONE Finger" (lighthouse), 13k = "Chicago Lifted an
ENTIRE Hotel With Guests Still Inside" (Chicago). Every other short sits at 0.5-2.6k: Rjukan mirrors 1.3k, Dutch
flood 1.1k, Swiss invasion 2.6k, "This Man ..." record stories 0.5-1.4k, "What if ..." 0.07-1.2k. Title style (caps,
emoji) is the same on hits and flops, so it is not the cause. What the two hits share and the flops lack:
- **One person's body against something enormous** (one finger vs two tons of glass; a guest inside a rising hotel).
  The flops open on a place or a group ("a tiny town", "the Dutch", "castle builders", "170 soldiers").
- **A physical impossibility the viewer can SEE and feel in their own body**, not a record or a statistic
  ("struck by lightning 7 times", "won 14 times" = numbers, 0.5-1.4k).
- **The hook is a moment, not a summary**: the keeper spinning the lens / the steps getting steeper. "But why?" hooks
  about places (Rjukan, Dutch, Garde) did not travel.
Two hits are a small sample: treat this as the best current bet and re-check it as new numbers come in (section 7).

---

## 1. Find and pick the idea (step 1)

### 1a. Where freeze-worthy ideas come from (search these, 15-25 candidates per round)
Search the web (WebSearch, "standard" first) with queries like the ones below; skim, and write each candidate as one
line: *person + strange physical act + the hidden reason in 5 words + one source URL*.
- **Objects with a hidden job**: "why is X shaped like that", "the real reason X has Y" (loop shapes, bells, railings,
  holes, bumps, grooves, stripes, round manholes, angled windows). R-Coaster is this.
- **Odd old customs and safety hacks**: "strange Victorian / medieval safety inventions", "forgotten jobs",
  "historical precautions" (safety coffins, knocker-uppers, ice cutters, lamplighters). R-Grave is this.
- **Engineering stunts with a human scale**: "moved a building with people inside", "lifted / floated / rolled X",
  "one man moved Y" (our two hits).
- **Physics that looks like magic in a body**: tiny force/huge result (levers, floats, resonance, balance, mercury,
  pulleys), cold/heat/pressure tricks people used before electricity.
- **Accidents that became rules**: "the reason why every X now has Y", "law written after".
- Libraries that list such facts: Atlas Obscura, Smithsonian Magazine, BBC Future, Wikipedia "List of ..." pages,
  museum and engineering-society pages (ASCE landmarks), Today I Found Out. Always confirm on a second source.
- Never take an idea from the style-reference channel or its topics. Skip stories already in `$SHORTS_LIBRARY`.

### 1b. The drama filter (kill an idea that fails any of these)
1. **One protagonist we root for or laugh at**, named or not, with a concrete WANT (open the ride tomorrow, get
   out of the debt, win the bet, keep the job).
2. **An opponent**: a rival, doubters, a boss, nosy neighbours, a town that laughs. Somebody must say "no" or
   "you're mad" out loud.
3. **A deadline or a ticking problem** (opening day, the bell ringing, the tide coming in, the inspection at dawn).
4. **The real fact decides the ending**: the custom/mechanism is what makes one side win and the other lose
   (the hammered curve saves him and dooms the rival). If the fact only explains something, the idea fails.
5. **A twist** the viewer does not see coming but can check afterwards (a planted detail flips meaning).
6. **A body in danger or doing the impossible** in the first picture: buried, hanging, upside down, lifting, standing
   inside something that moves. Not a map, a building alone, a crowd or a statistic.
7. **Sources exist**: at least two independent sources for the core fact/custom/mechanism (SKILL.md step 1 rule).
Pure "here is how it works" stories (Taipei, Rjukan) fail rule 4: rebuild them as a conflict or drop them.

### 1c. True story or illustrated tale?
The two references dramatise: their characters, rival and debts are invented around a real custom or real physics.
We keep the user's rule: **every fact gets a searched source.** So:
- **A true drama** when real history already has the conflict (a real rival, a real bet, a real feud): every name,
  number, date and event sourced; dramatised dialogue stays in character and is never presented as a real quote.
- **An illustrated tale** (expected to be the common case) when the real history has no single good conflict: a NAMELESS invented
  character ("a keeper", "a coaster builder") acts out a REAL, sourced custom or mechanism. Then: no real names,
  dates or places on invented events; every claim about the custom/mechanism is sourced; the invented plot never
  claims to be history ("legend", "imagine", or plain story voice, never "In 1903 a man ..."); and SCRIPT.md marks it
  `Format: illustrated tale` so POST.txt / POST.md do not call it a true story.
- Never present an invented event as fact. Never invent statistics or quotes from real people.

### 1d. Pick
Score the top 3-5 candidates with section 6A, keep the highest, note the runners-up in SCRIPT.md for later shorts.
Then research the winner: 6-12 searches, every fact with its source next to it in SCRIPT.md, plus the details a
picture needs (what it looked like, materials, era clothing, the numbers on the sign).

---

## 2. Hook formulas (from the references; use with SKILL.md's 4 hook patterns)

What both freeze-references do in the first 3 seconds:
- **The first frame is the protagonist WITH the strange object, already acting** (R-Coaster: the man mid-hammer-swing
  on the track; R-Grave: the man standing at his own open grave, then the camera drops into the coffin by "alive").
  Brightness ~110-120/255, warm and saturated, the face big enough to read.
- **The hook is 8-14 words, 2.3-3.0 s, past tense, one clause, no comma**, subject + strange verb + concrete object:
  "He bent the ... out of shape." / "They buried a man alive with a bell tied to his finger."
- **The picture follows the words in one continuous move**: each noun is on screen as it is said (man -> coffin ->
  string -> bell rises up the string to the surface on "finger"). Not a cut sequence: one camera path.
- **Sentence 2 starts "You see," at ~2.5-3.2 s and explains the WORLD, not the mystery**: what the custom/the object
  is, plus the stakes ("...and it cost him everything"). The viewer's first "what?" is answered at once; the real
  question (what will happen to HIM) opens in the same breath.

Formulas (fill with OUR sourced facts; examples are shapes, not ready facts):
1. **Strange act on a thing** - *He/She/They + did [physical act] + to [the important object].*
   "He sawed gaps into a brand-new railway." -> "You see, ..." (what the object is + why it matters to him).
2. **Body in an impossible place** - *[Person] + [verb] + inside/under/on top of [something huge or moving].*
   "A guest stayed in his hotel room while the whole hotel was lifted." (our 13k shape)
3. **Tiny force, giant result** - *[Person] + [moved/stopped/lifted] + [huge thing] + with just [tiny thing].*
   "A lighthouse keeper could spin two tons of glass with just one finger." (our 17k hook)
4. **A rule that sounds insane** - *[Group] + had to + [absurd precaution] + [creepy/funny detail].*
   "Grave diggers tied a string from the coffin to a bell." Then "You see, ..." = the fear behind it.
5. **Wrong-belief fake-out** (older refs; use rarely): say the obvious belief as if true, then "Nope." at ~4.5 s.
   Costs 4-5 s; only when the belief is truly universal.
Banned in the hook (unchanged): outcome, mechanism name, twist, "changed the world", name/year/place opener, bait.

---

## 3. Beat structure with timings (60 s target; scale for 55-70 s)

| time | % | beat | what happens (R-Grave / R-Coaster shape) |
|---|---|---|---|
| 0.0-3.0 | 0-5 | **Hook** | one strange act, protagonist + object on screen from frame 1 |
| 3-10 | 5-16 | **"You see," world + stakes** | what the custom/object is, why it matters to HIM; ends with a want or a loss |
| 10-20 | 16-33 | **Problem + doubters** | "Except ...", "But the night before ...": something goes wrong; neighbours/rival/doctor say the viewer's objection, with 2-6-word quoted lines ("You go check!") |
| 20-33 | 33-55 | **Escalation (2-3 turns)** | each turn a NEW event: faster ring, the crowd, the rival's sabotage, the deadline; numbers/times the ear can track |
| 33-40 | 55-66 | **Twist / turn** | a fact that flips what we thought ("his wife isn't on her porch"; "he finally sees the skinny loop") + the narrator voices the viewer: "Wait, practiced?" / "But it's too late." |
| 40-52 | 66-87 | **Punchline: the fact decides it** | the fact/mechanism/motive lands as the reason one side wins: "You see," + at most 2-3 sentences, one everyday analogy, SHOWN through the characters (car on a hairpin at 5 vs 60) - the biggest visual moment sits here; no lecture |
| 52-60 | 87-100 | **Last line = consequence / motive** | one sentence that lands the irony ("...and the house was all hers"; "...just as the rival's cart hits the bottom"), video ends 0.3 s after the last word |

Rules from the references:
- **Every sentence opens with a turn word** - So / But / Except / Then / Instead / You see / Well (R-Coaster: 11 of 17
  sentences). This is SKILL.md's BUT/SO test made visible: write the connector first, then the sentence.
- **Two answers, two times**: the WORLD question is answered at 3 s; the STORY question (what happens / why did he)
  only at 65-90 %. Never answer the story question earlier.
- **The narrator talks like a friend telling gossip**: present tense after the hook ("his bell starts ringing"),
  short rhetorical Q&A ("Does he know what he's doing? Not really."), one meme-like aside per 15-20 s at most.
- **Characters speak in tiny quoted lines** (2-6 words) during the problem beats; the voice does them in character.
- **One planted detail pays off** (the practised ring pattern, the hammered curve, the shovel by the door).

---

## 4. Retention tricks (ranked by how often they appear in the two freeze-references)

1. **Continuous camera, no hard cuts in the first 35 s**: 91-93 % of frames move; scene changes are fly-throughs,
   whip-pans with motion blur, dissolves, or the camera passing through a wall/ground (cutaway of the earth from grave
   to bell). Hard cuts only at the twist (R-Grave 39-41 s). Confirms SKILL.md "few real cuts, spent on the turns".
2. **Cutaways that show the hidden thing**: a cross-section of the soil with the coffin below and the bell above; a
   loop seen whole from far away. Plan one cutaway per mechanism.
3. **Light tells time and mood**: warm sunset (hook) -> blue night with warm lamp pools (problem) -> bright green
   day (twist/payoff) -> pink dawn (ending). One lighting shift per act, never a static look for 60 s.
4. **Asking the viewer's question out loud** at the twist ("Wait, practiced?") then answering in the next 1 s.
5. **Comedy every ~10 s**: an absurd image (dummy crushed like a soda can), a dialogue ping-pong ("You go check!" /
   "No, you go check!"), the rival showing off right before his fall.
6. **The biggest visual moment at 65-71 %** (the ride, the dig-up), not in the hook.
7. **Ending on the consequence image**: the rival's crash (explosion on the last word), the widow with the shovel and
   the deed. No moral, no logo, no tail.
8. **In-world text only**: banners ("OPENING TOMORROW"), signs ("WEST"), the cart's name, a gravestone. No label
   cards, no titles. Captions 1-2 words at a time, white bold with black outline, lower-middle.

Art notes (both freeze-references; matches LOOK_V3 in SKILL.md - nothing to change there):
- Characters: round white bean heads with ink outlines, big expressive mouths/eyes, stick limbs inside simple
  clothes, one signature colour/hat each (red cap, orange hair, bun + purple dress); flat cel shading, readable at
  phone size. Max 3-4 named characters; crowds are the same rig recoloured.
- Sets: toy-like 3D worlds with painted textures, saturated sky (purple-orange dusk, deep blue night, cyan day),
  depth-of-field backgrounds, dense props (fences, lanterns, porches, signs), soft bloom on lights.
- Camera: crane drops and rises, orbits, push-ins on faces for reactions, POV ride shots for the climax.

---

## 5. Writing procedure (do it in this order)
1. Fill the idea score (6A). Below 16/20, or a 0 in rows 1-5 -> next candidate.
2. Write the **one-line story**: "<Person> wants <X>, but <obstacle>; the twist is <Y>; the answer is <mechanism/motive>."
3. Draft 4 hooks (SKILL.md 2b) using the formulas in section 2; run `retention_stats.py --hook` on all.
4. Write the beat table (section 3) with the turn word of each sentence first, then the sentences.
5. Read it aloud at 3.7 w/s (220-236 words for 60-64 s); cut any sentence that does not open, deepen or answer a question.
6. Fill the open-loop ledger and the script score (6B). Below 22/26 -> rewrite the weakest rows.
7. Only then voice (step 3).

---

## 6. Score sheets (copy into SCRIPT.md; the voice is not generated until both pass)

### 6A. Idea score (each 0-2; pass >= 16/20 and no 0 in rows 1-5)
| # | question | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Conflict: someone opposes the protagonist out loud? | nobody | vague "people doubted" | a rival / neighbours / boss with lines |
| 2 | A character we root for or laugh at, with a concrete want? | none / a group | a person, vague want | a person with a clear goal and a flaw or quirk |
| 3 | Stakes + deadline? | none | one of the two | money/life/pride AND a clock |
| 4 | Does the real fact DECIDE the ending (win/lose), not just explain it? | only explains | partly | it is the reason someone wins or loses |
| 5 | Twist available (planted detail flips meaning at ~60 %)? | none | weak | strong and checkable |
| 6 | Body / human scale in the first picture? | place, map, number | group of people | one person in danger or doing the impossible |
| 7 | Comedy available (doubters, rival showing off, absurd image)? | none | one | several |
| 8 | Ironic last line possible (consequence or motive in one sentence)? | no | flat | yes, it stings or makes you laugh |
| 9 | Freshness (not overdone, not in our library)? | famous | known | rarely told |
| 10 | Sources (2+ independent for the core fact/custom/mechanism)? | none | one | two+ |

### 6B. Script score (each 0-2; pass >= 22/26 and no 0)
| # | check | 2 = |
|---|---|---|
| 1 | Hook: 8-14 words, <= 3.0 s spoken, no comma, protagonist + act + object; passes `--hook` | all true |
| 2 | Hook hides outcome, mechanism, twist (cover-the-last-30 % test) | nothing leaks |
| 3 | By ~10 s: who he is, what he WANTS and what he stands to lose ("You see," / "The thing is,") | yes |
| 4 | An opponent (rival / doubters / neighbours) acts and speaks in the first third, with quoted lines | yes |
| 5 | A deadline or ticking problem is set and keeps ticking | yes |
| 6 | 2-3 escalation turns, each a NEW event that raises the stakes (not a new fact) | yes |
| 7 | Twist at 55-66 % + the narrator says the viewer's question out loud | yes |
| 8 | Punchline at 65-90 %: the fact decides who wins, in <= 3 sentences with one analogy, shown through the characters | yes |
| 9 | Explaining budget: <= 20 % of the words teach (custom, mechanism, numbers); the rest is action, dialogue, reaction | yes |
| 10 | Last line = the consequence or motive, ironic, no moral; video ends <= 0.4 s after it | yes |
| 11 | Every sentence starts with a turn word or is a deliberate punch; no "and then" joins | yes |
| 12 | Rate 3.6-4.0 w/s overall (hook 4.0-4.8), mean sentence 12-14 words, 220-236 words per 60-64 s; comedy every ~10-15 s | yes |
| 13 | Every fact has its searched source next to it; illustrated tale is marked and invents no history | yes |
Penalty: a sentence that only teaches (no character, no consequence) costs 1 point each after the second.

---

## 7. Keep it calibrated
After each upload, when the user reports views, add one row here: short, hook, views at 7 days, idea score. If a
short scores high but flops (or the reverse), write which row misled and adjust the row.

| short | hook (first 6 words) | views | idea score |
|---|---|---|---|
| lighthouse | "A lighthouse keeper could spin two ..." | 17k | (pre-guide) |
| chicago | "A guest at Chicago's finest hotel ..." | 13k | (pre-guide) |
| liecht | "A hundred and seventy armed soldiers ..." | 2.6k | (pre-guide) |
| rjukan | "A tiny Norwegian town mounted three ..." | 1.3k | (pre-guide) |
| dutchflood | "The Dutch opened their own dikes ..." | 1.1k | (pre-guide) |

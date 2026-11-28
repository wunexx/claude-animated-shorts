# Lessons from earlier shorts (cartoon-3d-short)

Every bug, trap and fix found while making the shorts, word for word, sorted by topic (moved out of SKILL.md on
2026-11-28 so the skill file stays readable; nothing was dropped). Do not read this file whole: `grep -n -i` for
your topic (a prop, `rain`, `hair`, `camera`, `z-fight`, a script name) and read the hits. The must-run list is
SKILL.md's "Pre-delivery bug checklist"; this file is the detail behind it.

## Pipeline, renders and scripts

- `scripts/bridge-stills.mjs` in the ready project renders composition `$COMP` (default `LloronaShort`): set
  `COMP=<Name>Short` for a new short. `PROPS='{"post":{...}}'` passes A/B toggles; `DEBUG=1` prints every browser log.

- Ink in the same merged effect pass as DOF gets overwritten. Ink must be its own pass before the blur.

- Pixel-sized post parameters must scale with resolution: stills are at 0.5, the final at 1.333. R3F clamps dpr to ≥ 1, so `--scale 0.5` stills still render a 1080x1920 buffer.

- **Disk:** every Remotion bundle copies `public/` into `remotion-webpack-bundle-*` in the temp folder and never deletes
  it (60+ GB filled a drive during the bridge passes; a render died with ENOSPC). env.sh / bridge-stills.mjs put it in
  `$STUDIO/.cache/remotion-tmp`, never the system temp. It still fills (~500 folders / 110 GB after 4 bridge rounds):
  when nothing is rendering, ask the user, then delete its `remotion-webpack-bundle-*` and
  `puppeteer_dev_chrome_profile-*` folders. `du -sh "$STUDIO/.cache"` shows the size.

- In JS strings use forward slashes in paths, never backslashes (`\r` becomes a carriage return).

- `--gl angle` is the GL backend for renders and stills (bridge-stills: env `REMOTION_GL` overrides it). If a machine
  renders black or fails on it, try `--gl swangle` once and write the result for that OS here.

- Remotion writes a silent audio track: mux with `-map 0:v:0 -map 1:a:0`.

- Sub-agents may not be able to write files: ask them for a ≤150-word final message and save it yourself to `out/<name>/<n>/REPORT.md`.

- (2026-11-26) `studio/scripts` is a link into the skill, and Node resolves imports from a script's REAL path:
  a .mjs script that imports a project package must load it with `createRequire(path.join(process.cwd(),
  "package.json"))` like bridge-stills.mjs does, and be run from `$STUDIO`.

- (2026-11-26) `tsc` is clean on the core template (TypeScript 7.0.2). EffectComposer takes no `null` children: pass
  optional passes as a filtered array (Bridge.tsx). Keep `tsc` at zero errors so "fix only what tsc reports" means
  the short's own code.

- Sub-agents get the same folder rule: put "source env.sh, work only in $STUDIO and $SHORTS_LIBRARY" in every brief.

- Scratch `.ts` files inside `out/` break `tsc`: name them `.txt`.

- 2K renders run ~4 fps (≈10 min for 67 s). Stills at 0.5 take 3-8 s each after a ~40 s bundle.

- timeline.py needs a `SHOTS` dict `{id: (a, b, light, place)}` (mix.py builds its report from it).

- (Sisyphus, user caught it after delivery) A set that keeps a moving object in a MODULE-LEVEL variable breaks in the
  final render: every crossfade builds a second world, the variable points at the newest copy, and the object vanishes
  from every later shot. Single-frame stills never show it. Keep per-world objects in the builder's own closure. And
  before delivering, scan the FINAL mp4 (every 20th frame as one tile sheet, ffmpeg select + tile) for missing props.

- (Atlas, 2026-11-18) The caption band rule bites at every camera: faces AND hero props must sit above y ~1280/1920.
  Now tooled: band defaults in step 4, the `band: true` pass in step 9 (BAND constant + BandGuide in captions.tsx,
  bandCheck in world.ts, summary in bridge-stills.mjs), core `rock()` + `fxRock`, FxPlace `bg` flag.

- (Atlas 2, 2026-11-18: first short made with the retention rules; voice 3.75 w/s, 5 pauses/min, 1.32 s per camera key,
  bed 4.4 dB under, payoff 63 %: every retention_stats line PASS; the user then found it rushed and
  overwhelming: 23 cuts, fragment sentences, a 5 w/s opening. Those checks measured speed, not clarity: see the
  2026-11-19 pacing rules.) No white flash: `FLASH_AT = -1`.

- (Penicillin 2, 2026-11-21, first short with turned cast + word accents) camstats under-reads our interiors: flat painted
  walls and big character cards break its tile tracking (frames "masked" or ~0 px/f during real moves). The final measured
  21 moves/min (26 % moving) while the camera path had ~37 pan/tilt accents/min + pushes. What helped / hurt: accents
  back to back (19 f every 0.65 s) MERGED into one drift and measured fewer moves; use short glides (14 f) with still gaps
  (>= 0.85 s apart); make the lateral part a pan (`accentPan`, `holdOn` uses it), since a truck barely moves the far wall.
  Accents that truck/push toward a near prop carry the lens into it (the dish stack): give such shots pans/tilts only.
  Add textured walls (tiles, posters, shelves) to interiors if the camera numbers must pass.

- (Rat Tails, 2026-11-22) Small animals as the heroes (rats): draw them big (the verifier called 0.36 m rat cards "specks";
  ~0.5 m side-run cards read at phone size), use the side run cycle whenever the motion is within ~60 deg of across the view
  (cast.ts `rat`, test |cos| < 0.86) and keep them on raised surfaces (a stall, shop counters, a toilet seat) so they stay
  above the caption band. Text on a side wall (a tally board) must be a PORTRAIT card: a landscape board in a narrow tunnel
  cannot be framed whole. A dark interior under the `night` preset stays near-black: use `golden` + warm PointLights
  (intensity ~25, distance 9) every ~3.5 m. A held-object action (pull a weed) must land >= 0.5 s before the next camera
  move starts, or it happens inside the blur. retention_stats counts the commented example lines in labels_data.ts as cards.

- (Emu War, 2026-11-23) Write SCRIPT.md and go straight on: the user does not want to approve scripts. Beats whose
  landings sit < ~1.3 s apart OVERLAP (the next move starts before the last lands: the rabbits insert showed only road):
  check `landing(n+1) - dur(n+1) > landing(n)`. A camera that tracks a moving vehicle (truck chase) carries the cast with
  it, so the camera-only motion blur ghosts them: set `MBLUR.lo` high for such a short. A gun mounted on a vehicle must
  sit above the cab roof or the lens ahead never sees it. Hook with a tall animal + a person in portrait: depth-stack from
  a low lens (y ~0.95), the animal towering at the frame edge near the lens, the person low in the gap; a foreground
  animal seen from behind is a brown blob. retention_stats' first-5-s articulation reads low when words.json merges
  "20" + ",000" into one token (voice_lines measured 4.00 before the merge). New: core `slouch` hat; sfx_lib mg_burst,
  jam_clank, engine, buzz, emu_boom, thumps, stamp; parts sets/emuwar, characters/emuwar_cast, cast/emuwar_helpers.
  (User caught after delivery) A flock that "runs away" straight from the lens only shrinks into a clump (back views,
  9 m/s): make it flee ACROSS the view (side run cycles, dust), pause, then react; keep the herders inside the lens cone.
  Medals / badges on a chest: ~1.2 m up (upper chest, wearer's left = screen right on a front view), only ~0.08 m in front
  of the body card; 1.27 m + 0.17 m toward the lens put them on the collar in close-ups.

- (Lighthouse) **`inkHull(m)` copies m's LOCAL transform:** add the hull to the SAME parent as the mesh. A cottage-roof hull
  added to the scene root floated into another place (at the origin) and inked a black band across every lantern shot.
  The same for anything MOVED per frame: put mesh + hull in one Group and move the group (the pool raft glided away and
  left its outline behind; the user caught it).
  Debug a mystery dark area with `PROPS post:{ink:false,lens:false,pre:false,mblur:false,bloom:false,grade:false}` (is it in
  the raw render?) and a Raycaster from `cam` in the set's `update` hook (log hit types / parents; matrixWorld may be stale).
  Never stack two shells a few cm apart (inner + outer roof): one DoubleSide shell.

- (Lighthouse) **Voice re-take after the picture is timed:** re-generate only the changed entry, try 2-3 `"seed"`s and keep
  the take whose length and pause count match; if later words shift by n frames, set `RETIME = [[cutFrame, n]]` in
  story.ts (core: Bridge renders `picFrame(f)`): n frames are inserted at the cut, captions / labels / audio stay in real
  time (re-run captions.py, shift labels after the cut, write audio timeline.py in real time).

- (Lighthouse) **Camera numbers:** measure on the grain-free proxy WITH the mix muxed in (`ffmpeg -i camproxy.mp4 -i mix.wav
  -map 0:v:0 -map 1:a:0`; a silent proxy crashes retention_stats). "move peak" > 18 px/f: lengthen every beat into the
  gap since the previous landing (<= 80 f, a script over CAMS) and set `BEAT_EASE = "cubic"` (story.ts; peak 1.5x the mean
  instead of quintic 1.88x). Lighthouse: quintic 24.2 -> cubic 18.5 px/f; "trap" (trapezoid) measured WORSE (19.7):
  camstats peaks come from the cruise phase. The between-beat push adds to every peak: keep it ~0.0025. "moving %" / "median speed" low: push 0.003-0.0035 between beats.

- (Lighthouse) Fact precision: "iron wheels" was not in any source (chariot wheels were bronze, later hardened steel), so
  the line was re-voiced as "steel wheels". Search the exact noun + adjective the script says, not just the topic.

- (Rjukan) A shade->sun reveal reads only faintly in stills when the sky stays bright blue: the verifier saw "an
  ordinary sunny town" on the shaded-town shot. Plan a visible contrast (sunlit far slope + dark foreground, warm vs
  cool) in the shot itself, not only a shadow edge on the road. A camera passing through a near prop (hat) inside a
  fast move trips short_qa's POPS; harmless if it reads as a wipe, but frame the move clear of props.

- (Chicago, 2026-11-27) **Crowd culling by "distance to the lens" per frame pops.** `if (dist(cam) < 3.2) continue`
  in cast.ts toggled trench workers on and off as the camera travelled along their lane; a worker drawn for 8 f between
  two culled spans flashed in and out (short_qa POPS f941). Evaluate the cull over the whole shot's camera path
  (`camAt(shot, f)` per frame) and fill drawn gaps shorter than ~20 f (`trenchCulled` in chicago/cast.ts). Run the
  probe on the camera path before the final render, not after.

- (Chicago) look_stats on the FINAL can fail by a hair when one long shot is a dark interior (13 s trench, luma .16):
  p98 .889 / dark .083 against .90 / .08, while the C stills gate passed. Accept with that reason, or brighten the
  interior's lamps in C; never regrade the whole film in D.

- (Chicago) ffmpeg here has no `drawtext` filter and no `-vsync` (use `-fps_mode passthrough`); frame-number tiles are
  made with `select=...,tile=` and the order written down instead.

- (Taipei D) bridge-stills.mjs crashed on a frame >= the composition length and lost the whole band summary; it now
  skips such frames. Keep band-pass frame lists < TOTAL anyway.

- (Taipei D) Motion strips straight from final.mp4 (ffmpeg select + c_mot/strip.py at 200 px) cost no extra render and
  include the captions, so the strip check and the caption sync check are one pass.

- (Taipei D) Final look_stats: detail .117 / p98 .893 / dark .087 (CHECK) with two night-typhoon shots (22 % of the
  runtime, p98 .69-.79) and 2K grain; accepted for that reason. Camera CHECKs (moving 51 %, 16.8 big moves/min) come
  from the deliberately held storm push (the 1 m swing must read) and the held park shot; noted, not changed after lock.

- (Taipei budgets) B2 ran 13 % and C 14 % of an 8 % budget each: B2 = two full still rounds (31 stills) on top of a
  projection grid search; C = one Opus verifier round (~75k tokens in its own context) + 2 fix batches + 2 wasted park
  renders (screen direction of the front-3/4 lens guessed wrong). Plan: one 3-still probe per new lens before a round.

- **(2026-11-28) User-caught bugs after the Taipei delivery (all passed the verifier; check them yourself):**
  - **(2026-11-28, 2nd review) Pose must follow facing:** a prop pose drawn for the front view (phone in both hands at
    the chest) stayed frontal on side / 3/4 cards with a profile head. toon.ts "phone" now blends by yaw (15 -> 65 deg):
    hands reach forward, phone edge-on in front of the face, near arm + hand drawn after the head. Every new prop pose:
    check it on a TurnSheet at yaw 0 / 45 / 90 / 150 AND on each holder's real facing in the short.
  - **Top-down layered ground needs height-scaled offsets:** depth step ~ z^2 / (near * 2^24): ~5 cm at 400 m, ~20 cm at
    850 m with near 0.2. A pad 5 cm over a kerb top flickered from 385 m. Keep flat layers >= 0.5 m apart at that range
    (or scale ~1/1000 of the distance), add polygonOffset per layer, and never let two boxes share a top (foot plaza vs
    neighbour kerbs). Check with a dense 2K strip (every 3 frames), never single stills.
  - **Cutaway geometry is seen from above too:** a single-sided ring "floor" read as a floating pink grid sheet once the
    camera rose over it. Cutaway floors are real slabs (extruded, closed steel edges at the cut, matching walls, neutral
    floor colour, rail posts); walk the WHOLE camera move in a strip and ask what the lens sees from each height.
  - **Hair layering:** long hair (`longhair`) was drawn after the body = over every woman's torso. Core toon.ts now draws
    the hair back layer BEFORE arms + torso (fringe/top only over the head; back views unchanged). Check every woman at 2K.
  - **Sign text fit:** "88F OBSERVATORY" at a fixed font ran off both ends. Every painted sign measures its text
    (`measureText`) and shrinks to fit with ~8 % side margins (taipei signT does; copy that into any new sign helper).
  - **Phone pose:** "hold" + a floating phone card read as hands down, phone glued to the torso. Use prop `"phone"`
    (forearms up, phone in both hands at the chin) or `"selfie"`.
  - **Top-down city:** a painted map + random boxes reads as flat squares and floating boxes from 385 m up. Use
    `cityBelow()` (library sets/taipei.ts.txt): street grid with lanes + crosswalks, cars, kerbed blocks, buildings
    standing on them with window sides, sunlit/shade tints, roofs + parapets + rooftop kit, parks, plazas, contact shadows.
  - **Z-fight at distance:** depth precision is ~0.1 m at 400 m and ~0.4 m at 800 m (near 0.1). Anchor plates must
    sink INTO a girder (never share its face); ground layers seen from far (map / plaza / road) >= 0.3 m apart or
    polygonOffset; a building stands IN a raised plinth, not on a coplanar disc.
  - **Rain direction:** on a CylinderGeometry rain sheet, texture offset.y must INCREASE with t to fall (a decreasing
    offset moves streaks UP). Rain cylinders that follow the lens are immune to camera moves; check a dense strip.
  - **Lightning from a cloud:** a bolt alone in open sky looks wrong; give it a storm-cloud mass with the bolt starting
    inside its base, lit up on the flash. A lens-centred transparent cloud band sorts LAST and paints over the bolt:
    band.renderOrder = -10, bolt 3, rain 5. Keep the bolt inside the portrait frame (horizontal fov ~0.56 x fov).
  - **Music level:** the user found the bed at ~-7 LU under the voice "a bit too loud": MUSIC_TARGET now ~-10 (step 8).
  - **(2026-11-28 check pass) Ink hands vanish on a dark prop:** the phone pose's ink finger dots sat on the dark phone,
    at the chin, half under the head: at 2K the phone read as a collar and the hands as missing. Hands holding a dark prop
    are SKIN dots with an ink ring, the prop sits clear below the chin (toon.ts phone, template too). Check new hand
    props on a TurnSheet (scripts/TurnSheet.tsx.txt) at yaw 0-80 before shots: it costs one still.
  - **(2026-11-28, 3rd review) Seated cards on swings / seats:** a seated card centred on a seat board has its legs
    pass DOWN THROUGH the board (the board's near half occludes the shins). Slide the card toward the lens along the view
    ray (~0.3 m, past the board's whole depth) and shrink it by the same ratio: identical on screen, bottom on the seat
    top, shins hanging in front of the front edge (taipei cast.ts case 5). Strip the whole swing arc (every 5 f).
  - **Check every sentence's subject on the FINAL, not just the plan:** the plan put the "plates" cut on "plates", so
    "It's made of 41 steel plates" started over the city; and an OTS on "Fair guess" ran on through "this ornament" with
    no ball in frame. Read the final with captions on: at each sentence start, is its subject on screen? Cut on the
    sentence's first word ("It's"), add a beat on the subject noun.
  - **Reuse a place's best builder everywhere it appears:** the city got a rich builder (cityBelow) for the 12-14 s
    top-down view, but the typhoon tower kept its older ~650 plain boxes. When a fix upgrades a place, grep every set
    that shows the same place and switch them all (cityBelow now has a `night` mode: dark walls, lit windows, fog).
  - **Rain must not fall inside cutaway interiors:** lens-centred rain cylinders pass THROUGH an open cutaway. Add a
    depth-only copy of the cut face (colorWrite false, depthWrite, transparent, renderOrder between the opaque room and
    the rain) so streaks behind the facade plane fail the depth test.
  - **Moving props must clear new geometry through their full range:** a new cutaway floor deck under a
    swinging ball cut through its lower half (the fix-2 deck was placed by eye). For every moved/added slab, compute the prop's lowest point over
    the whole swing (+ a margin) and strip the shot (taipei: deck top now 1.9 m under the ball); leave a pit/opening for what hangs below (dampers, pin, bumpers).

## Voice, words and sound

- (Sisyphus) New in the core: light `under` (Underworld: plum-red sky, ember key, set glows shown), Outfit `beard`, hats
  `crown` / `laurel` / `hood`, props `clipboard` / `book` / `["bolt", k]` (drawn 2.2x), shrug palms now at shoulder
  height, label `big` (scale factor, for an end card). A real 3D prop moved per shot (the boulder) lives in its set's
  `update` hook, posed from a story.ts function; turn its marked side to the lens per shot (yaw + small spin).

- (Atlas) Fact-label titles over ~10 characters overflow the card ("TITANOMACHY", "APOLLODORUS"): keep fact titles <= 10.

- (Napoleon, 2026-11-20) Cards always face the lens, so a crowd of small animals "running at" someone is shot from the
  side they run AWAY from: use a back view (`fxRabbit` pose `back`) for animals moving away from the lens and a front view
  for those coming toward it (pick the pose per frame from velocity vs the camera; library `napoleon_cast`). Keep a swarm
  BESIDE / BEHIND the hero, never between him and the lens (their faces land in the caption band). A row of props reads
  as a row only from its end (receding), never face-on. A held object needs >= ~15 % of the frame width (verifier: the
  treaty, whips and coin bag were too small); motion arcs (`fxSwish`) make a swing read. A plant can sit small and soft
  in another sentence's shot (the farmer's cart behind the cage doors). A vehicle leaving: the camera follows at ~55 %
  of its speed so it visibly drives off. New core: hats `bicorne` / `bicorne_plume`, prop `["whip", k]`, bigger `scroll`
  with a red seal. Parts: library/sets/napoleon.ts.txt (meadow, road, dog park) + characters/napoleon_cast.ts.txt.

- (Canute, 2026-11-20) A moving water level (rising tide, surge): call `c.water(geo)` and take the mesh it adds
  (`c.root.children[n]` with n = the child count just before) and set its `position.y` in the set's `update` hook from a
  story.ts function (library `canute` beachSet). A sea-side camera must stand IN the water close to the shoreline, or the
  sea never reaches the frame: raise the opening water level so the shoreline sits ~0.5 m from the subject.

- (Lighthouse) **Payoff position with a twist after it:** a post-payoff twist (here mercury poisoning) pushes the payoff
  early (58 %). Fix with delivery, not cuts: story entries before the payoff at tempo 1.12, the tail at 1.22, and trim
  tail words; it reached 62 %.

- (Lighthouse) **A reveal without a cut:** the pedestal swaps from wheels to the mercury cutaway under a puff (fxPuff) while
  the camera moves from the wheels down into the cutaway: one continuous move instead of a dissolve (saved one of the
  6/min cuts). Name / fact labels must END before the camera moves off their subject, and sit above hats, never on a face.

- (Chicago) The caption band is global: a close-up whose face sits low (couch senator f1841-1869) gets the caption across
  the beard. Frame close-ups with the face above ~60 % of the height, or move that cue's caption up in captions_data.

- (Chicago fix) Caption chunks that butt against each other must not fade: a per-chunk fade-out left the last 2-3 frames
  of every chunk at ~30 % (template captions.tsx now fades only at a real gap > 3 f, and never below 0.35).

- (Taipei D, 2026-11-28) The band check tested only the face CENTRE: faces whose centre sat ~80 px above the band had
  their chin under the caption text (verifier saw it, the check said clear). bandCheck (template world.ts) now tests
  the head span (centre +-0.2 m x scale). Fix a hit by lowering the look target ~0.1-0.2 m (the frame tilts down, faces
  rise ~45-75 px), not by moving cast. Small hand props (phones) get `bg: true` so the band pass skips them.

## Characters and cards

- A see-through card that does not write depth (`soft`) gets the depth of whatever is BEHIND it, so the lens blur
  smears it like background: a main character (the ghost) must use the depth-writing see-through material
  (`see: true` in FxPlace / `Fx.see`). `soft` is only for halos, mist, rings and other effects meant to be soft.
  When a second character stands behind the focused one at the end beat, focus between them with low blur.

- `<primitive dispose={null}>` overwrites the object's `dispose` with null: guard any cleanup call (`dispose?.()`).

- The picture is portrait: the HORIZONTAL field of view is only ~0.56 x the vertical one (fov 40 -> ~23 deg wide). Size
  big subjects (a planet, a bed card, a group) by the horizontal FOV, or they get cut at both sides.

- Billboard characters sitting on a bench must stand in FRONT of the seat box (z + 0.3), or the seat edge cuts their body.

- Extra sun/moon discs: Two Suns added camera-relative discs per shot (`DISCS` in its story.ts, posed in world.ts from
  the current camera's horizontal forward). Do NOT base disc positions on the shot's MEAN forward: a shot with a cut to a
  different direction puts the sun off-screen.

- (Yasuke, 2026-11-17) Billboard cards always face the lens, so a crowd "pushing a door" faces the camera: frame such
  beats from the side with the crowd split left/right (gap in the middle) so the door/subject stays visible.

- (Yasuke) A character in trousers on stick legs reads "spindly" next to robed (`dress`) characters: give every main
  character of a robed culture a `dress` too. Seated `dress` characters now keep the same collar (core toon.ts).

- (Yasuke) Dark skin at night goes near-black under the `night` preset: use a slightly lighter skin tone for night shots.

- (Sisyphus) A held prop drawn across the chest reads as "inside the character": hold boards/books out beside the body.

- (Erysichthon, 2026-11-18) Characters behind a table hide their hands (held props: see CHARACTERS.md).

- (Erysichthon) A see-through spirit: draw the body with `bodyFront`, then `destination-in` fill rgba(0,0,0,0.6) on the card
  canvas (whole-card opacity without overlap seams), `see: true`. Keep its glow off red props: the glow turns blood orange.

- (Atlas) A held overhead object = the `lift` pose + an fx card centred at `1.66 * scale + r * 0.9` above the feet (it rests
  on hands and head). New core outfit fields `tie`, `badge`, `stone`; parts library/sets/atlas.ts.txt + characters/atlas_cast.ts.txt.

- (Atlas 2) Silhouette a HELD fx card with its holder: draw it with `silhouette(pp, k)` after the drawing (toon.ts export)
  and put `k` in the fx key (`ball|sky|${k}`); `unveil(t, ts)` gives k. A silhouetted (mystery) character walking off should
  walk AWAY from the lens (z decreasing) so it stays in frame; reuse the same lit framing for the callback.

- (Atlas 2) A "follow" camera on a character walking away hides him behind the set's own props (rock, tree): the static
  callback framing read better. Verifier rounds: 1 full sheet + 1 re-check + one self-checked mini-batch.

- (Vasa, 2026-11-19) A long subject (a 40 m ship) in a portrait frame: view it from the bow/stern quarter so it is
  foreshortened, never broadside. Crowds, a second character or a held prop must sit inside the narrow lens cone
  (horizontal FOV ~0.56 x fov): place them from the camera (distance d along the view, lateral <= 0.2 d), not on a grid.
  A camera "on" a moving/rolling object = positions from the object's transform (story.ts `shipPt`) + roll = -object roll.
  New core hat `cavalier`; parts library/sets/vasa.ts.txt (warship, jetty, seabed, museum, diagram) + characters/vasa_cast.ts.txt.
  Underwater = `day` light + far fog + a soft blue tint card 0.6 m in front of the lens (night light was too dark).

- (Penicillin, 2026-11-19) Interior sets: build walls >= 4.5 m tall (sky showed above a 3.2 m wall in high wides). Portrait
  framing crops anyone ~0.7 m off the look axis at 4 m: put two-shot subjects within +-0.5 m of the camera x. A per-beat
  close-up of each half of a pair (two mouse cages) reads far better than one wide. New core prop `hold`; parts
  library/sets/lab.ts.txt + characters/penicillin_cast.ts.txt.

- (Canute) Portrait two-shots of a hero + a group: put the camera on the axis through a GAP in the group (two cards
  never sit side by side in a 22-degree-wide frame from the side); a low lens (y ~0.8) keeps a near hero's crown above
  far heads. A jump/leap reads from a high camera (y ~3.8) so the landing feet clear the props in front.

- (Canute) A diagram sphere in space: flat (MeshBasic) colours read better than lit ones; show a stretched ocean bulge
  as an OPAQUE shell placed behind the planet (only the stretched ends show), never a see-through shell over it. Core
  `sit` + `wave` = a seated character with a raised hand.

- (Canute, user caught it after delivery) A prop card standing BEHIND a character (throne back, door frame, sign,
  window) must not have an edge at face height: beside the head that edge reads as a strip sticking out of the face,
  and lined up with a hair or hat edge it slices the face. Make the backdrop prop rise above the head (or end below
  the shoulders). Check every close-up (head >= ~30 % of the frame width) at 2K for edges crossing the head.
  Effect cards (`out.fx`) fully face the camera (they pitch with it) while characters only yaw: under a low camera
  looking up, a tall fx card's top leans TOWARD the lens and can pass in front of a character standing 0.1 m in front
  of it (the throne hid the king's crown spikes). Keep a tall backdrop fx card >= 0.4 m behind the character.

- (Penicillin 2, 2026-11-21, the user caught it) A wide effect card on a wall (blackboard, calendar, sign) was cut
  diagonally: fx cards turn to face the camera, so under a camera looking up / down the card tilts and its corner goes
  behind the wall. Hang such cards with FxPlace `wall: <yaw>` (fixed facing, 0 = +z) 1-2 cm in front of the wall
  face; keep camera-facing cards for free-standing props only.

- (Lighthouse) **Look gate `dark`:** navy uniforms, black top hats and frock coats under night light push `dark` over .08.
  Use mid blues (#2f4f94), a coloured top hat (`tophat` now takes `cap`), lighter beards, brighter interior lamps.

- (Lighthouse, the user caught both after delivery) **Bearded faces must face the lens:** at a 3/4 turn the eyes and mouth
  slide sideways but the big beard shape does not, so the face reads lopsided ("the facial features look 3D"). Core
  cast.ts `front()` now limits bearded characters to 8 deg of turn (back views excepted); also avoid `tilt` leans on
  them. **Flat signs on a curved wall** (tower shaft, round room) sink into it at the edges: place a w-wide card at
  radius r - (w/2)^2/(2r) - 0.05 m, not on the wall radius.

- (Rjukan 2026-11-26) **Light as the story (template candidates, code in `src/videos/rjukan/`, not yet in
  templates/storybook):** a `shade` light preset (flat, no sun, blue sky: a valley in mountain shadow) and a `lowsun`
  preset with a WORLD-space sun (`SUN_WORLD` in story.ts; world.ts' sun is camera-relative and its shadow box stops at
  95/220 m) plus a per-shot `SHADOW(id, f)` range, so a ridge casts a real far shadow; keep the shade colour identical
  in both so the town looks the same before/after. Use lambert ~0.15 so sunlit ground reads brighter than shade. A
  reflected beam = additive cones + glow decal + a SpotLight added as a guarded `NUM_SPOT_LIGHTS` term in shade.ts and
  cardshade.ts. A Bezier `swoop` camera key avoids the flip of straight blends when look and position cross.

- (Chicago fix) Head paths at 72 points showed facets on 2K close-ups; blobPts now uses 144. The 1.2u ink hair-part
  line read as a crack: it is now a 3u curve in the hair's shade colour (toon.ts hatOn).

- (Taipei D) A held prop card on a front-card tourist ("hold" pose) must follow the card's VIEW: when |yawFor| > 100 the
  card shows its back, so put the prop on the far side (toward(cam, p, -d)), else it sits stuck on the back.
  SUPERSEDED 2026-11-28 for phones: use the toon.ts `"phone"` / `"selfie"` prop (see below).

- (Taipei D) A `push` pose that is only driven by contact (seat close) reads as a walking stance most of the time: keep
  the arms out at a base pose (~0.45) and add the lean on contact.

- **A swing drawn as one rope that disappears behind the kid reads as a HANGING.** Always two ropes to a wide plank
  with the kid between them (`swingKid` in toon.ts), and a frame whose legs clear the arc (A-frame at each end).

- Painted signs lit by a side sun go grey-blue and unreadable: give the sign face an unlit material.

- Golden rim light done as an offset outer copy turns every hat into a picture frame: inner rim only, head/torso only.

- Balcony/railing rails at chest height through characters: put the lens ~2.5 m up so rails cross legs, not torsos.

## Camera and framing

- Sight-line culling removes every house a camera ray passes through, from ANY shot in the same place: a low camera
  aimed across rooftops empties that street for every other shot too. Aim low cameras at points above the roofs.

- Cameras end up inside houses: the sight-line culler in build.ts/world.ts removes anything blocking any camera ray.

- A low camera on the town quay (|z| ~ 29-30.5) sits right behind the quay cope/parapet (`D0 .. D0+0.75` at |z| 30-30.5):
  the stone fills the bottom of the frame. Keep low lenses at |z| >= 30.7 (on the quay) or above D0 + 1.2.

- (Yasuke) A late shot that needs different light than its neighbour (e.g. a front-lit end shot inside a golden ending):
  split it into its own shot id and set `SUN_SHOT[id] = { az: 160, el: 32 }` (az 180 = sun behind the camera).

- (Sisyphus, 2026-11-17) Camera `roll` in story.ts is in RADIANS (cam.rotateZ): a "4 deg roll" is 0.07, never 4.

- (Sisyphus) Short format: 35-45 s works with the same pipeline (11 shots, ~135 words); the verifier asked for larger
  hero props at phone size (clipboard, bolt, sweat drops) and two-shots for punchlines: plan them big from the start.

- (Lighthouse, 2026-11-26) **Portrait + a big hero prop:** a 1.8 m lens fills the whole 1080 width at 3 m (horizontal FOV ~0.56 x fov). Size
  interiors so the lens can stand 3+ m back (lantern apothem 3.3 m), scale the prop (lens + pedestal x0.85), and frame
  the hero NEXT to it (keeper 1/3, lens 2/3), not both centred. A first-pass sheet with every shot too tight cost a round.

- (Lighthouse) **`pushK` pushes toward the LOOK point by a fraction of its distance:** with a look target 25 m away (the
  lighthouse) a 0.003/f push dollies the lens metres forward and straight past the captain it was framing. For beats that
  look far away use push <= 0.0003 (or a near look point). Moving subjects (a ship, a raft) read static when the camera
  tracks them: let them pass a FIXED camera, or follow at ~55 % of their speed.

- Props or flotsam closer than ~2 m to a lens become huge cut-off blobs at the frame edge. When a camera moves, re-check
  every prop near its new position (the river cameras moved into the floating hats).

- A foreground bush cut by the frame edge reads as a "green ball"; a foreground prop must be recognisable or gone.

## Sets, props, light and weather

- **Stretching boxes (stairs whose risers grow, Chicago):** a blocks/plank texture on a unit box scaled per frame
  smears and slides; give stretching parts a plain colour (ink lines carry the edges). A nosing box whose top sits at
  the tread top is coplanar -> z-fight: lift it ~4 mm (or polygonOffset).

- Film grain at 2.5 % made the 2K file 910 MB instead of ~250 MB and will turn to mush on YouTube; the reference has none. Keep it off.

- (Erysichthon) A gauge/counter must move ONE way to tell its rule (the verifier read a dip as "falling"). Blood = solid deep-red
  teardrops + one wavy trickle; a notch = dark V with a pale rim (a pale wedge with a tail reads as a flag).

- **The story's key object must be clearly visible in every shot that is about it** (Sisyphus shipped with the boulder
  he pushes not visible). Give every verifier brief a list of "must see" objects per shot and ask it to confirm each.

- Flags: red + yellow star/diamond reads as Vietnam's. Use a period-correct flag (St George's cross for England 1831).

## Other

- Flat holds read as freezes in QA (frozen span ≥12 f): every hold needs a creeping push-in.

## Process: Look-match loop (how the first look was reached; reuse for any "make it look like X" pass)
1. **Measure the reference first.** One analysis agent per topic (motion, depth, textures, characters, lighting, outlines, grade), each writing numbers, not adjectives, to `references/reports/<topic>.md`. Shared brief: `compare/CONTEXT.md`. Reports are the source of truth for every agent after.
2. **Sandboxes, one owner per file.** Copy the project folder to `src/videos/<name>_{cam,world,mat,char,post}` with entries `src/sandboxes/<n>/index.tsx` (same `index.tsx` as main, only the import path changed). Ownership used for the bridge:
   - cam: story.ts (camera keys, cuts, kicks, DOF table, foreground props)
   - world: world.ts, lights.ts, shade.ts, grade.ts (sun, sky, fog, river, colour, grade)
   - mat: paint.ts, build.ts (painted textures, buildings, props)
   - char: toon.ts, cast.ts, cardshade.ts (character drawing, posing, card lighting, fx cards)
   - post: ink.ts, Bridge.tsx, lensblur.ts (outline pass, composer, lens blur, bloom)
   Agents only edit their own files in their own sandbox and render stills with `BRIDGE_ENTRY=src/sandboxes/<n>/index.tsx node scripts/bridge-stills.mjs out/<name>/<n>/x_ <frames> 0.5`.
3. **Merge** with `python scripts/bridge_merge.py [cam,world,mat,char,post]` (backs main up to `backup/bridge_<time>/`, copies owned files only). Then `npx tsc --noEmit` (filter to the project folder), then **re-sync every sandbox from main** (`cp -f src/videos/<name>/* src/videos/<name>_<n>/`) before the next round.
4. **Verify** with a fresh Opus max agent: side-by-side sheets (`python scripts/sbs_sheet.py out.jpg --ours a b --ref r1 r2`), score each area out of 10 (colour day / golden, lighting, ink, textures, characters, depth, composition) plus a numbered fix list with frame numbers. Map each fix to the file owner and resume that owner's agent with SendMessage (keeps its context). Bridge scores: round 1 5/3/4/5/4/7/4/6 → round 2 5/4/5/6/4/7/6/6 → round 3 see notes.
5. Contracts between owners live in exported constants (e.g. `NOINK` layer from ink.ts, `dofAt`/`FOREGROUND` from story.ts, `LIGHTS`/`LOOK` from lights.ts). Changing a contract means telling every owner that reads it.

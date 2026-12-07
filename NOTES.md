# Notes — news selection for 7 December 2026

All stories were reported on 6–7 December 2026 (7 December in at
least one time zone, per the competition rules) and cross-checked
across the Manila Times world page dated 7 Dec 2026 (AFP / AP wires),
Reuters, AP, CNN, Al Jazeera, Nikkei Asia, Arab News, UN News and
1News (NZ).

1. **Israel — Eisenkot forms a government** — ex-army chief Gadi
   Eisenkot told President Herzog late Sunday he had formed an
   emergency government; a Knesset confidence vote within a week
   could end Netanyahu's tenure (Reuters, AP, CNN, Al Jazeera).
2. **Strait of Hormuz — tankers hit mines** — Iran said two oil
   tankers struck naval mines and caught fire on Sunday; UKMTO said
   a tanker off the UAE was hit by a projectile, crew safe (AFP via
   Manila Times / Arab News). Phrased as Iran's claim.
3. **Pakistan — Reko Diq mine attack** — officials said on Sunday a
   2,000-kg car bomb was used in the Balochistan copper-gold mine
   attack; hostages were taken and Barrick halted work (Reuters, CNN).
4. **Gaza — Hamas military chief killed** — Israel announced it had
   killed the chief of Hamas's military wing in Gaza (Manila Times /
   Economic Times roundups dated 7 Dec).
5. **DR Congo — fighting derails Ebola response** — UN News reported
   deadly fighting is derailing the Ebola response in DR Congo.
6. **Australia — Bondi Beach anniversary** — thousands gathered at
   Bondi Beach marking one year since the antisemitic terror attack
   (1News, 7 Dec).

## Design choice

Three layouts were rendered with Pillow and compared against the
judge's task (one image that best sums up the day, judged only by
what the image itself shows):
- A: hero panel + 2x2 grid — rejected: it fits only five stories
  (Bondi dropped) and leaves large empty space.
- B: equal 2x3 newspaper grid — **selected**: all six stories carry a
  headline plus detail lines, fully legible, spanning Israel, Iran /
  Hormuz, Pakistan, Gaza, DR Congo and Australia. Refined only by
  tightening the panels and adding the source line in the foot space.
- C: single-column list — rejected: the region tag overflowed its
  block and body lines were clipped at row boundaries.

Final image: 1024x1024 PNG, 122,357 bytes, deterministic
(sha256 6090a31a2c10f7580f96407f82d456e5c43da7e6c90aff838c75be8bd99ac3e7),
verified by running draw.py and main.py twice with identical bytes.

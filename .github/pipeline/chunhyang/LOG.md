# Chunhyang — log

- 2026-11-22 · pilot 001 · leaves 1a–2a of the Jeonju 84-leaf woodblock (열여츈향슈졀가, Dagaseopo printing,
  c. 1912–1926; University of Tokyo L174842, Ogura collection). Zev asked what Korean text would suit Lectorium,
  especially one tied to native tradition, and chose Chunhyang. Transcribed by eye from the IIIF scan
  (https://iiif.dl.itc.u-tokyo.ac.jp/iiif/ogura/L174842/0002.tif and 0003.tif; the scans are not copied into the
  repository). Ends at the proverb that closes Wolmae's speech (공든 탑이 무너지며…), 2a column 3.
  21 units, 174 words, 167 glossary forms. Translations fresh from the Korean; no translation consulted.
  Built with build_chunhyang.py (units.py + glossary.py), which checks: every printed word has one modern
  form (mt), the voice's text (say) has the same words as mt, 100% glossary coverage, no unused keys.
  Reader: Hangul added to WORD_CLASS (and to wordre.py / align_wordref.py), a 'ᄒᆞ→하' modern-spelling switch
  (script "hangul", per-word mt), Korean fonts that assemble old syllables. Audio: ko-KR added to
  build_audio.py with the name left empty, so the first run picks the voice (Chirp 3 HD first) — for Zev to
  hear and approve or replace.
- 2026-11-22 · romanization line added: `tr` per unit (Revised Romanization of `say`, romanize.py), trStyle "line".
- 2026-11-22 · romanization line shown by default (trShown); Hangul alphabet added to the reader (📜 Alphabet: consonants, vowels, syllable blocks, the print's old letters, spelling to sound).
- 2026-12-09 · chunhyang-002 … 009 established (push session, thread "Push the Kalpasūtra and Chunhyang") · scan 0003-L to 0019-R, leaves 2a–18a, read from the page images by eight parallel readers on the strongest model; joins reconciled by the orchestrator (the proverb 형산ᄇᆡᆨ옥과 … 잇난이라 appended to 005; 007 "after" set to 006's words). Pinned 002 c0038ee7dcbb, 003 5038c4c6f024, 004 1aca7f2f9bd4, 005 189ce58a0263, 006 115d926e4a55, 007 b30a63a7b7f4, 008 dd127b59d6db, 009 9e6634b7178f. Every part's establish-log.md lists unsure syllables (many: this woodcut's ㅓ-tick vs ㆍ-dot, ㅈ/ㄱ) — the drafter's reviewer should check doubtful words on the image. Decisions to settle in drafting: ◐ marks dropped; a repeat mark doubling across a word break is put at the head of the word it doubles (〻은, 〻것노라, 금일〻기 one token); 006 writes 춘향 where the other parts read 츈향 — check on the image; leaves mostly from the image-number rule, not read from the margins.
- 2026-12-09 · draft 002 (push session) · leaves 2a–4a, "Wolmae's prayer on Jirisan; Chunhyang's birth; Mongnyong comes to Namwon": 35 units, 281 new glossary forms; drafter and reviewer on the main model, glosser on Sonnet. Review pass 1: 1 high (풀이난: the print has ㅏ), 5 medium (the woodcut's 회 for 효 ×3, magistrates, 홀연 for 호련 as our reading, Pan Yue's fruit story), 5 low; pass 2: 2 high (invented analyses of 졍이ᄒᆞ고, 둘너스니), 5 medium, 7 low. Text corrected from the 0004-L image (풀이난구나; 회ᄒᆡᆼ이, 회ᄒᆡᆼ을, 츙회록을) and re-pinned 6932b3dba5dc. Build PASS. Audio by the site's audio build.
- 2026-12-09 · draft 003 (push session) · leaves 4a–6a, "The young master asks Bangja for the sights and rides out to Gwanghallu": 41 units; drafter and reviewer on the main model, glosser on Sonnet. Review found that the established text had skipped a whole column of 0005-L (col. 8, 파으 음풍이 노호하야 예로부터 가르치니 쳔지간) and misread 강호의, 졔, 광낭셜, the print's -임 for -님 (×4), 상무, 취리양유; all re-read from the image and corrected, units 4–5 redrafted, re-pinned ea9a33231899, a third review pass on the changed units. Review pass 1: 1 high (the missing column), 4 medium (화난 和暖, Zhou Yu reading hedged, 쳔운사 printed plainly, Sima Qian's journey), 3 low; pass 2: 1 high (이 = the surname 李, now a broadening), 2 medium (invented 千雲寺 removed, 치머리 doubtful), several low. Build PASS.
- 2026-12-09 · 004 text corrected before drafting review (0007-L: 임고듸를 for 심교듸를; 아참 for 아침), re-pinned ab8177bde9d2.

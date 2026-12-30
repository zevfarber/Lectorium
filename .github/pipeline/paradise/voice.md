# Voice for Syriac — prepared, not run

Google has no Syriac voice. The rule for languages nobody here speaks: the voice with the higher score in the phoneme check (`phone_score.py`) wins.
Voicing is paused until 1 January 2027 and stays inside the monthly limit; the trial is run by hand only (`voice-trial.yml`).

Candidates, each on the first ten units of paradise-153:
1. Arabic voice (`ar-XA-Chirp3-HD-Achernar`) reading Arabic letters. ḥ ṭ ʿ ṣ q ʾ ḏ ṯ ḵ ḡ are all native to it; weak points: p (say ب or پ), g (ج / گ), ē and ō.
   This won for Ugaritic (86 against 73).
2. German carrier voice (`de-DE-Wavenet-B`) with every sound spelled out in IPA; weak points: ʿ ḥ ṭ ṣ q ʾ.
3. Gemini, if it is switched on by then.

Ideal sounds for scoring (classical East Syriac): `syr.py` output, with ʾ ʔ, ḇ w (v between vowels), ḡ ɣ, ḏ ð, ḥ x (the eastern sound, as the alphabet page says; ħ also counts), ṭ tˤ, y j, ḵ x, ʿ ʕ, ṣ sˤ, š ʃ, ṯ θ; a ā e ē ī ō ū = a aː ɛ eː iː oː uː;
doubled consonants restored where the grammar asks (ṣallī, abbā).

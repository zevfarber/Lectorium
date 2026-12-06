# Sound-by-sound listener — calibration

Recognizer: `facebook/wav2vec2-xlsr-53-espeak-cv-ft`. Score = share of broad sounds that differ (0 = identical).
Planted mistakes: the same clip scored against its request with one word swapped, and against another clip's request.

| Language | Clips | Real (median / 90th pct) | One word wrong (median) | Whole clip wrong (median) | Gain from one wrong word (median) | Catch rate at line | One wrong word caught (word check) | Clips with a flagged word (real) |
|---|---|---|---|---|---|---|---|---|
| Ancient Greek | 40 | 0.19 / 0.29 | 0.28 | 0.79 | +0.049 | whole clip wrong caught 100% at 0.31 | 82% | 32% |
| Latin | 40 | 0.14 / 0.19 | 0.20 | 0.82 | +0.065 | whole clip wrong caught 100% at 0.21 | 85% | 12% |
| Old English | 40 | 0.27 / 0.35 | 0.33 | 0.84 | +0.055 | whole clip wrong caught 100% at 0.37 | 88% | 45% |
| Akkadian (Old Babylonian) | 40 | 0.15 / 0.26 | 0.26 | 0.78 | +0.086 | whole clip wrong caught 100% at 0.28 | 78% | 8% |
| Old Norse | 0 | | | | | |

Rows with the largest real score (most likely real faults), per language:

- Ancient Greek · odyssey-117/16 · 0.31 · flagged words: none · said: ˈalo de tɔʏ eˈreɔ sʏ de mɛ ˈkholon ˈentheo thʏˈmɔj · heard: a l o d i t o i r i o s u d i m e k h o l o n i n t i o t u m oɪ
- Ancient Greek · odyssey-117/2 · 0.30 · flagged words: none · said: hɔs eˈpɔn dˈmɔesɪn aˈrɛɪa teʊkheˈedɔken · heard: h o s i p o n d m oɪ s ə n a ɹ eː a t i o k iː d o k i n
- Ancient Greek · odyssey-064/51 · 0.29 · flagged words: gar · said: se gar aʊˈtɛn panˈtɪ eˈɪskes · heard: ts i ɡ a aʊ t e n p a n t e i s k i s
- Ancient Greek · odyssey-064/17 · 0.29 · flagged words: ˈekhe · said: aɪˈe dˈombros ˈekhe tethaˈlʏja teˈersɛ · heard: aɪ iː d o m b r o s s i k i t i t h a l u j a t i e s e
- Ancient Greek · odyssey-064/57 · 0.27 · flagged words: none · said: se de kertoˈmeusan oˈɪɔ taʊtagoreʊˈemenaɪ hɪneˈmas ˈphrenas ɛperoˈpeʊsɛjs eˈpe mɔʏ e eteˈon ge ˈphɪlɛn es patrɪdhɪˈkanɔ · heard: ts i d i k e ɾ t o m i u s a n r oɪ aʊ t aʊ t a ɡ o r i o i m i n aɪ h i n e m a s p r i n a s e p i r o p i o s e s e p i m o i i t i o n ɡ e p e l e n i s p a
- Latin · ovid-met-051/12 · 0.25 · flagged words: ˈrʊɪt · said: ˈtʊrba ˈrʊɪt tanˈtaɪkwɛ ˈwɪrʊm kɔŋˈnɔskɛrɛ ˈfaːmaɪ ˈɛkspɛtɪt · heard: t uː b a v oː d t a n t aɪ k w eː ɾ w uː l r ʊ m k ɔ m n ɔ s ɡ ɛ r eː f a m aɪ ɛ k s p ɛ ɾ t ə t
- Latin · ovid-met-021/7 · 0.19 · flagged words: aʊkˈtoorɪs · said: ɔkˈtaːwoo ˈrʊrsʊs ɛˈɔsdɛm ˈwiːdɪt ɛt ɛst ˈwɛstraɪ siː ˈtanta pɔˈtɛntɪa ˈplaːgaɪ ˈdiːksɪt ʊt aʊkˈtoorɪs ˈsɔrtɪn kɔnˈtraːrɪa ˈmuutɛt nʊŋk ˈkwɔkwɛ wɔs ˈfɛrɪam · heard: o k t a v o r o s o s e o s t e m w iː d ə t ɛ t ɛ s t w ɛ s t r aɪ s i t a n t a p o t ɛ n t e a p l a ɡ aɪ d iː k s ə t ʊ n t ɔ k t oː v e s s o t e n k o n t
- Latin · ovid-met-005/23 · 0.19 · flagged words: ˈɔwees · said: nat ˈlʊpʊs ˈɪntɛr ˈɔwees ˈfʊlwoos ˈwɛhɪt ˈʊnda lɛˈoonees ˈʊnda ˈwɛhɪt ˈtiːgrees nɛk ˈwiːrees ˈfʊlmɪnɪs ˈaːproo ˈkruura nɛk aːˈblaːtoo ˈproosʊnt weeˈlookɪa ˈkɛrw · heard: n a d l o p o s i n t e o i z f u l w o s w e h e t u n d a l e o n i s u n d a w e h e t t i ɡ r i s n e ɡ w i r i s f u l m e n i s a p o k r u r a n e k a b 
- Latin · ovid-met-062/54 · 0.19 · flagged words: none · said: fʊŋkˈtakwɛ manˈdaːtoo feeˈkʊndʊm ˈdeesɛrɪt ˈɔrbɛm ˈɪŋkwɛ ˈdɔmoos ˈɪnɔpees adsʊˈeeta rɛˈwɛrtɪtʊr ˈantra · heard: f o ŋ k t a k uː aɪ m a n d a t oː f i iː k u n d u m d iː s r i t o b ɛ m i ŋ k uː e d o m o s i n o p iː i s a t s u iː t a r e w ɛ ɾ t e t o ɾ a n t r a
- Latin · ovid-met-034/16 · 0.19 · flagged words: none · said: ˈdiːwees ˈagriː ˈdɔrʏlaːs kwoo nɔn pɔˈseedɛrat ˈaltɛr ˈlaːtɪʊs aʊt ˈtɔtɪdɛm tɔˈleebat ˈtuurɪs aˈkɛrwoos · heard: d iː w o s a ɡ ɹ i d o r u l a s k o n o n p o s i d e r a t a l t e l a t e o s aʊ t o t e d e m t o l i b a t u v e s a k ɛ ɡ o s
- Old English · beowulf-fitt-42/7 · 0.42 · flagged words: none · said: ˈwiːjlɑːf ˈmɑðɛlɔdɛ ˈwiːçstɑːnɛs ˈsʊnʊ · heard: w iː l a v m a ð ʌ l a d a w iː ʃ s t a n d æ z z s oː n ɔ
- Old English · beowulf-fitt-41/4 · 0.42 · flagged words: ˈʊndɛr · said: bæɑx ɛft ˈθɔnɑn æɑld ˈʊndɛr ˈɛɔrðwæɑlː · heard: b æ ɑː k ɛ f t ð ɑː n ɑː n ɛ ɔ l d ə n d ɛ æ ɚ ð w æ
- Old English · beowulf-fitt-07/9 · 0.41 · flagged words: none · said: ˈsɪθːɑn θɑː ˈfæçθɛ feːɔ ˈθɪŋgɔdɛ · heard: s aɪ ð ð ə n ð ɑː f æ ʃ ð ɛ f eɪ oː ð ɪ n ŋ ɡ ɑː d ɛ
- Old English · beowulf-fitt-19/9 · 0.35 · flagged words: ˈθɔnɛ · said: θy heː ˈθɔnɛ feːɔnd ˈɔvɛrkwoːm jɛˈhnæjdɛ ˈhɛlːɛ gɑːst · heard: f uː h iː θ ɑː n d a f eɪ ɑː n d a v ɛ k w ʊ m j ɛ h n aɪ d ɐ h ɛ l l ɛ ɡ ɑː s t
- Old English · beowulf-fitt-42/16 · 0.33 · flagged words: ˈʊtɔn, ɔnd · said: ˈʊtɔn nuː ˈɛfstɑn ˈoːðrɛ ˈsiːðɛ seːɔn ɔnd ˈseːtʃæɑn ˈsæɑrɔjɪmːɑ jɛˈθræk ˈwʊndʊr ˈʊndɛr ˈwæɑlːɛ · heard: b ʌ l t ɑː n n uː ɛ f s t ɑː n oː ð ɹ ɛ s s iː ð a s eɪ ɑː n ɑː n s eɪ tʃ aɪ ɑː n s æ ɹ ɑː j ə m ɑː j ɛ θ ɹ æ k w ʊ n d ɚ ə n d ɛ w ɛ l
- Akkadian (Old Babylonian) · hammurabi-litany/63 · 0.36 · flagged words: ˈnɪʃiː · said: ˈreɪ ˈnɪʃiː ʃa ɪpˈʃetʊʃʊ ˈɛlɪ ˈɪʃtar ˈtaːbaː · heard: r i e n i iː ʃ a e p ʃ e t o ʃ o e l e i ʃ t a t a v a
- Akkadian (Old Babylonian) · hammurabi-prologue/5 · 0.31 · flagged words: none · said: ˈɪna ˈlɪbɪʃʊ ʃaˈrutam daːˈriːtam ʃa ˈkiːma ʃaˈme ʊ ˈɛrtsɛtɪm ɪʃˈdaːʃa ˈʃʊrʃʊdaː ʊkɪˈnuʃʊm · heard: i n a l e b e ʃ o ʃ a r uː t a m d a r iː t m ʃ a k iː m a m iː o r a ts l t eː m ɪ ʃ t a ʃ a ʃ o l ʃ u l d a o k i n uː ʃ o n
- Akkadian (Old Babylonian) · hammurabi-litany/58 · 0.27 · flagged words: none · said: ʃu ˈɪgmɪlʊ ˈnɪʃiː ˈmɛra ʊ ˈtʊtʊl · heard: ʃ uː i ɡ m e l o n i ʃ iː m e r a o t o t oɪ l
- Akkadian (Old Babylonian) · hammurabi-litany/56 · 0.26 · flagged words: ʃar · said: ˈaʃared ʃar ˈaːlɪm mʊˈkanɪʃ ˈdadmiː pʊˈratɪm · heard: a ʃ a r iː t ʃ a a l ɪ m m o k a n ɪ ʃ d a t m iː p o v a t ɪ m
- Akkadian (Old Babylonian) · hammurabi-laws-112-126/22 · 0.25 · flagged words: ˈʊlʊ, ˈʊlʊ · said: ˈʊlʊ bel ˈbiːtɪm ˈnaʃpakam ɪpˈtema ˈʃɛam ˈɪlkɪ ˈʊlʊ ˈʃɛam ʃa ˈɪna ˈbiːtɪʃʊ ɪˈʃapkʊ ˈana ˈgamrɪm ˈɪtakɪr · heard: o l o b e l b iː t ə m n a ʃ b a ɾ k a m e t eː m a ʃ eː a m i l k eː o l o eː a m ʃ a i n a ɾ b iː t ɪ ʃ o ʃ a p k o a n a ɡ a m r ɪ m e t a k eː

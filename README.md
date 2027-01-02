# Des-Chiffres-et-Des-Lettres-Naomi-Sutong-
The project of Des Chiffres et Des Lettres

## Each game has two rounds:
1. Numbers Round
   - You are given 6 numbers drawn from small numbers (1–10) and large numbers (25, 50, 75, 100), plus a random 3-digit target (100–999).
   - Use each number **at most once** with '+', '-', '*', '/' to reach the target.
   - Every intermediate result must be a **positive integer**; division must be exact (e.g. '75 / 25' is allowed, '8 / 3' is not).
   - Score: '100 - floor(|target - guess| / 10)', clamped to 0–100.
2. Letters Round
   - Choose vowel (V) or consonant (C) 10 times to draw 10 random letters.
   - Enter the longest valid English word you can build with those letters **(each letter used at most once).**
   - Score: '100 - (L - l) * 10', clamped to 0–100, where 'L' is the longest possible word and 'l' is your word length.

## How to Play

1. Make sure you have Python 3.10 or newer.
2. Download the English word list 'words.txt' from: https://raw.githubusercontent.com/dwyl/english-words/master/words.txt
3. Save words.txt **in the same folder as 'game.py'** (do not commit it to GitHub — it is large).
4. Run the game

# Project-2-Number-Guessing-Game
A Number Guessing game with word counter for a file in python.
# Number Guessing Game & Word Counter

## Run
Needs Python 3.10 or newer. Keep `sample.txt` next to `main.py`, then from that folder run:

    python main.py

## Scoring rule
The secret number is from 1 to 100 and you get 10 attempts. The score starts at 100 and
drops 10 points per wrong guess (first try = 100, tenth try = 10, not found = 0).
Invalid or out-of-range entries do not use up an attempt. The best score is kept until you quit.

## Word counter
Ignores case and punctuation and shows total words, unique words and the top 10.
Apostrophes are removed ("didn't" becomes "didnt"); other punctuation separates words.
Common words such as "the" and "and" dominate the results because they are not filtered out.

`sample.txt` is a short retelling of the fable The Tortoise and the Hare.

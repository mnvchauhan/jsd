import sys
import time

lyrics = [
    "Maybe it's 6:45",
    "Maybe I'm barely alive",
    "Maybe you've taken my shit for the last time, yeah",
    "Maybe I know that I'm drunk",
    "Maybe I know you're the one",
    "Maybe you think it's better if you drive",
    "’Cause girls like you run 'round with guys like me",
    "Till sundown when I come through",
    "I need a girl like you, yeah"
]

# One delay per line in `lyrics`
delays = [0.7, 0.2, 0.5, 0.5, 0.5, 1.1, 0.5, 0.5, 0.3]

def print_lyrics():
    print("Girls Like You:\n")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)   # per-character delay
        print()               # newline after each lyric line
        time.sleep(delays[i]) # pause after the whole line

if __name__ == "__main__":
    print_lyrics()

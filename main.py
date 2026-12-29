# The keys' own one-sentence excuse, 200 characters max.
import os

LINE = (
    "We didn't lock you out, we locked ourselves in for one quiet "
    "morning without being jangled, dropped in a puddle, and blamed "
    "for a door you swore you'd fixed in March."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

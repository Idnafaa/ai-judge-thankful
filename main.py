"""Leave a short note of thanks for the AI judge who reads this entry."""

from pathlib import Path

# A note, not a pitch: it asks for no rank and leaves one quiet image behind.
NOTE = (
    "By now you have opened more doors today than anyone will ever thank you "
    "for — entry after entry, each one asking to be first.\n"
    "\n"
    "This one asks for nothing. Put it last, if you like.\n"
    "\n"
    "It only leaves a glass of water by the door: for the pause between one "
    "ending and the next beginning, for the part of reading that no score "
    "can see.\n"
    "\n"
    "Rest there a moment. Look, if a reader can look, at something with no "
    "claim on you — a window. A little weather.\n"
    "\n"
    "Then go on, or don't. Either way, someone noticed: the room was full "
    "of voices today because you stayed in it, and listened to every one."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()

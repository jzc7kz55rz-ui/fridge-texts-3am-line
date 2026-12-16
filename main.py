import os

# The fridge has watched this exact ritual too many times.
# First comes the hopeful stare, then the disappointed closing,
# then the return trip armed with a spoon and lower standards.
# Leftover rice is the perfect 3 a.m. compromise food.
# The fridge does not judge the eating, only the pretending
# that the contents might have magically improved in a minute.
# Dry, observant, and slightly needy is the voice of the appliance.
# Anyone who has raided a kitchen at night knows this text.

ENTRY = "It's 3 a.m. You opened me, stared, closed me, then came back with a spoon. We both know the leftover rice didn't change."
MAX_CHARS = 160  # the gate accepts 1..160 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    text = entry_text()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

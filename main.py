import os

# One-line pancake recipe for the make.fun bounty; the entry text below is
# written verbatim to entry.txt and stays inside the 200-character gate.
ENTRY = (
    "Whisk 1c flour,1Tbsp sugar,2tsp baking powder,½tsp salt,¾c buttermilk,"
    "1 yolk,2Tbsp brown butter; rest 10min, fold in its beaten white, "
    "fry ¼c scoops medium-low till bubbles pop, flip once—cloud-tall."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

import random
import string


def random_text():
    base = ''.join(random.choices(string.ascii_letters, k=10))
    if random.random() < 0.3:
        base += ',comma'
    if random.random() < 0.3:
        base += ' "quote"'
    if random.random() < 0.2:
        base += '\nnewline'
    return base


def generate_csv(path, rows=10000, cols=5):
    with open(path, "w", encoding="utf-8", newline="") as f:
        for _ in range(rows):
            row = [random_text() for _ in range(cols)]
            f.write(",".join(f'"{x.replace("\"", "\"\"")}"' for x in row))
            f.write("\n")


if __name__ == "__main__":
    generate_csv("big_test.csv")
    print("big_test.csv generated")

def char_kgrams(text, k):
    return set([text[i:i+k] for i in range(len(text)-k+1)])

def word_kgrams(text, k):
    words = text.split()
    return set([' '.join(words[i:i+k]) for i in range(len(words)-k+1)])

if __name__ == "__main__":
    files = ["data/D1.txt", "data/D2.txt", "data/D3.txt", "data/D4.txt"]
    for f in files:
        with open(f, "r") as doc:
            text = doc.read().strip()
            print(f"\nDocument: {f}")
            print("2-char grams:", char_kgrams(text, 2))
            print("3-char grams:", char_kgrams(text, 3))
            print("2-word grams:", word_kgrams(text, 2))

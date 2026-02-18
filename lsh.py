from utils import generate_hash_functions, minhash_signature
from kgrams import char_kgrams

def lsh(signatures, b, r):
    """Locality Sensitive Hashing implementation"""
    bands = []
    for i in range(b):
        band = {}
        for idx, sig in enumerate(signatures):
            key = tuple(sig[i*r:(i+1)*r])
            if key not in band:
                band[key] = []
            band[key].append(idx)
        bands.append(band)

    candidates = set()
    for band in bands:
        for bucket in band.values():
            if len(bucket) > 1:
                for i in range(len(bucket)):
                    for j in range(i+1, len(bucket)):
                        candidates.add((bucket[i], bucket[j]))
    return candidates

def probability_curve(s, b, r):
    """Probability that two signatures with similarity s are a candidate pair"""
    return 1 - (1 - s**r)**b

if __name__ == "__main__":
    # Load documents
    files = ["data/D1.txt", "data/D2.txt", "data/D3.txt", "data/D4.txt"]
    texts = [open(f).read().strip() for f in files]
    sets = [char_kgrams(t, 3) for t in texts]

    # Generate signatures
    t = 160
    funcs = generate_hash_functions(t)
    sigs = [minhash_signature(s, funcs) for s in sets]

    # Run LSH
    b, r = 8, 20   # 160 = 8 bands × 20 rows
    candidates = lsh(sigs, b, r)

    print("Candidate pairs found by LSH:")
    for pair in candidates:
        print(pair)

    # Show probability curve for some similarity values
    for s in [0.5, 0.7, 0.9]:
        prob = probability_curve(s, b, r)
        print(f"Similarity={s}, Probability={prob:.4f}")

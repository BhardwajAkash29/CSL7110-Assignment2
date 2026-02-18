from utils import generate_hash_functions, minhash_signature, jaccard_estimate
from kgrams import char_kgrams

files = ["data/D1.txt", "data/D2.txt"]

texts = [open(f).read().strip() for f in files]
sets = [char_kgrams(t, 3) for t in texts]

for t in [20, 60, 150, 300, 600]:
    funcs = generate_hash_functions(t)
    sigs = [minhash_signature(s, funcs) for s in sets]
    sim = jaccard_estimate(sigs[0], sigs[1])
    print(f"t={t}, Approx Jaccard(D1,D2)={sim:.4f}")

from utils import generate_hash_functions, minhash_signature, exact_jaccard
from lsh import lsh

def load_movielens(path="data/movielens/u.data"):
    users = {}
    with open(path) as f:
        for line in f:
            uid, mid, rating, ts = line.split()
            uid, mid = int(uid), int(mid)
            if uid not in users:
                users[uid] = set()
            users[uid].add(mid)
    return users

users = load_movielens()

# Different configurations for LSH
configs = [
    (50, (5, 10)),   # t=50, r=5, b=10
    (100, (5, 20)),  # t=100, r=5, b=20
    (200, (5, 40)),  # t=200, r=5, b=40
    (200, (10, 20))  # t=200, r=10, b=20
]

for t, (r, b) in configs:
    funcs = generate_hash_functions(t)
    sigs = {u: minhash_signature(movies, funcs) for u, movies in users.items()}
    sig_list = [sigs[u] for u in users]
    candidates = lsh(sig_list, b, r)

    false_pos, false_neg = 0, 0

    # Check candidate pairs
    for u1, u2 in candidates:
        exact = exact_jaccard(users[u1+1], users[u2+1])
        if exact < 0.6:
            false_pos += 1

    # Check missed pairs
    for u1 in users:
        for u2 in users:
            if u1 < u2 and exact_jaccard(users[u1], users[u2]) >= 0.6:
                if (u1-1, u2-1) not in candidates:
                    false_neg += 1

    print(f"t={t}, r={r}, b={b}, False Pos={false_pos}, False Neg={false_neg}")

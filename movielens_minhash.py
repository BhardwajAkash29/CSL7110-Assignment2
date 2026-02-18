from utils import generate_hash_functions, minhash_signature, jaccard_estimate, exact_jaccard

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

for t in [50, 100, 200]:
    funcs = generate_hash_functions(t)
    sigs = {u: minhash_signature(movies, funcs) for u, movies in users.items()}
    # Compare pairs
    false_pos, false_neg = 0, 0
    for u1 in users:
        for u2 in users:
            if u1 < u2:
                exact = exact_jaccard(users[u1], users[u2])
                approx = jaccard_estimate(sigs[u1], sigs[u2])
                if approx >= 0.5 and exact < 0.5:
                    false_pos += 1
                if approx < 0.5 and exact >= 0.5:
                    false_neg += 1
    print(f"t={t}, False Positives={false_pos}, False Negatives={false_neg}")

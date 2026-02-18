import random

def generate_hash_functions(t, m=10000):
    funcs = []
    for _ in range(t):
        a, b = random.randint(1, m-1), random.randint(0, m-1)
        funcs.append(lambda x, a=a, b=b, m=m: (a*x + b) % m)
    return funcs

def minhash_signature(doc_set, funcs):
    sig = []
    for f in funcs:
        sig.append(min([f(hash(g)) for g in doc_set]))
    return sig

def jaccard_estimate(sig1, sig2):
    return sum([1 for i in range(len(sig1)) if sig1[i]==sig2[i]]) / len(sig1)

def exact_jaccard(set1, set2):
    return len(set1 & set2) / len(set1 | set2)

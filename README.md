# CSL7110 Assignment – Min-Hashing and Locality Sensitive Hashing

## 🎓 Overview
This repository contains the implementation and analysis for the CSL7110 assignment, focusing on **Min-Hashing** and **Locality Sensitive Hashing (LSH)**.  
The work demonstrates how approximate similarity search techniques can be applied to both **text documents** and the **MovieLens dataset**, highlighting trade-offs between accuracy and efficiency.

---

## 📂 Project Structure
CSL7110_Assignment/
│── data/
│   ├── D1.txt, D2.txt, D3.txt, D4.txt   # Sample text documents
│   └── movielens/u.data                 # MovieLens 100k dataset file
│
│── kgrams.py              # Generates character and word k-grams
│── utils.py               # Helper functions (hashing, Jaccard, signatures, dataset loader)
│── minhash.py             # Min-Hash similarity for text documents
│── lsh.py                 # Locality Sensitive Hashing implementation for text
│── movielens_minhash.py   # Min-Hash on MovieLens dataset
│── movielens_lsh.py       # LSH on MovieLens dataset
│── README.md              # Project documentation

---

## ⚙️ Setup Instructions
1. Install **Python 3.8+**.
2. Clone this repository:
   ```bash
   git clone <repo-link>
   cd CSL7110_Assignment

3.Place the text files D1.txt–D4.txt inside data/.

4.Download the MovieLens 100k dataset from GroupLens (grouplens.org in Bing) and copy u.data into data/movielens/.

▶️ Running the Assignment (Question-wise)

Q1 – K-Grams

python kgrams.py

Generates 2‑char, 3‑char, and 2‑word k‑grams for the text documents.

Q2 – Min-Hashing (Text Documents)

python minhash.py

Computes approximate Jaccard similarities for D1 & D2 with signature lengths (20, 60, 150, 300, 600).

Q3 – Locality Sensitive Hashing (Text Documents)

python lsh.py

Runs LSH on text documents, prints candidate pairs, and probability curve values.

Q4 – Min-Hashing (MovieLens Dataset)

python movielens_minhash.py

Computes approximate vs exact Jaccard similarities between users, reports false positives/negatives for 50, 100, 200 hash functions.

Q5 – LSH (MovieLens Dataset)

python movielens_lsh.py

Runs LSH with multiple band/row configurations:

(r=5, b=10) for 50 functions

(r=5, b=20) for 100 functions

(r=5, b=40) and (r=10, b=20) for 200 functions

Reports candidate pairs and error rates.
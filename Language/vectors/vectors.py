from scipy.spatial.distance import cosine
import numpy as np
import os

filename = "vectors.txt" if os.path.exists("vectors.txt") else os.path.join("vectors", "vectors.txt")

with open(filename, encoding="utf-8") as f:
    words = dict()
    for line in f:
        row = line.split()
        word = row[0]
        vector = np.array(row[1:], dtype=float)
        if len(vector) == 100:
            words[word] = vector

def distance(w1, w2):
    return cosine(w1, w2)

def closest_words(embedding):
    distances = {
        w : distance(embedding, words[w])
        for w in words
    }
    return sorted(distances, key=lambda w: distances[w])[:10]

def closest_word(embedding):
    return closest_words(embedding)[0]

print(closest_words(words["queen"] - words["woman"] + words["man"]))
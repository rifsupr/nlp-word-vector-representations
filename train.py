import os
import re
import pandas as pd

from gensim.models import Word2Vec

os.makedirs("model", exist_ok=True)

# ===============================
# Load Dataset
# ===============================

df = pd.read_csv("dataset/IMDB Dataset.csv")

# Gunakan sebagian data agar proses cepat
df = df.head(5000)

# ===============================
# Cleaning sederhana
# ===============================

def clean(text):
    text = text.lower()
    text = re.sub("<br />", " ", text)
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["review"] = df["review"].apply(clean)

sentences = [text.split() for text in df["review"]]

# ===============================
# Train Word2Vec
# ===============================

model = Word2Vec(

    sentences=sentences,

    vector_size=100,

    window=5,

    min_count=2,

    workers=4,

    epochs=20

)

model.save("model/word2vec.model")

print("Model berhasil disimpan.")
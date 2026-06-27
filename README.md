# 🎯 Word Vector Representation Explorer using Word2Vec

Aplikasi sederhana untuk mempelajari **Word Vector Representation** menggunakan algoritma **Word2Vec** pada dataset **IMDb Movie Reviews**.

Project ini dibuat sebagai media pembelajaran **Natural Language Processing (NLP)** untuk memahami bagaimana sebuah kata direpresentasikan sebagai vektor numerik dan bagaimana hubungan semantik antar kata dapat divisualisasikan.

---

# 📌 Fitur

- 📖 Membaca dataset IMDb Movie Reviews
- 🧹 Melakukan preprocessing sederhana
- 🧠 Melatih model Word2Vec
- 🔍 Mencari Word Vector berdasarkan kata
- 🤝 Menampilkan Most Similar Words
- 📈 Visualisasi Word Embedding menggunakan PCA
- 🌐 Interface interaktif menggunakan Streamlit

---

# 🏗 Project Structure

```
word-vector-app/
│
├── dataset/
│   └── IMDB Dataset.csv
│
├── model/
│   └── word2vec.model
│
├── output/
│
├── train.py
├── app.py
├── requirements.txt
└── README.md
```

---

# 📚 Dataset

Dataset yang digunakan adalah:

**IMDb Movie Reviews Dataset**

Contoh data:

| review | sentiment |
|---------|-----------|
| One of the best movies... | positive |
| This movie is terrible... | negative |

Dataset dapat diperoleh dari:

https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews

Simpan dataset pada folder:

```
dataset/
    IMDB Dataset.csv
```

---

# ⚙️ Instalasi

Clone repository

```bash
git clone https://github.com/username/word-vector-app.git

cd word-vector-app
```

Install dependency

```bash
pip install -r requirements.txt
```

---

# 🚀 Training Model

Sebelum menjalankan aplikasi, model Word2Vec harus dibuat terlebih dahulu.

Jalankan:

```bash
python train.py
```

Program akan:

- Membaca dataset IMDb
- Membersihkan teks
- Melatih model Word2Vec
- Menyimpan model

Output:

```
model/
    word2vec.model
```

---

# ▶️ Menjalankan Aplikasi

Setelah model selesai dibuat, jalankan:

```bash
streamlit run app.py
```

Browser akan otomatis membuka:

```
http://localhost:8501
```

---

# 🎯 Cara Menggunakan

1. Jalankan aplikasi Streamlit.
2. Masukkan sebuah kata, misalnya:

```
movie
```

3. Klik tombol **Cari**.

Aplikasi akan menampilkan:

- Word Vector
- Most Similar Words
- Nilai Similarity
- Visualisasi PCA

---

# 📊 Contoh Interface

```
Word Vector Representation Explorer

Vocabulary : 42,531

Vector Size : 100

Input Word

movie

[ Cari ]

---------------------------------------

Word Vector

0.234

-0.341

...

---------------------------------------

Most Similar Words

film

movies

cinema

actor

story

---------------------------------------

Embedding Visualization
```

---

# 🔄 Workflow Project

```
IMDb Dataset
      │
      ▼
Text Cleaning
      │
      ▼
Tokenization
      │
      ▼
Word2Vec Training
      │
      ▼
Word Embedding
      │
      ▼
Save Model
      │
      ▼
Streamlit App
      │
      ▼
Search Word
      │
      ▼
Most Similar Words
      │
      ▼
PCA Visualization
```

---

# 📖 Penjelasan Singkat

## Word2Vec

Word2Vec adalah algoritma yang mengubah kata menjadi representasi vektor numerik sehingga kata yang memiliki makna serupa akan berada pada posisi yang berdekatan di ruang vektor.

Contoh:

```
movie
film
cinema
```

akan memiliki posisi yang saling berdekatan.

---

## Word Vector

Setiap kata direpresentasikan sebagai vektor berdimensi tertentu.

Misalnya:

```
movie

[

0.234,

-0.126,

0.445,

...

]

```

Vector ini digunakan untuk menghitung kemiripan antar kata.

---

## Cosine Similarity

Kemiripan antar kata dihitung menggunakan Cosine Similarity.

Contoh:

| Word | Similarity |
|------|-----------:|
| film | 0.91 |
| cinema | 0.88 |
| actor | 0.82 |

Semakin mendekati **1**, semakin mirip maknanya.

---

## PCA Visualization

Karena Word Vector memiliki banyak dimensi (misalnya 100 dimensi), PCA digunakan untuk mereduksi menjadi 2 dimensi agar dapat divisualisasikan.

---

# 📂 Output

Training menghasilkan:

```
model/

word2vec.model
```

Aplikasi akan menampilkan:

- Word Vector
- Similar Words
- Similarity Score
- PCA Visualization

---

# 📦 Library

- Python
- Streamlit
- Gensim
- Pandas
- Matplotlib
- Scikit-Learn

---

# 📈 Pengembangan Selanjutnya

Project ini dapat dikembangkan menjadi:

- t-SNE Visualization
- UMAP Visualization
- Word Analogy
- Interactive Embedding Plot
- FastText
- GloVe
- BERT Embedding
- BERTopic Integration

---

# 👨‍💻 Author

**Arif**

Master's Student in Information Technology

Natural Language Processing | Machine Learning | Artificial Intelligence

---

# ⭐ Jika project ini bermanfaat

Silakan berikan ⭐ pada repository ini.

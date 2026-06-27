import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from gensim.models import Word2Vec
from sklearn.decomposition import PCA

# ====================================
# Load Model
# ====================================

model = Word2Vec.load("model/word2vec.model")

st.set_page_config(
    page_title="Word Vector Representation",
    layout="wide"
)

st.title("🎯 Word Vector Representation Explorer")

st.write(
    "Eksplorasi hasil Word2Vec menggunakan dataset IMDb Movie Reviews."
)

# ====================================
# Sidebar
# ====================================

st.sidebar.header("Informasi Model")

st.sidebar.write(f"Vocabulary : {len(model.wv)} kata")

st.sidebar.write(f"Vector Size : {model.vector_size}")

# ====================================
# Input
# ====================================

word = st.text_input(
    "Masukkan sebuah kata",
    value="movie"
)

# ====================================
# Cari
# ====================================

if st.button("Cari"):

    if word not in model.wv:

        st.error("Kata tidak ditemukan.")

    else:

        st.success(f"Kata '{word}' ditemukan.")

        st.subheader("Word Vector")

        vector = model.wv[word]

        st.dataframe(
            pd.DataFrame(
                vector,
                columns=["Value"]
            )
        )

        st.subheader("5 Kata Paling Mirip")

        similar = model.wv.most_similar(
            word,
            topn=5
        )

        similar_df = pd.DataFrame(
            similar,
            columns=[
                "Word",
                "Similarity"
            ]
        )

        st.table(similar_df)

        # ===========================
        # PCA
        # ===========================

        st.subheader("Visualisasi Embedding (PCA)")

        words = [word]

        words.extend(
            [w for w, _ in similar]
        )

        vectors = [
            model.wv[w]
            for w in words
        ]

        pca = PCA(
            n_components=2
        )

        points = pca.fit_transform(vectors)

        fig, ax = plt.subplots(
            figsize=(8,6)
        )

        for i, w in enumerate(words):

            ax.scatter(
                points[i,0],
                points[i,1]
            )

            ax.text(
                points[i,0],
                points[i,1],
                w,
                fontsize=10
            )

        ax.set_title("Word Embedding PCA")

        st.pyplot(fig)
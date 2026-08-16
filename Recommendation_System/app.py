import streamlit as st
import pandas as pd
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------
# Load dataset
# -----------------------------
movies = pd.read_csv("tmdb_5000_movies.csv")

movies = movies[['title', 'overview', 'genres', 'keywords']]

movies.dropna(inplace=True)


# -----------------------------
# Convert genres and keywords
# -----------------------------
def convert(obj):
    L = []
    for i in ast.literal_eval(obj):
        L.append(i['name'])
    return L


movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

movies['genres'] = movies['genres'].apply(lambda x: " ".join(x))
movies['keywords'] = movies['keywords'].apply(lambda x: " ".join(x))


# -----------------------------
# Create tags
# -----------------------------
movies['tags'] = (
    movies['overview']
    + " "
    + movies['genres']
    + " "
    + movies['keywords']
)


# -----------------------------
# Create new dataframe
# -----------------------------
new_df = movies[['title', 'tags']].copy()

new_df['tags'] = new_df['tags'].apply(lambda x: x.lower())


# -----------------------------
# Vectorization
# -----------------------------
cv = CountVectorizer(
    max_features=5000,
    stop_words='english'
)

vectors = cv.fit_transform(new_df['tags']).toarray()


# -----------------------------
# Similarity
# -----------------------------
similarity = cosine_similarity(vectors)


# -----------------------------
# Recommendation function
# -----------------------------
def recommend(movie):

    index = new_df[
        new_df['title'].str.lower() == movie.lower()
    ].index[0]

    distances = similarity[index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movies_list:
        recommendations.append(new_df.iloc[i[0]].title)

    return recommendations


# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🎬 Movie Recommendation System")

st.write(
    "Enter the name of a movie and get 5 similar movie recommendations."
)

movie = st.selectbox(
    "Select a movie",
    new_df['title'].values
)


if st.button("Recommend Movies"):

    if movie:

        try:

            recommendations = recommend(movie)

            st.subheader("Recommended Movies:")

            for i, movie_name in enumerate(recommendations, start=1):
                st.write(f"**{i}. {movie_name}**")

        except IndexError:

            st.error("Movie not found. Please enter a valid movie name.")

    else:

        st.warning("Please enter a movie name.")
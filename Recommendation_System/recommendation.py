import pandas as pd
import ast 
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("tmdb_5000_movies.csv")

print(movies.head())
print(movies.shape)
print(movies.columns)
print(movies.info())
movies=movies[['title','overview','genres','keywords']]
print(movies.head())
print(movies.isnull().sum())
movies.dropna(inplace=True)
print(movies.isnull().sum())
print(movies['genres'][0])
def convert(obj):
    L=[]
    for i in ast.literal_eval(obj):
        L.append(i['name'])
    return L
print(type(movies['genres'][0]))
movies['genres']=movies['genres'].apply(convert)
movies['keywords']=movies['keywords'].apply(convert)
print(movies['genres'][0])
print(movies['keywords'][0])
movies['genres']=movies['genres'].apply(lambda x:" " .join(x))
movies['keywords']=movies['keywords'].apply(lambda x:" " .join(x))
print(movies.head())
movies['tags']=movies['overview']+" "+movies['genres']+" "+movies['keywords']
print(movies[['title','tags']].head())
new_df=movies[['title','tags']].copy()
print(new_df.head())
new_df['tags']=new_df['tags'].apply(lambda x:x.lower())
print(new_df['tags'][0])
cv=CountVectorizer(max_features=5000,stop_words='english')
vectors=cv.fit_transform(new_df['tags']).toarray()
similarity = cosine_similarity(vectors)
print(similarity.shape)
print(similarity[0]) 
def recommend(movie):
    index = new_df[new_df['title'].str.lower() == movie.lower()].index[0]

    distances = similarity[index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    for i in movies_list:
        print(new_df.iloc[i[0]].title)

recommend("avatar")





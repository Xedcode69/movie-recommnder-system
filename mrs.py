import pandas as pd
import difflib
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer


# create dataframe
movie_df = pd.read_csv("./data/movies.csv")

# create list of titles
title_list = movie_df["title"].to_list()

# select features
features = ["genres", "keywords", "tagline", "cast"]

# initiate an empty string for null values
for feature in features:
    movie_df[feature] = movie_df[feature].fillna("")

# combine all features into a single field
combined_features = movie_df[features].agg(" ".join, axis=1)

# initializing an instance of tfifvectorizer
vectorize = TfidfVectorizer()

# vectorize features
feature_vectorize = vectorize.fit_transform(combined_features)

# get similarity score
similarity_scores = cosine_similarity(feature_vectorize)


def recommend(reqMovie):
    # get close matches
    close_matches = difflib.get_close_matches(reqMovie, title_list)

    # get the closest match
    closest_match = close_matches[0]

    # get the corresponding index
    index = movie_df[movie_df["title"] == closest_match]["index"].values[0]

    get_similarity_scores = list(enumerate((similarity_scores[index])))

    sorted_similarity_scores = sorted(
        get_similarity_scores, key=lambda x: x[1], reverse=True
    )

    i = 1
    recommended_movies = []
    for score in sorted_similarity_scores:
        index = score[0]
        title = movie_df[movie_df["index"] == index]["title"].values[0]
        if i < 6:
            recommended_movies.append(title)
            i += 1

    return recommended_movies

import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page config
st.set_page_config(page_title="BookFlix", layout="wide")

#  Title
st.markdown("<h1 style='text-align: center;'> BookFlix</h1>", unsafe_allow_html=True)


#  Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("books (2).csv")
    df = df[['title', 'authors', 'categories', 'thumbnail']]
    df.dropna(inplace=True)
    return df

df = load_data()


#  Create similarity model
@st.cache_data
def create_similarity(data):
    data['combined'] = data['title'] + " " + data['authors'] + " " + data['categories']
    
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vectors = cv.fit_transform(data['combined']).toarray()
    
    similarity = cosine_similarity(vectors)
    return similarity

similarity = create_similarity(df)


#  Recommendation function
def recommend(book_name):
    index = df[df['title'] == book_name].index[0]
    distances = similarity[index]

    books_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended = []
    for i in books_list:
        recommended.append({
            "title": df.iloc[i[0]]['title'],
            "image": df.iloc[i[0]]['thumbnail']
        })
    return recommended


# Dropdown
selected_book = st.selectbox(
    "Choose a book",
    df['title'].values
)


# Button
if st.button("Recommend"):
    recommendations = recommend(selected_book)

    st.write("## Recommended for you")

    cols = st.columns(5)

    for i, book in enumerate(recommendations):
        with cols[i]:
            if book["image"]:
                st.image(book["image"], use_container_width=True)
            else:
                st.write("No Image")

            st.markdown(
                f"<p style='text-align:center; font-size:14px;'>{book['title'][:40]}...</p>",
                unsafe_allow_html=True
            )
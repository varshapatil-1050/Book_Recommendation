BookFlix – Content-Based Book Recommendation System

BookFlix is a simple and interactive book recommendation system that suggests similar books based on their title, author, and category. The project was developed to explore how Natural Language Processing (NLP) techniques can be used to build a recommendation engine without relying on user ratings.

Instead of recommending books based on other users' preferences, BookFlix analyzes book metadata and finds books with similar characteristics using text vectorization and cosine similarity.

---
 Features

- Search and select a book from the available collection
- Get Top 5 similar book recommendations
- Displays book cover images for each recommendation
- Interactive and user-friendly interface built with Streamlit
- Fast recommendations using a precomputed similarity matrix

---
 Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- CountVectorizer
- Cosine Similarity

---

##  Dataset

The dataset contains information about books, including:

- Title
- Author
- Category
- Thumbnail (Book Cover)

The recommendation model combines these features to identify books with similar content.

---

##  How It Works

1. Load and clean the dataset.
2. Combine the title, author, and category into a single text feature.
3. Convert the combined text into numerical vectors using **CountVectorizer**.
4. Calculate similarity scores using **Cosine Similarity**.
5. Recommend the Top 5 most similar books based on the selected title.

---

## Running the Project

Clone the repository:

bash
git clone https://github.com/your-username/BookFlix-Book-Recommendation-System.git


Install the required libraries:
bash
pip install -r requirements.txt

Run the Streamlit application:

bash
streamlit run app.py


##  Future Improvements

- Use TF-IDF Vectorizer for better text representation.
- Include book descriptions for richer recommendations.
- Add filters based on genre and ratings.
- Build personalized recommendations using user preferences.
- Deploy the application online.


## About This Project

This project was created as part of my learning journey in **Data Analytics** and **Machine Learning**. It helped me understand how recommendation systems work using text processing techniques and how to build an interactive web application with Streamlit.

---

## Author

**Varsha Patil**

Aspiring Data Analyst | Python | SQL | Power BI | Machine Learning

If you found this project interesting, feel free to ⭐ the repository.

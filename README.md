# 🎬 Movie Recommendation System

An AI-powered Movie Recommendation System built using **Python, Pandas, Scikit-learn, and Streamlit**. The application recommends movies similar to the one selected by the user using a **Content-Based Filtering** approach.

---

## 🚀 Features

* 🎥 Select a movie from thousands of titles
* 🤖 AI-powered movie recommendations
* 📊 Content-Based Filtering using Cosine Similarity
* ⚡ Fast recommendation engine using precomputed similarity matrix
* 🎨 Interactive Streamlit web interface

---

## 📸 Application Screenshot

<p align="center">
  <img src="assets/recommend.png" width="900">
</p>

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* NLTK
* Streamlit
* Pickle

---

## 📂 Project Structure

```
movie-recommendation-system/
│
├── app/
│   └── app.py
│
├── data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── models/
│   ├── movies.pkl
│   └── similarity.pkl
│
├── notebooks/
│   └── movie_EDA.ipynb
│
├── src/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧠 Machine Learning Workflow

1. Data Cleaning
2. Feature Engineering
3. Text Preprocessing
4. Stemming using NLTK
5. Vectorization using CountVectorizer
6. Cosine Similarity Calculation
7. Content-Based Recommendation

---

## 📊 Dataset

TMDB 5000 Movies Dataset

* 4,800+ Movies
* Movie Metadata
* Cast Information
* Crew Information
* Genres
* Keywords
* Overview

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/aarushi481/movie-recommendation-system.git
```

Navigate to the project

```bash
cd movie-recommendation-system
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/app.py
```

---

## 📸 Application Screenshot

(Add a screenshot here after uploading it to the repository.)

---

## 🔮 Future Improvements

* Movie Posters using TMDB API
* Movie Ratings
* Genre Filters
* Search Suggestions
* Cloud Deployment

---

## 👩‍💻 Author

**Aarushi Goyal**

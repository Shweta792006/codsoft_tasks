# 🎬 Movie Recommendation System

## 📌 Overview

This project is a **Content-Based Movie Recommendation System** that recommends movies similar to a movie selected by the user.

The system analyzes the movie's **overview, genres, and keywords** and finds movies with similar content using **CountVectorizer** and **Cosine Similarity**.

The application is built using **Python and Streamlit** to provide an interactive user interface.

---

## ✨ Features

* 🎬 Movie recommendation based on content similarity
* 🔎 Select a movie from a dropdown
* 🤖 Content-Based Filtering
* 📊 Text feature extraction using CountVectorizer
* 📐 Movie similarity calculation using Cosine Similarity
* ⭐ Top 5 similar movies recommended
* 🖥️ Interactive Streamlit interface

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* TMDB 5000 Movies Dataset

---

## 📂 Dataset

The project uses the **TMDB 5000 Movies Dataset**.

The following features are used:

* `title`
* `overview`
* `genres`
* `keywords`

These features are combined into a single `tags` column for recommendation.

---

## ⚙️ How It Works

The recommendation system follows these steps:

1. Load the movie dataset.
2. Select relevant features.
3. Remove missing values.
4. Extract genre and keyword names from the dataset.
5. Combine overview, genres, and keywords into a `tags` column.
6. Convert text into numerical vectors using **CountVectorizer**.
7. Calculate similarity between movies using **Cosine Similarity**.
8. Find the movie selected by the user.
9. Sort movies according to similarity scores.
10. Display the top 5 recommended movies.

### Workflow

```text
Movie Dataset
      ↓
Data Cleaning
      ↓
Feature Selection
      ↓
Create Tags
      ↓
CountVectorizer
      ↓
Numerical Vectors
      ↓
Cosine Similarity
      ↓
Top 5 Recommendations
      ↓
Streamlit App
```

---

## 🚀 Installation

Clone the repository and install the required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

Run the Streamlit application using:

```bash
streamlit run app.py
```

The application will open in your web browser.

---

## 💻 Application

The user can select a movie from the dropdown menu and click **Recommend Movies** to receive five similar movie recommendations.

Example:

```text
Selected Movie: Avatar

Recommendations:
1. Aliens
2. Mission to Mars
3. Moonraker
4. Silent Running
5. Spaceballs
```

---

## 🔮 Future Improvements

* Add movie posters using the TMDB API
* Add movie ratings and release year
* Improve the user interface
* Deploy the application online
* Explore collaborative filtering techniques

---

## 👩‍💻 Author

**Shweta Chhabra**

B.Tech – Data Science

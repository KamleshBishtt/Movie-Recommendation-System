# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using Python, Machine Learning and Streamlit. It recommends movies similar to the user's favourite movie based on movie features.

## 📌 Project Overview

This project uses content-based filtering to recommend movies by comparing their genres, keywords, taglines, cast and directors.

The application allows users to enter a movie name and discover 30 similar movies through an interactive Streamlit interface.

## 🎯 Project Objectives

- Build a content-based movie recommendation system.
- Process and combine relevant movie features.
- Convert text data into numerical vectors using TF-IDF.
- Calculate movie similarity using Cosine Similarity.
- Create an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Difflib
- Streamlit

## ⚙️ How It Works

1. Load the movie dataset.
2. Select genres, keywords, tagline, cast and director.
3. Handle missing values.
4. Combine selected features into a single text representation.
5. Apply TF-IDF Vectorization to convert text into numerical vectors.
6. Calculate similarity scores using Cosine Similarity.
7. Match the user's movie input with the closest movie title.
8. Display the top 30 similar movie recommendations.

## 📂 Project Files

- `app.py` – Streamlit application.
- `movies.csv` – Movie dataset.
- `PRJ_Movie_Recommendation.ipynb` – Jupyter Notebook containing the implementation.
- `PRJ Movie Recommendation.docx` – Project documentation.
- `PRJ Movie Recommendation.html` – HTML version of the notebook.

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/KamleshBisht/Movie-Recommendation-System.git
```

### 2. Navigate to the project folder

```bash
cd Movie-Recommendation-System
```

### 3. Install the required libraries

```bash
pip install pandas numpy scikit-learn streamlit
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

### 5. Open the application

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 💡 Example

Enter **Iron Man** to receive recommendations such as:

- Iron Man 2
- Iron Man 3
- Avengers: Age of Ultron
- The Avengers
- Captain America: Civil War

## 👨‍💻 Author

**Kamlesh Bisht**

Aspiring Data Analyst | Python | SQL | Power BI | Machine Learning

GitHub: [KamleshBisht](https://github.com/KamleshBisht)

## 🚀 Live Demo

Try the Movie Recommendation System here:

[Click here to open the Movie Recommendation App](https://movie-recommendation-system-csnhqstigayrjbp4nf8rez.streamlit.app)


# 🎬 Movie Recommendation System

A machine learning-based movie recommendation system that suggests similar movies using **content-based filtering** and **cosine similarity** on movie metadata.

---

## 🚀 Features

* 🎯 Recommend movies based on similarity
* 🔍 Search movies by title
* 🧠 Content-based filtering using NLP techniques
* 📊 Cosine similarity for accurate recommendations
* 🎥 Uses movie metadata (genres, keywords, cast, etc.)

---

## ❓ Why This Project?

With thousands of movies available, users often struggle to find relevant content.
This project demonstrates how **machine learning and NLP** can be used to build intelligent systems that provide **personalized recommendations** without relying on user history.

---

## 🧠 How It Works

1. **Data Preprocessing**

   * Clean and combine features like genres, keywords, cast
   * Convert text into usable format

2. **Feature Extraction**

   * Apply vectorization (e.g., CountVectorizer / TF-IDF)

3. **Similarity Computation**

   * Use **cosine similarity** to measure similarity between movies

4. **Recommendation**

   * Given a movie, return top similar movies

---

## 🧱 System Architecture

Movie Dataset → Preprocessing → Vectorization → Cosine Similarity → Recommendation Output

---

## 🛠 Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* NLP techniques
* (Optional: Streamlit / Flask if UI exists)

---

## 📊 Example

Input:

```text
Batman
```

Output:

```text
The Dark Knight
Batman Begins
The Dark Knight Rises
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Ayushs135/movie_recommendation_system.git
cd movie_recommendation_system
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Project

```bash
python app.py
```

(or Jupyter Notebook if used)

---

## 📁 Project Structure

```
movie_recommendation_system/
 ├── data/
 ├── notebooks/
 ├── app.py
 ├── model/
 ├── README.md
```

---

## 📊 Insights

* Content-based filtering works well without user data
* Cosine similarity effectively captures semantic similarity between movies
* Model performance depends on quality of metadata

---

## ⚠️ Limitations

* Does not consider user preferences (no collaborative filtering)
* Limited to available dataset features
* Recommendations may lack diversity

---

## 📈 Future Improvements

* 🔄 Add collaborative filtering
* 🌐 Build web app (Streamlit / React)
* 🎯 Hybrid recommendation system
* ☁️ Deploy on cloud

---

⭐ If you like this project, give it a star!

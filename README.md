🧠 Emotion Detection System

Sentiment Analysis using TF-IDF and Support Vector Machine (SVM)

A Machine Learning-based Emotion Detection System that analyzes textual input and predicts the underlying emotion using TF-IDF vectorization and Support Vector Machine (SVM).

The project includes an interactive web application built with Streamlit, allowing users to enter text and receive real-time emotion predictions.

---

🚀 Project Overview

Understanding emotions from text is an important application of Natural Language Processing (NLP).

This project uses machine learning techniques to classify text into six different emotional categories.

Supported Emotions:

- 😊 Joy
- 😢 Sadness
- 😡 Anger
- ❤️ Love
- 😨 Fear
- 😲 Surprise

---

🖥️ Application Preview

Home Interface

"Application Home" (screenshots/home.png)

Emotion Prediction

"Emotion Prediction" (screenshots/joy_prediction.png)

---

🛠️ Technologies & Libraries

Technology| Purpose
Python| Core programming language
Pandas| Data manipulation
NumPy| Numerical operations
Scikit-learn| Machine Learning
TF-IDF| Text feature extraction
SVM| Emotion classification
Joblib| Model serialization
Streamlit| Interactive web interface

---

⚙️ Machine Learning Workflow

The project follows a standard NLP machine learning pipeline:

1. Data Loading: Load and inspect the emotion dataset.
2. Text Preprocessing: Prepare textual data for feature extraction.
3. Label Encoding: Convert emotion labels into numerical representations.
4. Train-Test Split: Divide the dataset into training and testing sets.
5. Feature Extraction: Apply TF-IDF vectorization.
6. Model Training: Train a Support Vector Machine classifier.
7. Evaluation: Evaluate model performance on unseen test data.
8. Deployment: Integrate the trained model into a Streamlit application.

---

📊 Model Performance

Metric| Result
Algorithm| Support Vector Machine (SVM)
Feature Extraction| TF-IDF
Number of Classes| 6
Reported Accuracy| 89.2%

Accuracy represents the reported evaluation result from the development notebook. Actual performance may vary depending on the evaluation setup.

---

📂 Project Structure

Sentiment-Analysis-using-TF-IDF-SVM/
│
├── app.py
├── emotion_model.pkl
├── tfidf_vectorizer.pkl
├── emotion_mapping.pkl
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── home.png
    ├── joy_prediction.png
    └── anger_prediction.png

---

💻 Installation & Setup

1. Clone the Repository

git clone https://github.com/krishna-nayak56/Sentiment-Analysis-using-TF-IDF-SVM.git

2. Navigate to the Project

cd Sentiment-Analysis-using-TF-IDF-SVM

3. Create a Virtual Environment (Recommended)

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

4. Install Dependencies

pip install -r requirements.txt

5. Run the Application

python -m streamlit run app.py

The application will open in your browser.

---

🔍 How It Works

The application accepts raw textual input from the user.

- The trained TF-IDF vectorizer converts text into numerical features.
- The trained SVM classifier predicts the emotion.
- The emotion mapping converts the predicted numerical label into its corresponding emotion.
- Streamlit displays the prediction through an interactive interface.

The application reuses the original trained model and vectorizer without retraining during inference.

---

🎯 Project Objectives

- Understand practical NLP workflows.
- Implement text feature extraction using TF-IDF.
- Apply Support Vector Machine for multi-class classification.
- Understand model serialization and deployment.
- Build an interactive ML application using Streamlit.

---

🔮 Future Improvements

- Experiment with advanced NLP architectures.
- Explore Word2Vec and contextual embeddings.
- Implement Transformer-based emotion classification.
- Improve model generalization and evaluation.
- Add confidence scores and probability visualizations.
- Deploy the application publicly.

---

👨‍💻 Author

Krishna Nayak

B.Tech — Artificial Intelligence & Machine Learning

- GitHub: "@krishna-nayak56" (https://github.com/krishna-nayak56)

---

⭐ Support

If you find this project interesting, consider giving the repository a star!

Built with Python, Machine Learning and NLP.

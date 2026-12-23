import streamlit as st
import joblib
import os

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Emotion Detector",
    page_icon="🧠",
    layout="centered"
)

# --------------------------------
# LOAD MODEL FILES
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@st.cache_resource
def load_models():

    model = joblib.load(
        os.path.join(BASE_DIR, "emotion_model.pkl")
    )

    tfidf = joblib.load(
        os.path.join(BASE_DIR, "tfidf_vectorizer.pkl")
    )

    emotion_mapping = joblib.load(
        os.path.join(BASE_DIR, "emotion_mapping.pkl")
    )

    return model, tfidf, emotion_mapping


try:
    model, tfidf, emotion_mapping = load_models()
    model_loaded = True

except Exception as e:
    model_loaded = False
    st.error(f"Model loading failed: {e}")


# --------------------------------
# EMOTION INFORMATION
# --------------------------------

emotion_emojis = {
    "sadness": "😢",
    "anger": "😡",
    "love": "❤️",
    "surprise": "😲",
    "fear": "😨",
    "joy": "😊"
}


# --------------------------------
# USER INTERFACE
# --------------------------------

st.title("🧠 Emotion Detection System")

st.write(
    "Discover the emotion behind your words "
    "using Machine Learning."
)

st.divider()

st.subheader("Enter Your Text")

user_input = st.text_area(
    "Write something:",
    placeholder="Example: I am feeling very happy today!",
    height=150
)

# --------------------------------
# PREDICTION
# --------------------------------

if st.button("Analyze Emotion", use_container_width=True):

    if not model_loaded:
        st.error("Model is not loaded. Check your model files.")

    elif not user_input.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            # Transform input using trained TF-IDF
            input_tfidf = tfidf.transform([user_input])

            # Predict emotion
            prediction = model.predict(input_tfidf)[0]

            # Convert numerical label to emotion
            emotion = emotion_mapping[prediction]

            emoji = emotion_emojis.get(
                str(emotion).lower(), "🧠"
            )

            st.divider()

            st.subheader("Prediction Result")

            st.success(
                f"{emoji} Predicted Emotion: {str(emotion).upper()}"
            )

            st.write("**Your input:**")
            st.write(user_input)

        except Exception as e:
            st.error(f"Prediction failed: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Built using Python | TF-IDF | Support Vector Machine | Streamlit"
)
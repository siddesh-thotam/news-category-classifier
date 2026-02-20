import joblib
from preprocess import clean_text

# Load model
model = joblib.load("../models/news_model.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")

# Label mapping
label_map = {
    1: "World",
    2: "Sports",
    3: "Business",
    4: "Sci/Tech"
}

def predict_news(text):
    text = clean_text(text)
    text_tfidf = vectorizer.transform([text])
    prediction = model.predict(text_tfidf)[0]
    return label_map[prediction]

if __name__ == "__main__":
    while True:
        user_input = input("\nEnter news text (or type 'exit'): ")
        
        if user_input.lower() == "exit":
            break
        
        category = predict_news(user_input)
        print("Predicted Category:", category)

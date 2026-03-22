import pickle
import gradio as gr

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_news(text):
    if len(text.split()) < 20:
        return "⚠️ Enter at least 20 words"

    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]

    return "📰 Real News" if pred == 1 else "🚨 Fake News"

demo = gr.Interface(
    fn=predict_news,
    inputs=gr.Textbox(lines=6, placeholder="Paste news here..."),
    outputs="text",
    title="🧠 Fake News Detector"
)

demo.launch()
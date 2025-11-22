from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0
import random

INTENTS = ["confirm", "document_upload", "ask_help", "opt_out", "upi_query", "unknown"]

def analyze_text(text: str):
    try:
        lang = detect(text) if text.strip() else "en"
    except:
        lang = "en"
    text_low = text.lower()
    if any(x in text_low for x in ["yes", "done", "ho", "haudu", "haa"]):
        intent = "confirm"
    elif "upi" in text_low or "payment" in text_low:
        intent = "upi_query"
    elif "help" in text_low or "sahay" in text_low:
        intent = "ask_help"
    elif any(x in text_low for x in ["stop", "unsubscribe", "opt out"]):
        intent = "opt_out"
    elif "doc" in text_low or "document" in text_low or "photo" in text_low:
        intent = "document_upload"
    else:
        intent = "unknown"
    sentiment = "neutral" if intent != "opt_out" else "negative"
    confidence = round(random.uniform(0.6, 0.99),2)
    return {"language": lang, "intent": intent, "sentiment": sentiment, "confidence": confidence}

def generate_reply(intent: str, language: str = "en", variables: dict = {}):
    if intent == "confirm":
        text = "Thanks! Your response is recorded."
    elif intent == "document_upload":
        text = "Please upload the document as a photo or pdf."
    elif intent == "upi_query":
        text = "To pay, use our UPI ID: gharpey@bank. Confirm once paid."
    elif intent == "ask_help":
        text = "A GharPey agent will contact you shortly."
    elif intent == "opt_out":
        text = "You have been unsubscribed. We're sorry to see you go."
    else:
        text = "I didn't understand. Please reply with YES if done or type HELP."
    return {"reply_text": text, "language": language}

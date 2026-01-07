import json

# Load QA data
with open('qa.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

keyword_map = {
    "hello": ["hello", "hi", "hey"],
    "hours": ["hours", "office hours", "working hours"],
    "location": ["location", "address", "where are you"],
    "contact": ["contact", "contact info", "how do I reach you"],
    "services": ["services", "what services", "offer"],
    "support": ["support", "help", "technical support"]
}

def get_answer(user_input, lang='en'):
    fallback_messages = {
        "en": "Sorry, I didn't understand that. Please try asking differently.",
        "es": "Lo siento, no entendí eso. Por favor, intenta preguntar de otra manera.",
        "fr": "Désolé, je n'ai pas compris. Veuillez réessayer avec une autre formulation."
    }

    user_input = user_input.lower()
    for key, keywords in keyword_map.items():
        if any(k in user_input for k in keywords):
            return data[lang].get(key, fallback_messages.get(lang))

    return fallback_messages.get(lang)



import nltk
from nltk.chat.util import Chat, reflections

# Download NLTK data (first run only)
nltk.download('punkt')

pairs = [
    [
        r"hi|hello|hey",
        ["Hello! How can I help you today?"]
    ],
    [
        r"what is your name ?",
        ["I am an AI Chatbot built using NLTK."]
    ],
    [
        r"how are you ?",
        ["I am doing well. Thank you!"]
    ],
    [
        r"what can you do ?",
        ["I can answer basic questions and chat with you."]
    ],
    [
        r"bye",
        ["Goodbye! Have a nice day."]
    ],
    [
        r"(.*)",
        ["Sorry, I don't understand that yet."]
    ]
]

chatbot = Chat(pairs, reflections)

print("AI Chatbot Started (type 'bye' to exit)")

chatbot.converse()

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

def build_and_train_bot(db_uri="sqlite:///botdb.sqlite3"):
    bot = ChatBot(
        "CourseQA",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri=db_uri,
        logic_adapters=[
            {"import_path": "chatterbot.logic.BestMatch",
             "default_response": "I’m not sure about that yet. Could you rephrase?",
             "maximum_similarity_threshold": 0.90},
            {"import_path": "chatterbot.logic.MathematicalEvaluation"},
            {"import_path": "chatterbot.logic.TimeLogicAdapter"},
        ],
        read_only=False,
    )

    lines = [
        "hi","Hello! How can I help you today?",
        "hello","Hi! What can I do for you?",
        "hey","Hey! Need anything?",
        "good morning","Good morning! How are you doing?",
        "good afternoon","Good afternoon! How can I assist?",
        "good evening","Good evening! What’s up?",
        "how are you","I am doing very well, thank you for asking.",
        "I am good","Glad to hear that!",
        "thank you","You’re welcome.",
        "thanks","Happy to help.",
        "bye","Goodbye!",
        "What course is this?","This is MSCS-633: Advanced Artificial Intelligence.",
        "What are you?","I am a simple Q&A chatbot built with Django and ChatterBot.",
        "Who built you?","I was created by a student as part of a hands-on assignment.",
        "What can you do?","I can respond to greetings, simple math, time, and basic Q&A.",
        "Do you like hats?","I do not wear hats, but I like your curiosity!",
        "Good morning! How are you doing?","I am doing very well, thank you for asking.",
        "You're welcome.","Do you like hats?",
    ]
    ListTrainer(bot).train(lines)
    return bot

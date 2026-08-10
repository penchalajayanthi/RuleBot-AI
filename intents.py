"""
====================================================
RuleBot AI
Knowledge Base (Intents)

Each intent contains:
1. patterns  -> possible user inputs
2. responses -> RuleBot's possible replies
====================================================
"""

INTENTS = {

    # =================================================
    # GREETING
    # =================================================
    "greeting": {
        "patterns": [
            "hello",
            "hi",
            "hey",
            "good morning",
            "good afternoon",
            "good evening",
            "how are you"
        ],
        "responses": [
            "Hello! 👋",
            "Hi there! 😊",
            "Nice to meet you.",
            "Hey! How can I help you today?",
            "Greetings!"
        ]
    },

    # =================================================
    # GOODBYE
    # =================================================
    "goodbye": {
        "patterns": [
            "bye",
            "goodbye",
            "see you",
            "exit",
            "quit"
        ],
        "responses": [
            "Goodbye! 👋",
            "See you soon!",
            "Take care!",
            "Have a wonderful day!"
        ]
    },

    # =================================================
    # THANKS
    # =================================================
    "thanks": {
        "patterns": [
            "thanks",
            "thank you",
            "thankyou",
            "appreciate"
        ],
        "responses": [
            "You're welcome 😊",
            "Happy to help!",
            "Anytime!",
            "My pleasure."
        ]
    },

    # =================================================
    # PYTHON
    # =================================================
    "python": {
        "patterns": [
            "python",
            "python language",
            "python programming",
            "tell me about python",
            "what is python"
        ],
        "responses": [
            "Python is a simple and powerful programming language widely used in AI, Machine Learning, Web Development, Automation, and Data Science.",
            "Python is a high-level, interpreted programming language known for its simple syntax and readability."
        ]
    },

    # =================================================
    # PYTHON KEYWORDS
    # =================================================
    "python_keywords": {
        "patterns": [
            "python keywords",
            "what are python keywords",
            "keywords in python",
            "python reserved words",
            "reserved words in python",
            "list python keywords"
        ],
        "responses": [
            "Python keywords are reserved words with special meanings. Examples include if, else, elif, for, while, def, class, import, try, except, True, False, and None.",
            "Python keywords define the structure and behavior of a program. Examples include if, else, for, while, def, class, import, and return."
        ]
    },

    # =================================================
    # PYTHON DATA TYPES
    # =================================================
    "python_data_types": {
        "patterns": [
            "python data types",
            "what are python data types",
            "types in python",
            "data types in python",
            "python types",
            "python datatype"
        ],
        "responses": [
            "Common Python data types include int, float, str, bool, list, tuple, set, dictionary, and NoneType.",
            "Python provides built-in data types such as integers, floating-point numbers, strings, booleans, lists, tuples, sets, and dictionaries."
        ]
    },

    # =================================================
    # WHY PYTHON
    # =================================================
    "why_python": {
        "patterns": [
            "why python",
            "why use python",
            "why is python popular",
            "advantages of python",
            "why learn python",
            "why should i learn python",
            "why python is popular"
        ],
        "responses": [
            "Python is popular because it has simple syntax, a large ecosystem of libraries, and is widely used in AI, Machine Learning, Data Science, Web Development, and Automation.",
            "Python is beginner-friendly, powerful, and versatile, making it useful for both learning and professional software development."
        ]
    },

    # =================================================
    # WHO INVENTED PYTHON
    # =================================================
    "who_invented_python": {
        "patterns": [
            "who invented python",
            "who created python",
            "who developed python",
            "creator of python",
            "when was python created",
            "who made python",
            "who is the creator of python"
        ],
        "responses": [
            "Python was created by Guido van Rossum. Development began in the late 1980s, and Python was first released publicly in 1991.",
            "Guido van Rossum created Python with the goal of making programming easier and more readable."
        ]
    },

    # =================================================
    # PYTHON USES
    # =================================================
    "python_uses": {
        "patterns": [
            "what is python used for",
            "uses of python",
            "where is python used",
            "python applications",
            "python use",
            "applications of python"
        ],
        "responses": [
            "Python is used for Artificial Intelligence, Machine Learning, Data Science, Web Development, Automation, scripting, cybersecurity, and scientific computing."
        ]
    },

    # =================================================
    # PYTHON FEATURES
    # =================================================
    "python_features": {
        "patterns": [
            "python features",
            "features of python",
            "advantages of python",
            "python characteristics"
        ],
        "responses": [
            "Python features include simple syntax, readability, dynamic typing, object-oriented programming, a large standard library, and a huge ecosystem of third-party packages."
        ]
    },

    # =================================================
    # ARTIFICIAL INTELLIGENCE
    # =================================================
    "ai": {
        "patterns": [
            "artificial intelligence",
            "what is artificial intelligence",
            "what is ai",
            "define ai",
            "ai meaning"
        ],
        "responses": [
            "Artificial Intelligence enables computers to perform tasks that normally require human intelligence, such as learning, reasoning, problem-solving, and understanding language."
        ]
    },

    # =================================================
    # WHY AI
    # =================================================
    "why_ai": {
        "patterns": [
            "why ai",
            "why artificial intelligence",
            "why do we need ai",
            "importance of ai",
            "benefits of ai",
            "uses of ai",
            "why is ai important"
        ],
        "responses": [
            "AI helps computers perform tasks such as learning, reasoning, recognizing patterns, understanding language, and making predictions.",
            "Artificial Intelligence is useful because it can automate repetitive tasks, analyze large amounts of data, assist decision-making, and solve complex problems."
        ]
    },

    # =================================================
    # MACHINE LEARNING
    # =================================================
    "machine_learning": {
        "patterns": [
            "what is machine learning",
            "machine learning",
            "what is ml",
            "define machine learning",
            "machine learning meaning"
        ],
        "responses": [
            "Machine Learning is a branch of AI where computers learn patterns from data and use those patterns to make predictions or decisions.",
            "Machine Learning allows systems to improve their performance by learning from examples and data instead of being explicitly programmed for every situation."
        ]
    },

    # =================================================
    # DEEP LEARNING
    # =================================================
    "deep_learning": {
        "patterns": [
            "what is deep learning",
            "deep learning",
            "what is dl",
            "deep learning meaning"
        ],
        "responses": [
            "Deep Learning is a type of Machine Learning that uses neural networks with multiple layers to learn complex patterns from data."
        ]
    },

    # =================================================
    # AI VS ML
    # =================================================
    "difference_ai_ml": {
        "patterns": [
            "difference between ai and ml",
            "ai vs ml",
            "difference between artificial intelligence and machine learning",
            "ai and machine learning difference"
        ],
        "responses": [
            "AI is the broader concept of machines performing tasks that require intelligence. Machine Learning is a subset of AI that allows systems to learn patterns from data."
        ]
    },

    # =================================================
    # ML VS DL
    # =================================================
    "difference_ml_dl": {
        "patterns": [
            "difference between ml and dl",
            "ml vs dl",
            "difference between machine learning and deep learning",
            "machine learning and deep learning difference"
        ],
        "responses": [
            "Machine Learning includes many algorithms for learning from data, while Deep Learning is a subset of Machine Learning that uses multi-layer neural networks."
        ]
    },

    # =================================================
    # CHATBOT
    # =================================================
    "chatbot": {
        "patterns": [
            "what is a chatbot",
            "what is chatbot",
            "chatbot meaning",
            "how does a chatbot work",
            "how chatbot works"
        ],
        "responses": [
            "A chatbot is a software application designed to communicate with users through text or voice. Chatbots can use rules, machine learning, or large language models.",
            "A chatbot receives user input, processes it, determines an appropriate response, and sends that response back to the user."
        ]
    },

    # =================================================
    # RULE BASED AI
    # =================================================
    "rule_based_ai": {
        "patterns": [
            "what is rule based ai",
            "rule based artificial intelligence",
            "what is rule based chatbot",
            "how does rule based chatbot work",
            "rule based chatbot"
        ],
        "responses": [
            "A rule-based chatbot uses predefined rules, patterns, and keywords to determine how it should respond to a user's message.",
            "My responses are based on predefined intents and keyword matching. I don't train myself or use a machine learning model."
        ]
    },

    # =================================================
    # PROGRAMMING
    # =================================================
    "programming": {
        "patterns": [
            "what is programming",
            "programming meaning",
            "what is coding",
            "what is coding used for",
            "why programming"
        ],
        "responses": [
            "Programming is the process of writing instructions that tell a computer how to perform tasks.",
            "Coding allows us to create software, websites, applications, games, automation tools, and AI systems."
        ]
    },

    # =================================================
    # CREATOR
    # =================================================
    "creator": {
        "patterns": [
            "who created you",
            "who made you",
            "developer",
            "creator",
            "who developed you"
        ],
        "responses": [
            "I was created using Python as a Rule-Based AI chatbot."
        ]
    },

    # =================================================
    # CHATBOT NAME
    # =================================================
    "name": {
        "patterns": [
            "your name",
            "what is your name",
            "who are you"
        ],
        "responses": [
            "I'm RuleBot AI 🤖",
            "My name is RuleBot AI. I'm a rule-based chatbot built using Python."
        ]
    },

    # =================================================
    # HELP
    # =================================================
    "help": {
        "patterns": [
            "help",
            "commands",
            "what can you do",
            "show commands"
        ],
        "responses": [
            """I can help with:

• Greetings
• Artificial Intelligence
• Python
• Python Keywords
• Python Data Types
• Machine Learning
• Deep Learning
• Date and Time
• Calculator
• Jokes
• Quotes
• Your Name
• GitHub
• Programming
• Internship Questions

Type your question and I'll try to help!"""
        ]
    },

    # =================================================
    # JOKES
    # =================================================
    "joke": {
        "patterns": [
            "joke",
            "tell me a joke",
            "funny",
            "make me laugh"
        ],
        "responses": [
            "Why do programmers love dark mode? Because light attracts bugs! 😂",
            "Debugging: Removing the needles from the haystack. 😄",
            "Why did Python go to school? To improve its class! 😂"
        ]
    },

    # =================================================
    # QUOTES / MOTIVATION
    # =================================================
    "quote": {
        "patterns": [
            "quote",
            "motivate me",
            "motivation",
            "inspire me",
            "give me motivation"
        ],
        "responses": [
            "Success is the sum of small efforts repeated every day.",
            "Believe you can and you're halfway there.",
            "Dream big. Start small. Keep going."
        ]
    },

    # =================================================
    # INTERNSHIP
    # =================================================
    "internship": {
        "patterns": [
            "what is an internship",
            "why internship",
            "internship meaning",
            "benefits of internship"
        ],
        "responses": [
            "An internship provides practical experience and helps students or graduates apply their technical knowledge to real-world projects."
        ]
    },

    # =================================================
    # GITHUB
    # =================================================
    "github": {
        "patterns": [
            "what is github",
            "github",
            "why github",
            "what is github used for"
        ],
        "responses": [
            "GitHub is a platform for hosting and collaborating on software projects using Git version control."
        ]
    }
}

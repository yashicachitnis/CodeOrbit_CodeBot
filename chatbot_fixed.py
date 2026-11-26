
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import random
import ast
import operator
import threading
from datetime import datetime, date

# Optional microphone support:
# py -m pip install SpeechRecognition pyaudio
try:
    import speech_recognition as sr
    VOICE_AVAILABLE = True
except ImportError:
    sr = None
    VOICE_AVAILABLE = False


# =========================================================
# CODEBOT - MODERN DESKTOP ASSISTANT
# =========================================================

DB_FILE = "codebot_history.db"



THEMES = {
    "Blush Blossom": {
        "bg": "#30252D",
        "panel": "#3D303A",
        "soft": "#493844",
        "text": "#F5EAF0",
        "muted": "#C0AAB7",
        "accent": "#D58AAE",
        "user": "#654258",
        "bot": "#493844",
        "border": "#594252"
    },

    "Sage Garden": {
        "bg": "#222E28",
        "panel": "#2D3B33",
        "soft": "#394A40",
        "text": "#EAF2EC",
        "muted": "#A9BBAE",
        "accent": "#91B99C",
        "user": "#405D49",
        "bot": "#35473B",
        "border": "#4B6251"
    },

    "Vanilla Latte": {
        "bg": "#332C26",
        "panel": "#40372F",
        "soft": "#504438",
        "text": "#F5EDE2",
        "muted": "#C4B29E",
        "accent": "#D0A779",
        "user": "#66503C",
        "bot": "#4A4036",
        "border": "#625342"
    },

    "Ocean Breeze": {
        "bg": "#202D38",
        "panel": "#2B3B48",
        "soft": "#354B5A",
        "text": "#EAF3F8",
        "muted": "#A9BFCE",
        "accent": "#79B8D4",
        "user": "#38576B",
        "bot": "#304451",
        "border": "#456072"
    },

    "Vintage Journal": {
        "bg": "#302B27",
        "panel": "#3E3730",
        "soft": "#4B4238",
        "text": "#F2EBDD",
        "muted": "#C0B29A",
        "accent": "#C4A16E",
        "user": "#62503B",
        "bot": "#494036",
        "border": "#625542"
    },

    "Midnight Mode": {
        "bg": "#191B26",
        "panel": "#242735",
        "soft": "#303448",
        "text": "#F0F0FA",
        "muted": "#A6A9C0",
        "accent": "#A99AE8",
        "user": "#484064",
        "bot": "#303448",
        "border": "#41445D"
    }
}


# =========================================================
# RULE-BASED KNOWLEDGE BASE
# =========================================================

KNOWLEDGE = {
    "python": (
        "Python is a beginner-friendly, high-level programming language. "
        "It is used in automation, web development, data science and AI.\n\n"
        "Important concepts:\n"
        "• Variables and data types\n"
        "• Conditions and loops\n"
        "• Functions\n"
        "• Lists, tuples and dictionaries\n"
        "• Object-oriented programming\n"
        "• Exception handling\n\n"
        "Example:\n"
        "name = 'CodeBot'\n"
        "print('Hello', name)"
    ),
    "java": (
        "Java is an object-oriented programming language. "
        "It runs on the Java Virtual Machine (JVM).\n\n"
        "Important concepts:\n"
        "• Variables and data types\n"
        "• Classes and objects\n"
        "• Methods\n"
        "• Inheritance\n"
        "• Polymorphism\n"
        "• Exception handling"
    ),
    "javascript": (
        "JavaScript is a programming language used to make websites interactive.\n\n"
        "Learn these concepts:\n"
        "• Variables: let, const and var\n"
        "• Functions and arrow functions\n"
        "• Arrays and objects\n"
        "• DOM manipulation\n"
        "• Events\n"
        "• Asynchronous JavaScript"
    ),
    "html": (
        "HTML stands for HyperText Markup Language. "
        "It provides the structure of a webpage.\n\n"
        "Common HTML elements:\n"
        "• Headings: h1 to h6\n"
        "• Paragraph: p\n"
        "• Links: a\n"
        "• Images: img\n"
        "• Lists: ul and ol\n"
        "• Forms: form, input and button"
    ),
    "css": (
        "CSS stands for Cascading Style Sheets. "
        "It controls the appearance of a webpage.\n\n"
        "Important topics:\n"
        "• Colors and typography\n"
        "• Margin and padding\n"
        "• Flexbox\n"
        "• CSS Grid\n"
        "• Animations\n"
        "• Responsive design"
    ),
    "sql": (
        "SQL stands for Structured Query Language. "
        "It is used to manage relational databases.\n\n"
        "Common commands:\n"
        "• SELECT - retrieve data\n"
        "• INSERT - add records\n"
        "• UPDATE - modify records\n"
        "• DELETE - remove records\n"
        "• CREATE - create database objects\n"
        "• JOIN - combine tables"
    ),
    "c": (
        "C is a procedural programming language. "
        "It is commonly used for system programming.\n\n"
        "Learn variables, operators, conditions, loops, arrays, "
        "functions, pointers and structures."
    ),
    "web": (
        "Web development is the process of creating websites and web applications.\n\n"
        "Frontend: The part users see and interact with.\n"
        "Backend: Server-side logic and processing.\n"
        "Database: Stores application information.\n\n"
        "Beginner roadmap:\n"
        "HTML → CSS → JavaScript → Backend → Database → Projects."
    ),
    "ai": (
        "Artificial Intelligence (AI) enables computers to perform tasks "
        "that normally require human intelligence.\n\n"
        "Related fields:\n"
        "• Machine Learning\n"
        "• Deep Learning\n"
        "• Natural Language Processing\n"
        "• Computer Vision\n"
        "• Robotics"
    ),
    "git": (
        "Git is a version-control system used to track changes in code.\n\n"
        "Useful commands:\n"
        "git init\n"
        "git status\n"
        "git add .\n"
        "git commit -m 'message'\n"
        "git push\n"
        "git pull\n\n"
        "GitHub is an online platform for hosting and collaborating on Git repositories."
    ),
    "computer": (
        "A computer accepts input, processes information, stores data "
        "and produces output.\n\n"
        "CPU: Processes instructions.\n"
        "RAM: Temporary working memory.\n"
        "ROM: Stores permanent instructions.\n"
        "Operating System: Manages hardware and software."
    ),
    "cybersecurity": (
        "Cybersecurity protects computers, networks and information "
        "from digital attacks.\n\n"
        "Good security practices:\n"
        "• Use strong, unique passwords.\n"
        "• Enable two-factor authentication.\n"
        "• Avoid suspicious links.\n"
        "• Update software regularly.\n"
        "• Keep backups of important data."
    ),
    "data": (
        "Data Science combines programming, mathematics and statistics "
        "to understand information and discover patterns.\n\n"
        "Popular Python tools:\n"
        "• NumPy\n"
        "• pandas\n"
        "• Matplotlib\n"
        "• scikit-learn"
    ),
    "api": (
        "API stands for Application Programming Interface. "
        "It allows different software applications to communicate.\n\n"
        "Common REST API methods:\n"
        "• GET - retrieve information\n"
        "• POST - create information\n"
        "• PUT - update information\n"
        "• DELETE - remove information\n\n"
        "JSON is commonly used to exchange API data."
    ),
    "career": (
        "A practical IT career preparation roadmap:\n\n"
        "1. Learn programming fundamentals.\n"
        "2. Practise problem-solving.\n"
        "3. Build real projects.\n"
        "4. Learn Git and GitHub.\n"
        "5. Create a strong resume.\n"
        "6. Prepare for interviews.\n"
        "7. Apply for internships and entry-level roles."
    ),
    "education": (
        "Effective learning tips:\n\n"
        "• Break large topics into smaller lessons.\n"
        "• Practise after learning a concept.\n"
        "• Make short revision notes.\n"
        "• Build small projects.\n"
        "• Test yourself regularly.\n"
        "• Review difficult topics consistently."
    ),
    "health": (
        "For general everyday wellness, try to maintain a balanced routine:\n\n"
        "• Drink enough water.\n"
        "• Take regular breaks.\n"
        "• Stay physically active.\n"
        "• Maintain a consistent sleep schedule.\n"
        "• Eat balanced meals.\n\n"
        "For personal medical concerns, consult a qualified healthcare professional."
    ),
    "travel": (
        "A simple travel-planning checklist:\n\n"
        "• Decide your destination and dates.\n"
        "• Set a budget.\n"
        "• Check transport and accommodation.\n"
        "• Prepare important documents.\n"
        "• Pack essentials.\n"
        "• Keep emergency contacts available."
    )
}


# =========================================================
# SAFE CALCULATOR
# =========================================================

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def calculate(expression):

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        if isinstance(node, ast.BinOp):
            if type(node.op) in OPERATORS:
                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 8:
                    raise ValueError("Power too large")

                return OPERATORS[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp):
            if type(node.op) in OPERATORS:
                return OPERATORS[type(node.op)](
                    evaluate(node.operand)
                )

        raise ValueError("Invalid calculation")

    return evaluate(ast.parse(expression, mode="eval"))


# =========================================================
# CHATBOT ENGINE - RULE MATCHING
# =========================================================


def get_response(user_input):

    text = user_input.lower().strip()

    if not text:
        return "Please type a message so I can help you."

    # CASUAL GREETINGS

    if text in ["hi", "hii", "hiii", "hello", "hey", "heyy"]:
        return random.choice([
            "Heyyy! 👋 Welcome back! How can I help you today?",
            "Hello there! 😊 What's on your mind?",
            "Hii! 💜 Nice to see you. What shall we talk about?",
            "Hey! Ready to chat, learn or explore something new?"
        ])

    if text in ["good morning", "morning", "gm"]:
        return "Good morning! ☀️ Hope your day starts with a smile!"

    if text in ["good afternoon"]:
        return "Good afternoon! 😊 How is your day going?"

    if text in ["good evening"]:
        return "Good evening! 🌙 What can I help you with today?"

    if text in ["good night", "gn"]:
        return "Good night! 🌙 Sweet dreams and take care!"

    # PERSONALITY QUESTIONS

    if text in ["who are you", "what are you"]:
        return (
            "I'm CodeBot! 🤖 Your friendly Python-based chatbot. "
            "I'm here to help you learn programming, explore technology "
            "and have casual conversations."
        )

    if any(x in text for x in [
        "who made you", "who created you",
        "who is your creator", "who developed you"
    ]):
        return (
            "I was created by Yashica as a Python chatbot project! 💜 "
            "I'm built using Python, Tkinter and a rule-based response system."
        )

    if text in ["what is your name", "your name", "tell me your name"]:
        return "My name is CodeBot! 🤖 Your friendly coding companion."

    if any(x in text for x in [
        "are you human", "are you a robot", "are you real"
    ]):
        return (
            "I'm a chatbot, not a human! 😄 "
            "But I can chat with you and help answer your questions."
        )

    if "how are you" in text:
        return random.choice([
            "I'm doing great! 💜 Thanks for asking. How about you?",
            "I'm fantastic and ready to help! 😊",
            "All systems running smoothly! 🤖 How are you?"
        ])

    if text in ["what are you doing", "whats up", "what's up"]:
        return "Just hanging out here, waiting for your next question! 😄"

    # FRIENDLY CONVERSATION

    if text in ["thank you", "thanks", "thx", "thank u"]:
        return random.choice([
            "You're most welcome! 💜",
            "Anytime! Happy to help. 😊",
            "My pleasure! That's what I'm here for!"
        ])

    if text in ["sorry", "i am sorry", "my bad"]:
        return "No worries at all! 😊 It's completely okay."

    if text in ["nice to meet you", "glad to meet you"]:
        return "Nice to meet you too! 💜 Let's have a great conversation."

    if text in ["i am bored", "im bored", "bored"]:
        return (
            "Oh no! Let's fix that! 😄 We can talk about technology, "
            "play a little quiz, or explore something interesting."
        )

    if text in ["tell me a joke", "joke", "make me laugh"]:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
            "Why did the computer go to the doctor? Because it caught a virus! 🤣",
            "Why was the JavaScript developer sad? Because he didn't Node how to Express himself! 😄"
        ])

    if text in ["i love you", "love you"]:
        return "Aww! That's so sweet! 💜 I'm always here to help and chat!"

    # GOODBYE

    if text in ["bye", "goodbye", "see you", "see you later", "exit"]:
        return "Goodbye! 👋 It was lovely chatting with you. Have a wonderful day!"

    

    if text in ["help", "menu", "topics", "options"]:
        return (
            "Here are the topics I can help with:\n\n"
            "TECHNOLOGY\n"
            "• Python, Java, JavaScript and C\n"
            "• HTML, CSS and Web Development\n"
            "• AI, APIs and Data Science\n"
            "• Git and Cybersecurity\n\n"
            "EVERYDAY TOPICS\n"
            "• Education and study tips\n"
            "• General computer knowledge\n"
            "• Career and internships\n"
            "• General conversation\n\n"
            "UTILITIES\n"
            "• Date and time\n"
            "• Calculator\n\n"
            "Try: Explain Python, What is HTML?, or calculate 25 * 4"
        )

    if "date" in text or "today" in text:
        return "Today's date is " + date.today().strftime("%A, %d %B %Y") + "."

    if "time" in text:
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    if text.startswith("calculate ") or text.startswith("solve "):
        expression = text.split(" ", 1)[1]
        try:
            return f"The answer is {calculate(expression)}."
        except Exception:
            return "Please enter a valid calculation, for example: calculate 25 * 4"

    if any(x in text for x in ["bye", "goodbye", "see you", "exit"]):
        return "Goodbye! It was lovely chatting with you. Have a great day!"

    # Topic matching rules
    rules = [
        (["python", "variable", "loop", "function"], "python"),
        (["javascript", " js "], "javascript"),
        (["java"], "java"),
        (["html"], "html"),
        (["css", "stylesheet"], "css"),
        (["sql", "database", "dbms"], "sql"),
        (["c programming", " c language"], "c"),
        (["web development", "frontend", "backend", "website"], "web"),
        (["artificial intelligence", "machine learning", "deep learning", " ai "], "ai"),
        (["git", "github", "repository"], "git"),
        (["computer", "cpu", "ram", "operating system"], "computer"),
        (["cybersecurity", "phishing", "malware"], "cybersecurity"),
        (["data science", "pandas", "numpy"], "data"),
        (["api"], "api"),
        (["career", "internship", "resume", "job preparation"], "career"),
        (["study tips", "education", "learning tips", "exam preparation"], "education"),
        (["healthy routine", "wellness", "health tips"], "health"),
        (["travel", "trip planning", "packing"], "travel")
    ]

    padded = " " + text + " "

    for keywords, topic in rules:
        if any(keyword in padded for keyword in keywords):
            return KNOWLEDGE[topic]

    # Casual conversation rules
    if "joke" in text:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the computer go to the doctor? It had a virus!",
            "There are 10 types of people: those who understand binary and those who don't."
        ])

    if "favorite color" in text:
        return "I like soft blue and lavender. They make the interface feel calm!"

    if "motivate" in text or "motivation" in text:
        return (
            "Small progress is still progress. Keep practising, "
            "stay curious and don't be afraid of mistakes. You've got this!"
        )

    if "weather" in text:
        return (
            "I can't check live weather because I'm an offline rule-based chatbot. "
            "You can check your local weather app for current conditions."
        )

    return (
        "That's an interesting question!\n\n"
        "I don't have a matching rule for that question yet. "
        "I'm an offline rule-based chatbot, so I answer using my predefined "
        "keywords and knowledge base.\n\n"
        "Try asking about Python, education, technology, career, "
        "computer basics or type 'help' to see my topics."
    )


# =========================================================
# MAIN APPLICATION
# =========================================================

class CodeBot:


    def __init__(self, root):

        self.root = root
        self.root.title("CodeBot | Your Personal Assistant")
        self.root.geometry("1180x790")
        self.root.minsize(760, 600)

        self.database = sqlite3.connect(DB_FILE)

        self.database.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                created_at TEXT
            )
        """)

        self.database.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER,
                role TEXT,
                content TEXT,
                created_at TEXT
            )
        """)

        self.database.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)

        self.database.commit()
        self.font_size = int(self.get_setting("font_size", "10"))

        self.theme_name = self.get_setting("theme", "Sage Garden")

        if self.theme_name not in THEMES:
            self.theme_name = "Sage Garden"

        self.current_theme = self.theme_name
        self.colors = THEMES[self.theme_name]

        # Initialise application state before any screen is built.
        self.current_page = "home"
        self.current_chat = None
        self.sidebar_visible = True
        self.typing_label = None
        self.typing_after_id = None
        self.response_pending = False
        self.last_response_after_id = None
        self.pending_response_chat_id = None
        self.last_user_message = None
        self.stop_btn = None
        self.enter_to_send = bool(int(self.get_setting("enter_to_send", "1")))

        self.build_shell()
        self.new_chat(open_chat=False)

        self.root.bind("<Control-n>", lambda e: self.new_chat())
        self.root.bind("<Control-h>", lambda e: self.show_history())
        self.root.bind("<Control-comma>", lambda e: self.show_settings())

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)




    # -----------------------------------------------------
    # DATABASE
    # -----------------------------------------------------

    def get_setting(self, key, default):

        row = self.database.execute(
            "SELECT value FROM settings WHERE key=?",
            (key,)
        ).fetchone()

        return row[0] if row else default

    def save_setting(self, key, value):

        self.database.execute(
            "INSERT OR REPLACE INTO settings VALUES (?, ?)",
            (key, str(value))
        )

        self.database.commit()


    def save_message(self, role, content):

        self.database.execute(
            """
            INSERT INTO messages
            (chat_id, role, content, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                self.current_chat,
                role,
                content,
                datetime.now().isoformat(timespec="seconds")
            )
        )

        self.database.commit()

    # -----------------------------------------------------
    # DESIGN HELPERS
    # -----------------------------------------------------

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def card(self, parent, bg=None, padx=18, pady=16):

        c = self.colors

        return tk.Frame(
            parent,
            bg=bg or c["panel"],
            padx=padx,
            pady=pady,
            highlightbackground=c["border"],
            highlightthickness=1
        )

    def make_button(
        self, parent, text, command,
        primary=False, width=None
    ):

        c = self.colors

        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=c["accent"] if primary else c["soft"],
            fg="white" if primary else c["text"],
            activebackground=c["accent"],
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=16,
            pady=10,
            width=width,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        )

        return button

    def heading(self, parent, text, size=18):

        c = self.colors

        return tk.Label(
            parent,
            text=text,
            bg=c["bg"],
            fg=c["text"],
            font=("Segoe UI", size, "bold")
        )

    # -----------------------------------------------------
    # APPLICATION SHELL
    # -----------------------------------------------------

    def build_shell(self):

        c = self.colors

        self.root.configure(bg=c["bg"])

        self.shell = tk.Frame(self.root, bg=c["bg"])
        self.shell.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(
            self.shell,
            bg=c["panel"],
            width=225,
            highlightbackground=c["border"],
            highlightthickness=1
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        logo = tk.Frame(self.sidebar, bg=c["panel"])
        logo.pack(fill="x", padx=20, pady=(25, 4))

        tk.Label(
            logo,
            text="✦",
            bg=c["panel"],
            fg=c["accent"],
            font=("Segoe UI Symbol", 24)
        ).pack(side="left")

        tk.Label(
            logo,
            text="CodeBot",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 20, "bold")
        ).pack(side="left", padx=7)

        tk.Label(
            self.sidebar,
            text="YOUR FRIENDLY ASSISTANT",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=25, pady=(0, 30))

        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=22, pady=(0, 8))

        navigation = [
            ("⌂   Home", self.show_home),
            ("✎   New Chat", self.new_chat),
            ("◷   History", self.show_history),
            ("▦   Help & Topics", self.show_help),
            ("⚙   Settings", self.show_settings)
        ]

        for label, command in navigation:

            button = tk.Button(
                self.sidebar,
                text=label,
                command=command,
                bg=c["panel"],
                fg=c["text"],
                activebackground=c["soft"],
                activeforeground=c["text"],
                relief="flat",
                bd=0,
                anchor="w",
                padx=18,
                pady=13,
                font=("Segoe UI", 10),
                cursor="hand2"
            )

            button.pack(fill="x", padx=12, pady=3)

            button.bind(
                "<Enter>",
                lambda e, b=button: b.configure(bg=self.colors["soft"])
            )

            button.bind(
                "<Leave>",
                lambda e, b=button: b.configure(bg=self.colors["panel"])
            )

        bottom = tk.Frame(self.sidebar, bg=c["soft"])
        bottom.pack(side="bottom", fill="x", padx=13, pady=15)

        tk.Label(
            bottom,
            text="♡  A little space to learn",
            bg=c["soft"],
            fg=c["accent"],
            font=("Segoe UI", 9, "italic")
        ).pack(pady=(12, 5))

        tk.Label(
            bottom,
            text="RULE-BASED  •  PYTHON",
            bg=c["soft"],
            fg=c["muted"],
            font=("Segoe UI", 7, "bold")
        ).pack(pady=(2, 12))

        # Main area
        self.main = tk.Frame(self.shell, bg=c["bg"])
        self.main.pack(side="left", fill="both", expand=True)

        self.topbar = tk.Frame(
            self.main,
            bg=c["panel"],
            height=65,
            highlightbackground=c["border"],
            highlightthickness=1
        )

        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)

        self.menu_button = tk.Button(
            self.topbar,
            text="☰",
            command=self.toggle_sidebar,
            bg=c["panel"],
            fg=c["text"],
            relief="flat",
            bd=0,
            font=("Segoe UI", 16),
            cursor="hand2"
        )

        self.menu_button.pack(side="left", padx=17)

        self.page_title = tk.Label(
            self.topbar,
            text="Welcome",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 14, "bold")
        )

        self.page_title.pack(side="left")

        self.status_label = tk.Label(
            self.topbar,
            text="●  Ready to help",
            bg=c["panel"],
            fg=c["accent"],
            font=("Segoe UI", 9, "bold")
        )

        self.status_label.pack(side="right", padx=22)

        self.content = tk.Frame(self.main, bg=c["bg"])
        self.content.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=18
        )

    def toggle_sidebar(self):

        if self.sidebar_visible:
            self.sidebar.pack_forget()
        else:
            self.sidebar.pack(
                side="left",
                fill="y",
                before=self.main
            )

        self.sidebar_visible = not self.sidebar_visible

    # -----------------------------------------------------
    # NEW CHAT
    # -----------------------------------------------------
    def new_chat(self, open_chat=True):

        cursor = self.database.cursor()

        cursor.execute(
            "INSERT INTO chats(title, created_at) VALUES (?, ?)",
            (
                "New Conversation",
                datetime.now().isoformat(timespec="seconds")
            )
        )

        self.database.commit()

        self.current_chat = cursor.lastrowid

        self.save_message(
            "bot",
            "Hello! I'm CodeBot. How can I help you today?"
        )

        if open_chat:
            self.show_chat()
        else:
            self.show_home()

    # -----------------------------------------------------
    # HOME SCREEN
    # -----------------------------------------------------

    def draw_robot(self, parent):

        c = self.colors

        canvas = tk.Canvas(
            parent,
            width=270,
            height=235,
            bg=c["panel"],
            highlightthickness=0
        )

        # Background decorative circle
        canvas.create_oval(
            38, 15, 232, 210,
            fill=c["soft"],
            outline=""
        )

        # Floating decorations
        canvas.create_text(
            37, 48,
            text="✦",
            fill=c["accent"],
            font=("Segoe UI", 19)
        )

        canvas.create_text(
            225, 55,
            text="✧",
            fill=c["accent"],
            font=("Segoe UI", 22)
        )

        canvas.create_text(
            218, 178,
            text="✦",
            fill=c["accent"],
            font=("Segoe UI", 14)
        )

        # Antenna
        canvas.create_line(
            135, 42, 135, 62,
            fill=c["accent"],
            width=4
        )

        canvas.create_oval(
            126, 28, 144, 46,
            fill=c["accent"],
            outline=""
        )

        # Robot ears
        canvas.create_oval(
            57, 91, 91, 137,
            fill="#B8CCE5",
            outline=""
        )

        canvas.create_oval(
            179, 91, 213, 137,
            fill="#B8CCE5",
            outline=""
        )

        # Robot head
        canvas.create_oval(
            68, 55, 202, 188,
            fill="#FFFFFF",
            outline="#C8D8EB",
            width=3
        )

        # Face screen
        canvas.create_oval(
            82, 76, 188, 153,
            fill="#263B59",
            outline="#263B59"
        )

        # Eyes
        canvas.create_oval(
            103, 99, 119, 116,
            fill="#91D3FF",
            outline=""
        )

        canvas.create_oval(
            151, 99, 167, 116,
            fill="#91D3FF",
            outline=""
        )

        # Eye highlights
        canvas.create_oval(
            107, 102, 112, 107,
            fill="white",
            outline=""
        )

        canvas.create_oval(
            155, 102, 160, 107,
            fill="white",
            outline=""
        )

        # Smile
        canvas.create_arc(
            119, 112, 151, 137,
            start=205,
            extent=130,
            style="arc",
            outline="#91D3FF",
            width=3
        )

        # Neck
        canvas.create_rectangle(
            119, 183, 151, 196,
            fill="#C8D8EB",
            outline=""
        )

        # Robot body
        canvas.create_oval(
            91, 183, 179, 232,
            fill="#FFFFFF",
            outline="#C8D8EB",
            width=2
        )

        # Body indicator
        canvas.create_oval(
            128, 199, 142, 213,
            fill=c["accent"],
            outline=""
        )

        canvas.pack(pady=5)

        return canvas

    
    
    def show_home(self):

        self.current_page = "home"
        self.page_title.configure(text="Welcome")
        self.clear_content()

        c = self.colors

        # ==========================================
        # WELCOME HERO SECTION
        # ==========================================

        hero = self.card(self.content, padx=25, pady=22)
        hero.pack(fill="x", pady=(0, 22))

        hero_left = tk.Frame(hero, bg=c["panel"])
        hero_left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(5, 10)
        )

        tk.Label(
            hero_left,
            text="YOUR PERSONAL AI WORKSPACE",
            bg=c["panel"],
            fg=c["accent"],
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(8, 12))

        tk.Label(
            hero_left,
            text="A little help.\nA lot more possibilities.",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 25, "bold"),
            justify="left"
        ).pack(anchor="w")

        tk.Label(
            hero_left,
            text=(
                "Hey there! I'm CodeBot.\n"
                "Ask questions, explore new topics,\n"
                "or get help with your everyday learning."
            ),
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 10),
            justify="left"
        ).pack(anchor="w", pady=(12, 18))

        self.make_button(
            hero_left,
            "Start chatting  >",
            self.show_chat,
            primary=True
        ).pack(anchor="w", pady=(0, 7))

        hero_right = tk.Frame(hero, bg=c["panel"])
        hero_right.pack(side="right", padx=(5, 12), pady=5)

        self.draw_robot(hero_right)

        # ==========================================
        # QUICK ACCESS SECTION
        # ==========================================

        section_top = tk.Frame(self.content, bg=c["bg"])
        section_top.pack(fill="x", pady=(0, 12))

        tk.Label(
            section_top,
            text="Explore CodeBot",
            bg=c["bg"],
            fg=c["text"],
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w")

        tk.Label(
            section_top,
            text="Choose something to explore or ask me anything.",
            bg=c["bg"],
            fg=c["muted"],
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(4, 0))

        # ==========================================
        # TOPIC CARDS
        # ==========================================

        topics = [
            (
                "01",
                "Coding & Technology",
                "Learn Python, Java, HTML, CSS and programming.",
                "Explain Python"
            ),
            (
                "02",
                "Education & Learning",
                "Understand concepts and improve your study habits.",
                "Give me study tips"
            ),
            (
                "03",
                "General Knowledge",
                "Explore computers, science and everyday topics.",
                "What is a computer?"
            ),
            (
                "04",
                "Career & Growth",
                "Explore projects, internships and career skills.",
                "How can I prepare for an internship?"
            ),
            (
                "05",
                "Daily Assistance",
                "Get help with dates, time and calculations.",
                "What is today's date?"
            ),
            (
                "06",
                "Casual Conversation",
                "Take a break with jokes and friendly conversations.",
                "Tell me a joke"
            )
        ]

        grid = tk.Frame(self.content, bg=c["bg"])
        grid.pack(fill="both", expand=True)

        for i, (number, title, description, question) in enumerate(topics):

            row, col = divmod(i, 3)

            topic_card = self.card(
                grid,
                padx=15,
                pady=14
            )

            topic_card.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=6,
                pady=6
            )

            number_label = tk.Label(
                topic_card,
                text=number,
                bg=c["panel"],
                fg=c["accent"],
                font=("Segoe UI", 10, "bold")
            )
            number_label.pack(anchor="w")

            title_label = tk.Label(
                topic_card,
                text=title,
                bg=c["panel"],
                fg=c["text"],
                font=("Segoe UI", 10, "bold"),
                wraplength=190,
                justify="left"
            )
            title_label.pack(anchor="w", pady=(9, 5))

            description_label = tk.Label(
                topic_card,
                text=description,
                bg=c["panel"],
                fg=c["muted"],
                font=("Segoe UI", 8),
                wraplength=190,
                justify="left"
            )
            description_label.pack(anchor="w")

            # Make the complete card clickable
            for widget in (
                topic_card,
                number_label,
                title_label,
                description_label
            ):
                widget.bind(
                    "<Button-1>",
                    lambda event, q=question: self.quick_send(q)
                )

        for col in range(3):
            grid.columnconfigure(col, weight=1)

        for row in range(2):
            grid.rowconfigure(row, weight=1)

        # ==========================================
        # BOTTOM INFORMATION
        # ==========================================

        footer = tk.Frame(self.content, bg=c["bg"])
        footer.pack(fill="x", pady=(15, 0))

        tk.Label(
            footer,
            text="CODEBOT  |  YOUR LEARNING COMPANION",
            bg=c["bg"],
            fg=c["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="center")

        tk.Label(
            footer,
            text="Powered by Python and a rule-based knowledge system.",
            bg=c["bg"],
            fg=c["muted"],
            font=("Segoe UI", 8)
        ).pack(anchor="center", pady=(4, 0))

    # -----------------------------------------------------
    # CHAT SCREEN
    # -----------------------------------------------------

        
    def show_chat(self):

        self.current_page = "chat"
        self.page_title.configure(text="CodeBot Assistant")
        self.clear_content()

        c = self.colors

        self.chat_card = tk.Frame(
            self.content,
            bg=c["panel"],
            highlightbackground=c["border"],
            highlightthickness=1
        )
        self.chat_card.pack(fill="both", expand=True)

        self.chat_card.grid_columnconfigure(0, weight=1)
        self.chat_card.grid_rowconfigure(1, weight=1)

        # ---------------- CHAT HEADER ----------------


        header = tk.Frame(
            self.chat_card,
            bg=c["panel"],
            height=76
        )
        header.grid(row=0, column=0, sticky="ew", padx=22, pady=(15, 10))
        header.grid_propagate(False)


        # BACK TO HOME BUTTON

        back_btn = tk.Button(
            header,
            text="‹",
            command=self.show_home,
            bg=c["panel"],
            fg=c["muted"],
            activebackground=c["soft"],
            activeforeground=c["accent"],
            relief="flat",
            bd=0,
            font=("Segoe UI", 27),
            cursor="hand2",
            padx=10,
            pady=0
        )

        back_btn.pack(side="left", padx=(5, 8))


        avatar = tk.Frame(
            header,
            bg=c["accent"],
            width=48,
            height=48
        )
        avatar.pack(side="left", padx=(0, 13), pady=5)
        avatar.pack_propagate(False)

        tk.Label(
            avatar,
            text="✦",
            bg=c["accent"],
            fg=c["bg"],
            font=("Segoe UI Symbol", 23, "bold")
        ).place(relx=0.5, rely=0.5, anchor="center")

        title_box = tk.Frame(header, bg=c["panel"])
        title_box.pack(side="left", pady=9)

        tk.Label(
            title_box,
            text="CodeBot",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        status_row = tk.Frame(title_box, bg=c["panel"])
        status_row.pack(anchor="w", pady=(3, 0))

        tk.Label(
            status_row,
            text="●",
            bg=c["panel"],
            fg=c["accent"],
            font=("Segoe UI", 8)
        ).pack(side="left")

        tk.Label(
            status_row,
            text="Online  •  Ready to help you",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8)
        ).pack(side="left", padx=5)

        tk.Label(
            header,
            text="YOUR AI COMPANION",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(side="right", padx=8, pady=15)

        # ---------------- DIVIDER ----------------

        tk.Frame(
            self.chat_card,
            bg=c["border"],
            height=1
        ).grid(row=0, column=0, sticky="sew")

        # ---------------- MESSAGE AREA ----------------

        chat_area = tk.Frame(
            self.chat_card,
            bg=c["bg"]
        )
        chat_area.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=18,
            pady=(12, 10)
        )

        chat_area.grid_columnconfigure(0, weight=1)
        chat_area.grid_rowconfigure(0, weight=1)

        self.chat_canvas = tk.Canvas(
            chat_area,
            bg=c["bg"],
            highlightthickness=0,
            bd=0
        )

        scrollbar = ttk.Scrollbar(
            chat_area,
            orient="vertical",
            command=self.chat_canvas.yview
        )

        self.chat_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.chat_canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.messages_frame = tk.Frame(
            self.chat_canvas,
            bg=c["bg"]
        )

        self.canvas_window = self.chat_canvas.create_window(
            (0, 0),
            window=self.messages_frame,
            anchor="nw"
        )

        self.messages_frame.bind(
            "<Configure>",
            lambda event: self.chat_canvas.configure(
                scrollregion=self.chat_canvas.bbox("all")
            )
        )

        self.chat_canvas.bind(
            "<Configure>",
            lambda event: self.chat_canvas.itemconfigure(
                self.canvas_window,
                width=event.width
            )
        )

        # ---------------- QUICK QUESTIONS ----------------

        quick_section = tk.Frame(
            self.chat_card,
            bg=c["panel"]
        )
        quick_section.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=20,
            pady=(5, 10)
        )

        tk.Label(
            quick_section,
            text="SUGGESTED QUESTIONS",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", pady=(0, 9))

        prompt_row = tk.Frame(
            quick_section,
            bg=c["panel"]
        )
        prompt_row.pack(anchor="w", fill="x")

        for question in [
            "Explain Python",
            "What is HTML?",
            "Tell me a joke"
        ]:

            btn = tk.Button(
                prompt_row,
                text=question,
                command=lambda q=question: self.quick_send(q),
                bg=c["soft"],
                fg=c["text"],
                activebackground=c["accent"],
                activeforeground=c["bg"],
                relief="flat",
                bd=0,
                padx=13,
                pady=9,
                font=("Segoe UI", 9),
                cursor="hand2"
            )

            btn.pack(side="left", padx=(0, 8))

            btn.bind(
                "<Enter>",
                lambda e, b=btn: b.configure(
                    bg=c["accent"],
                    fg=c["bg"]
                )
            )

            btn.bind(
                "<Leave>",
                lambda e, b=btn: b.configure(
                    bg=c["soft"],
                    fg=c["text"]
                )
            )

        
        
        # ---------------- PREMIUM MESSAGE INPUT ----------------

        input_outer = tk.Frame(
            self.chat_card,
            bg=c["panel"],
            highlightbackground=c["border"],
            highlightthickness=1
        )

        input_outer.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=24,
            pady=(5, 5)
        )

        input_outer.configure(height=44)
        input_outer.grid_propagate(False)

        input_outer.grid_columnconfigure(1, weight=1)
        input_outer.grid_rowconfigure(0, weight=1)

        # PLUS BUTTON

        plus_btn = tk.Button(
            input_outer,
            text="+",
            bg=c["panel"],
            fg=c["muted"],
            activebackground=c["soft"],
            activeforeground=c["accent"],
            relief="flat",
            bd=0,
            font=("Segoe UI", 17),
            cursor="hand2",
            padx=8,
            pady=0,
            command=self.show_help
        )

        plus_btn.grid(
            row=0,
            column=0,
            padx=(7, 3),
            pady=4,
            sticky="ns"
        )

        # MESSAGE INPUT

        self.chat_input = tk.Text(
            input_outer,
            height=1,
            wrap="word",
            font=("Segoe UI", 10),
            bg=c["panel"],
            fg=c["muted"],
            insertbackground=c["accent"],
            selectbackground=c["accent"],
            selectforeground=c["bg"],
            relief="flat",
            bd=0,
            padx=7,
            pady=4,
            undo=True
        )

        self.chat_input.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=3,
            pady=4
        )

        # PLACEHOLDER

        self.placeholder_text = "Message CodeBot..."

        self.chat_input.insert(
            "1.0",
            self.placeholder_text
        )

        def clear_placeholder(event):

            if self.chat_input.get("1.0", "end-1c") == self.placeholder_text:
                self.chat_input.delete("1.0", "end")
                self.chat_input.config(fg=c["text"])

        def restore_placeholder(event):

            if not self.chat_input.get("1.0", "end-1c").strip():
                self.chat_input.delete("1.0", "end")
                self.chat_input.insert("1.0", self.placeholder_text)
                self.chat_input.config(fg=c["muted"])

        self.chat_input.bind("<FocusIn>", clear_placeholder)
        self.chat_input.bind("<FocusOut>", restore_placeholder)
        self.chat_input.bind("<Return>", self.handle_enter)

        # MICROPHONE BUTTON

        mic_btn = tk.Button(
            input_outer,
            text="🎙",
            command=self.start_voice,
            bg=c["panel"],
            fg=c["muted"],
            activebackground=c["soft"],
            activeforeground=c["accent"],
            relief="flat",
            bd=0,
            padx=7,
            pady=0,
            font=("Segoe UI Emoji", 10),
            cursor="hand2"
        )

        mic_btn.grid(
            row=0,
            column=2,
            padx=3,
            pady=4,
            sticky="ns"
        )

        # SEND BUTTON

        send_btn = tk.Button(
            input_outer,
            text="↑",
            command=self.send_message,
            bg=c["accent"],
            fg=c["bg"],
            activebackground=c["text"],
            activeforeground=c["bg"],
            relief="flat",
            bd=0,
            width=2,
            padx=5,
            pady=0,
            font=("Segoe UI", 14, "bold"),
            cursor="hand2"
        )

        send_btn.grid(
            row=0,
            column=3,
            padx=(3, 7),
            pady=4,
            sticky="ns"
        )


        # STOP BUTTON - cancels the scheduled response safely

        self.stop_btn = tk.Button(
            input_outer,
            text="■",
            command=self.stop_response,
            bg=c["soft"],
            fg=c["text"],
            activebackground=c["accent"],
            activeforeground=c["bg"],
            relief="flat",
            bd=0,
            width=2,
            padx=5,
            pady=0,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            state="normal" if self.response_pending else "disabled"
        )
        self.stop_btn.grid(
            row=0,
            column=4,
            padx=(2, 7),
            pady=4,
            sticky="ns"
        )

        # ---------------- FOOTER HINT ----------------

        tk.Label(
            self.chat_card,
            text="Enter to send  •  Shift + Enter for a new line",
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 8)
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=23,
            pady=(3, 12)
        )

        # ---------------- SCROLL SUPPORT ----------------

        self.root.bind_all("<MouseWheel>", self._chat_mousewheel)
        self.root.bind_all("<Button-4>", self._chat_mousewheel)
        self.root.bind_all("<Button-5>", self._chat_mousewheel)

        self.render_messages()
        

    def _chat_mousewheel(self, event):

        if self.current_page != "chat":
            return

        if not hasattr(self, "chat_canvas"):
            return

        if event.num == 4:
            self.chat_canvas.yview_scroll(-1, "units")

        elif event.num == 5:
            self.chat_canvas.yview_scroll(1, "units")

        elif event.delta:
            steps = int(-event.delta / 40)

            if steps == 0:
                steps = -1 if event.delta > 0 else 1

            self.chat_canvas.yview_scroll(steps, "units")


    
    
    def render_messages(self):

        for widget in self.messages_frame.winfo_children():
            widget.destroy()

        c = self.colors

        rows = self.database.execute(
            """
            SELECT role, content
            FROM messages
            WHERE chat_id=?
            ORDER BY id
            """,
            (self.current_chat,)
        ).fetchall()

        for index, (role, content) in enumerate(rows):

            is_user = role == "user"
            is_last_message = index == len(rows) - 1
            bubble_bg = c["user"] if is_user else c["bot"]
            name = "You" if is_user else "CodeBot"

            outer = tk.Frame(self.messages_frame, bg=c["bg"])
            outer.pack(fill="x", padx=20, pady=9)

            message_row = tk.Frame(outer, bg=c["bg"])
            message_row.pack(anchor="e" if is_user else "w")

            avatar_bg = c["accent"] if is_user else c["soft"]
            avatar = tk.Frame(
                message_row,
                bg=avatar_bg,
                width=34,
                height=34
            )
            avatar.pack(
                side="right" if is_user else "left",
                padx=8,
                anchor="n"
            )
            avatar.pack_propagate(False)

            tk.Label(
                avatar,
                text="Y" if is_user else "✦",
                bg=avatar_bg,
                fg=c["bg"] if is_user else c["accent"],
                font=("Segoe UI", 12, "bold")
            ).place(relx=0.5, rely=0.5, anchor="center")

            bubble = tk.Frame(
                message_row,
                bg=bubble_bg,
                padx=17,
                pady=12,
                highlightbackground=c["border"],
                highlightthickness=1
            )
            bubble.pack(side="right" if is_user else "left", anchor="n")

            tk.Label(
                bubble,
                text=name,
                bg=bubble_bg,
                fg=c["accent"],
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w")

            wrap_width = max(220, min(620, self.chat_canvas.winfo_width() - 190))
            tk.Label(
                bubble,
                text=content,
                bg=bubble_bg,
                fg=c["text"],
                font=("Segoe UI", self.font_size),
                justify="left",
                anchor="w",
                wraplength=wrap_width
            ).pack(anchor="w", pady=(6, 0))

            tk.Label(
                bubble,
                text="Your message" if is_user else "AI Assistant",
                bg=bubble_bg,
                fg=c["muted"],
                font=("Segoe UI", 8)
            ).pack(anchor="e", pady=(7, 0))

            # Every assistant response gets its own Copy action.
            if not is_user:
                actions = tk.Frame(bubble, bg=bubble_bg)
                actions.pack(anchor="w", pady=(5, 0))

                tk.Button(
                    actions,
                    text="Copy",
                    command=lambda value=content: self.copy_message(value),
                    bg=bubble_bg,
                    fg=c["muted"],
                    activebackground=c["soft"],
                    activeforeground=c["accent"],
                    relief="flat",
                    bd=0,
                    font=("Segoe UI", 8),
                    cursor="hand2",
                    padx=8,
                    pady=3
                ).pack(side="left")


        # Keep Regenerate available after a normal answer or a stopped reply.
        if any(role == "user" for role, _ in rows) and not self.response_pending:
            regenerate_row = tk.Frame(self.messages_frame, bg=c["bg"])
            regenerate_row.pack(anchor="w", padx=72, pady=(0, 10))
            tk.Button(
                regenerate_row,
                text="↻  Regenerate last response",
                command=self.regenerate_response,
                bg=c["soft"],
                fg=c["muted"],
                activebackground=c["accent"],
                activeforeground=c["bg"],
                relief="flat",
                bd=0,
                font=("Segoe UI", 8),
                cursor="hand2",
                padx=10,
                pady=5
            ).pack(anchor="w")

        self.root.after(
            100,
            lambda: self.chat_canvas.yview_moveto(1.0)
            if self.current_page == "chat" and self.chat_canvas.winfo_exists()
            else None
        )



    # -----------------------------------------------------
    # MESSAGE SENDING
    # -----------------------------------------------------

    def handle_enter(self, event):

        # Shift+Enter always inserts a newline. If Enter-to-send is disabled,
        # Enter also behaves like a normal newline.
        if (event.state & 0x0001) or not self.enter_to_send:
            return

        self.send_message()
        return "break"

    def quick_send(self, question):

        if self.current_chat is None:
            self.new_chat()
        elif self.current_page != "chat":
            self.show_chat()

        self.chat_input.delete("1.0", "end")
        self.chat_input.insert("1.0", question)
        self.send_message()

    
    def send_message(self):

        if self.current_page != "chat":
            return

        # One response at a time. The flag is reset by finish_response/stop_response.
        if self.response_pending:
            return

        message = self.chat_input.get("1.0", "end-1c").strip()
        if message == self.placeholder_text or not message:
            return

        if self.current_chat is None:
            self.new_chat()

        self.chat_input.delete("1.0", "end")
        self.chat_input.config(fg=self.colors["text"])

        self.save_message("user", message)

        row = self.database.execute(
            "SELECT title FROM chats WHERE id=?",
            (self.current_chat,)
        ).fetchone()

        if row and row[0] == "New Conversation":
            self.database.execute(
                "UPDATE chats SET title=? WHERE id=?",
                (message[:35], self.current_chat)
            )
            self.database.commit()

        self.last_user_message = message
        self._start_response(message, self.current_chat)

    def _start_response(self, message, chat_id):

        if self.response_pending:
            return

        self.response_pending = True
        self.pending_response_chat_id = chat_id
        self.last_response_after_id = None

        if self.current_page == "chat" and self.current_chat == chat_id:
            self.render_messages()
            self.show_typing()
            self._set_stop_button(True)

        # The rule-based response is calculated immediately; the short delay
        # gives the typing indicator time to appear before displaying it.
        response = get_response(message)
        self.last_response_after_id = self.root.after(
            650,
            lambda answer=response, target=chat_id: self.finish_response(answer, target)
        )

    def regenerate_response(self):

        if self.response_pending or self.current_chat is None:
            return

        last_user = self.database.execute(
            """
            SELECT id, content
            FROM messages
            WHERE chat_id=? AND role='user'
            ORDER BY id DESC
            LIMIT 1
            """,
            (self.current_chat,)
        ).fetchone()

        if not last_user:
            return

        user_message_id, message = last_user

        # Remove the previous answer(s) after the latest user prompt only.
        self.database.execute(
            "DELETE FROM messages WHERE chat_id=? AND role='bot' AND id>?",
            (self.current_chat, user_message_id)
        )
        self.database.commit()

        self.last_user_message = message
        self._start_response(message, self.current_chat)

    def stop_response(self):

        if not self.response_pending:
            return

        if self.last_response_after_id is not None:
            try:
                self.root.after_cancel(self.last_response_after_id)
            except tk.TclError:
                pass
            self.last_response_after_id = None

        self.response_pending = False
        self.pending_response_chat_id = None
        self._clear_typing_indicator()
        self._set_stop_button(False)

        if self.current_page == "chat":
            self.render_messages()
            self.status_label.configure(text="● Response stopped")

    def _set_stop_button(self, enabled):

        button = getattr(self, "stop_btn", None)
        if button is not None:
            try:
                if button.winfo_exists():
                    button.configure(state="normal" if enabled else "disabled")
            except tk.TclError:
                self.stop_btn = None

    def _clear_typing_indicator(self):

        after_id = getattr(self, "typing_after_id", None)
        if after_id is not None:
            try:
                self.root.after_cancel(after_id)
            except tk.TclError:
                pass
            self.typing_after_id = None

        label = getattr(self, "typing_label", None)
        if label is not None:
            try:
                if label.winfo_exists():
                    label.destroy()
            except tk.TclError:
                pass
            self.typing_label = None


    
    def show_typing(self):

        if self.current_page != "chat":
            return

        self._clear_typing_indicator()
        c = self.colors

        self.typing_label = tk.Label(
            self.messages_frame,
            text="CodeBot is thinking",
            bg=c["soft"],
            fg=c["muted"],
            font=("Segoe UI", 9, "italic")
        )
        self.typing_label.pack(anchor="w", padx=20, pady=8)

        self.typing_dots = 0
        self.animate_typing()
        self.root.after(100, lambda: self.chat_canvas.yview_moveto(1.0))

    def animate_typing(self):

        label = getattr(self, "typing_label", None)
        if label is None:
            return

        try:
            if not label.winfo_exists():
                return
            dots = "." * (self.typing_dots % 4)
            label.config(text="CodeBot is thinking" + dots)
        except tk.TclError:
            self.typing_label = None
            return

        self.typing_dots += 1
        self.typing_after_id = self.root.after(450, self.animate_typing)


    def finish_response(self, response, chat_id=None):

        target_chat = chat_id if chat_id is not None else self.current_chat

        # Clear pending state only for the response currently being completed.
        if self.pending_response_chat_id == target_chat:
            self.response_pending = False
            self.pending_response_chat_id = None
            self.last_response_after_id = None
            self._clear_typing_indicator()
            self._set_stop_button(False)

        if target_chat is not None:
            self.database.execute(
                """
                INSERT INTO messages (chat_id, role, content, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (
                    target_chat,
                    "bot",
                    response,
                    datetime.now().isoformat(timespec="seconds")
                )
            )
            self.database.commit()

        if self.current_page == "chat" and self.current_chat == target_chat:
            self.render_messages()
            self.status_label.configure(text="● Ready to help")

    def copy_message(self, content):
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.root.update()
            self.status_label.configure(text="● Message copied")
        except tk.TclError:
            messagebox.showwarning("Copy unavailable", "Could not copy this message.")

    # -----------------------------------------------------
    # MICROPHONE
    # -----------------------------------------------------

    def start_voice(self):

        if not VOICE_AVAILABLE:

            messagebox.showinfo(
                "Microphone Setup",
                "To use voice input, install these packages:\n\n"
                "py -m pip install SpeechRecognition pyaudio\n\n"
                "Then restart CodeBot."
            )

            return

        self.status_label.configure(text="● Listening...")

        threading.Thread(
            target=self.listen_voice,
            daemon=True
        ).start()

    def listen_voice(self):

        recognizer = sr.Recognizer()

        try:
            with sr.Microphone() as source:

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            text = recognizer.recognize_google(audio)

            self.root.after(
                0,
                lambda: self.insert_voice_text(text)
            )

        except Exception:

            self.root.after(
                0,
                lambda: self.status_label.configure(
                    text="● Voice not recognised"
                )
            )

    def insert_voice_text(self, text):

        if self.current_page != "chat":
            self.show_chat()

        self.chat_input.insert("end", text)
        self.chat_input.focus_set()

        self.status_label.configure(text="● Voice captured")

    # -----------------------------------------------------
    # CHAT HISTORY
    # -----------------------------------------------------

    def show_history(self):

        self.current_page = "history"
        self.page_title.configure(text="Chat History")

        self.clear_content()

        c = self.colors

        self.heading(
            self.content,
            "Your conversations",
            20
        ).pack(anchor="w", pady=(5, 4))

        tk.Label(
            self.content,
            text="Open a saved conversation and continue where you left off.",
            bg=c["bg"],
            fg=c["muted"],
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(0, 15))

        rows = self.database.execute(
            "SELECT id, title, created_at FROM chats ORDER BY id DESC"
        ).fetchall()

        if not rows:

            tk.Label(
                self.content,
                text="No saved conversations yet.",
                bg=c["bg"],
                fg=c["muted"]
            ).pack(pady=30)

        for chat_id, title, created in rows:

            card = self.card(self.content, padx=14, pady=12)
            card.pack(fill="x", pady=5)

            tk.Label(
                card,
                text="◷   " + title,
                bg=c["panel"],
                fg=c["text"],
                font=("Segoe UI", 10, "bold")
            ).pack(side="left")

            self.make_button(
                card,
                "Open",
                lambda cid=chat_id: self.open_chat(cid),
                primary=True
            ).pack(side="right")

            self.make_button(
                card,
                "Delete",
                lambda cid=chat_id: self.delete_chat(cid)
            ).pack(side="right", padx=6)



    # -----------------------------------------------------
    # HELP SCREEN
    # -----------------------------------------------------


    # -----------------------------------------------------
    # SETTINGS
    # -----------------------------------------------------

    def show_settings(self):

        self.current_page = "settings"
        self.page_title.configure(text="Settings")

        self.clear_content()

        c = self.colors

        card = self.card(self.content, padx=24, pady=22)
        card.pack(fill="x")

        tk.Label(
            card,
            text="Personalise CodeBot",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", pady=(0, 18))

        tk.Label(
            card,
            text="Choose your theme",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.theme_var = tk.StringVar(value=self.theme_name)

        theme_box = ttk.Combobox(
            card,
            textvariable=self.theme_var,
            values=list(THEMES.keys()),
            state="readonly",
            width=25
        )

        theme_box.pack(anchor="w", pady=10)

        theme_box.bind(
            "<<ComboboxSelected>>",
            lambda e: self.change_theme(self.theme_var.get())
        )

        tk.Label(
            card,
            text="Chat text size",
            bg=c["panel"],
            fg=c["text"],
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(15, 5))

        font_row = tk.Frame(card, bg=c["panel"])
        font_row.pack(anchor="w")

        self.make_button(
            font_row,
            "A−",
            lambda: self.change_font(-1)
        ).pack(side="left")

        tk.Label(
            font_row,
            text=f"    {self.font_size}    ",
            bg=c["panel"],
            fg=c["text"]
        ).pack(side="left")

        self.make_button(
            font_row,
            "A+",
            lambda: self.change_font(1)
        ).pack(side="left")

        tk.Label(
            card,
            text=(
                "\nKeyboard shortcuts\n\n"
                "Ctrl + N    New Chat\n"
                "Ctrl + H    Chat History\n"
                "Ctrl + ,    Settings\n"
                "Enter       Send message\n"
                "Shift + Enter    New line"
            ),
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 9),
            justify="left"
        ).pack(anchor="w", pady=12)

        tk.Label(
            card,
            text=(
                "CodeBot is an offline rule-based chatbot. "
                "Its answers come from predefined Python rules and a knowledge base."
            ),
            bg=c["panel"],
            fg=c["muted"],
            font=("Segoe UI", 9),
            wraplength=650,
            justify="left"
        ).pack(anchor="w", pady=(10, 0))

    def change_theme(self, name):

        self.theme_name = name
        self.colors = THEMES[name]

        self.save_setting("theme", name)

        self.rebuild_interface()

    def change_font(self, amount):

        self.font_size = max(
            9,
            min(18, self.font_size + amount)
        )

        self.save_setting("font_size", self.font_size)

        if self.current_page == "chat":
            self.show_chat()
        elif self.current_page == "settings":
            self.show_settings()

    def rebuild_interface(self):

        page = self.current_page

        self.shell.destroy()

        self.sidebar_visible = True
        self.build_shell()

        if page == "home":
            self.show_home()
        elif page == "chat":
            self.show_chat()
        elif page == "history":
            self.show_history()
        elif page == "help":
            self.show_help()
        elif page == "settings":
            self.show_settings()
        elif page == "dashboard":
            self.show_dashboard()



    # =========================================================
    # DASHBOARD
    # =========================================================

    def show_dashboard(self):
        self.current_page = "dashboard"
        self.page_title.config(text="Dashboard")

        for widget in self.content.winfo_children():
            widget.destroy()

        c = self.colors

        header = tk.Frame(self.content, bg=c["bg"])
        header.pack(fill="x", padx=28, pady=(25, 15))

        tk.Label(
            header,
            text="Welcome to CodeBot 🌷",
            font=("Segoe UI", 25, "bold"),
            bg=c["bg"],
            fg=c["text"]
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Your friendly assistant for learning, coding and everyday questions.",
            font=("Segoe UI", 11),
            bg=c["bg"],
            fg=c["muted"]
        ).pack(anchor="w", pady=(5, 0))

        cursor = self.database.cursor()

        cursor.execute("SELECT COUNT(*) FROM chats")
        total_chats = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM messages")
        total_messages = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM messages WHERE role='user'"
        )
        total_questions = cursor.fetchone()[0]

        stats = tk.Frame(self.content, bg=c["bg"])
        stats.pack(fill="x", padx=28, pady=15)

        cards = [
            ("Total Chats", total_chats, "Your conversations"),
            ("Messages", total_messages, "Messages exchanged"),
            ("Questions", total_questions, "Questions you asked")
        ]

        for title, number, subtitle in cards:
            card = tk.Frame(
                stats,
                bg=c["panel"],
                highlightbackground=c["border"],
                highlightthickness=1
            )
            card.pack(side="left", fill="both", expand=True, padx=6)

            tk.Label(
                card,
                text=title,
                bg=c["panel"],
                fg=c["muted"],
                font=("Segoe UI", 10)
            ).pack(anchor="w", padx=16, pady=(14, 3))

            tk.Label(
                card,
                text=str(number),
                bg=c["panel"],
                fg=c["accent"],
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w", padx=16)

            tk.Label(
                card,
                text=subtitle,
                bg=c["panel"],
                fg=c["muted"],
                font=("Segoe UI", 9)
            ).pack(anchor="w", padx=16, pady=(2, 14))

        tk.Label(
            self.content,
            text="Explore topics",
            font=("Segoe UI", 17, "bold"),
            bg=c["bg"],
            fg=c["text"]
        ).pack(anchor="w", padx=34, pady=(25, 10))

        topics = [
            "Python", "Java", "JavaScript", "HTML",
            "CSS", "SQL", "AI", "Git"
        ]

        topic_frame = tk.Frame(self.content, bg=c["bg"])
        topic_frame.pack(fill="x", padx=28)

        for index, topic in enumerate(topics):
            row = index // 4
            col = index % 4

            button = tk.Button(
                topic_frame,
                text=topic,
                command=lambda t=topic: self.open_topic(t),
                bg=c["soft"],
                fg=c["text"],
                activebackground=c["accent"],
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                font=("Segoe UI", 11, "bold"),
                padx=12,
                pady=15
            )
            button.grid(
                row=row,
                column=col,
                sticky="ew",
                padx=6,
                pady=6
            )

        for col in range(4):
            topic_frame.columnconfigure(col, weight=1)

        action_frame = tk.Frame(self.content, bg=c["bg"])
        action_frame.pack(fill="x", padx=34, pady=25)

        tk.Button(
            action_frame,
            text="Start Chatting",
            command=self.new_chat,
            bg=c["accent"],
            fg="white",
            activebackground=c["accent"],
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 11, "bold"),
            padx=20,
            pady=11
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            action_frame,
            text="View Chat History",
            command=self.show_history,
            bg=c["soft"],
            fg=c["text"],
            activebackground=c["border"],
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 11),
            padx=20,
            pady=11
        ).pack(side="left")

    def open_topic(self, topic):
        if self.current_chat is None:
            self.new_chat()
        else:
            self.show_chat()

        self.quick_send("Explain " + topic)


    def open_chat(self, chat_id):
        self.current_chat = chat_id
        self.show_chat()

    def delete_chat(self, chat_id):
        if not messagebox.askyesno(
            "Delete conversation",
            "Are you sure you want to delete this conversation?"
        ):
            return

        cursor = self.database.cursor()
        cursor.execute(
            "DELETE FROM messages WHERE chat_id=?",
            (chat_id,)
        )
        cursor.execute(
            "DELETE FROM chats WHERE id=?",
            (chat_id,)
        )
        self.database.commit()

        if self.current_chat == chat_id:
            self.current_chat = None

        self.show_history()


    # =========================================================
    # HELP PAGE
    # =========================================================

    def show_help(self):
        self.current_page = "help"
        self.page_title.config(text="Help & Topics")

        for widget in self.content.winfo_children():
            widget.destroy()

        c = self.colors

        tk.Label(
            self.content,
            text="How can I help you?",
            font=("Segoe UI", 23, "bold"),
            bg=c["bg"],
            fg=c["text"]
        ).pack(anchor="w", padx=28, pady=(25, 5))

        tk.Label(
            self.content,
            text="CodeBot can answer questions across technology and everyday topics.",
            font=("Segoe UI", 10),
            bg=c["bg"],
            fg=c["muted"]
        ).pack(anchor="w", padx=28, pady=(0, 18))

        info = tk.Frame(
            self.content,
            bg=c["panel"],
            highlightbackground=c["border"],
            highlightthickness=1
        )
        info.pack(fill="x", padx=28, pady=(0, 18))

        tk.Label(
            info,
            text="About CodeBot",
            font=("Segoe UI", 13, "bold"),
            bg=c["panel"],
            fg=c["text"]
        ).pack(anchor="w", padx=16, pady=(13, 5))

        tk.Label(
            info,
            text=(
                "CodeBot is a rule-based chatbot. It uses predefined "
                "keywords, patterns and responses to understand your "
                "questions. It also includes a basic calculator and "
                "optional voice input."
            ),
            font=("Segoe UI", 10),
            bg=c["panel"],
            fg=c["muted"],
            wraplength=750,
            justify="left"
        ).pack(anchor="w", padx=16, pady=(0, 14))

        tk.Label(
            self.content,
            text="Available topics",
            font=("Segoe UI", 16, "bold"),
            bg=c["bg"],
            fg=c["text"]
        ).pack(anchor="w", padx=28, pady=(5, 10))

        topic_frame = tk.Frame(self.content, bg=c["bg"])
        topic_frame.pack(fill="both", expand=True, padx=28)

        for index, topic in enumerate(KNOWLEDGE.keys()):
            row = index // 3
            col = index % 3

            tk.Button(
                topic_frame,
                text=topic,
                command=lambda t=topic: self.open_topic(t),
                bg=c["soft"],
                fg=c["text"],
                activebackground=c["accent"],
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                font=("Segoe UI", 10, "bold"),
                padx=10,
                pady=10
            ).grid(
                row=row,
                column=col,
                sticky="ew",
                padx=5,
                pady=5
            )

        for col in range(3):
            topic_frame.columnconfigure(col, weight=1)


   

    def set_enter_option(self, value):
        self.enter_to_send = bool(value)
        self.save_setting("enter_to_send", str(int(value)))

    

    # =========================================================
    # KEYBOARD SHORTCUTS
    # =========================================================

    def bind_shortcuts(self):
        self.root.bind(
            "<Control-n>",
            lambda event: self.new_chat()
        )

        self.root.bind(
            "<Control-l>",
            lambda event: self.show_history()
        )

        self.root.bind(
            "<Control-d>",
            lambda event: self.show_dashboard()
        )

        self.root.bind(
            "<Control-slash>",
            lambda event: self.show_help()
        )

        self.root.bind(
            "<Control-plus>",
            lambda event: self.change_font(1)
        )

        self.root.bind(
            "<Control-minus>",
            lambda event: self.change_font(-1)
        )


    # =========================================================
    # CLOSE APPLICATION
    # =========================================================

    def close_app(self):
        try:
            self.database.commit()
            self.database.close()
        except sqlite3.Error:
            pass

        self.root.destroy()



   

# =========================================================
# RUN CODEBOT
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()
    app = CodeBot(root)
    root.mainloop()

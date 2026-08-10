"""
=========================================
ui.py
-----------------------------------------
Handles:
1. Colors
2. Typing Animation
3. Banner
4. Chat Display
=========================================
"""

import time
import sys

# ========= COLORS ========= #

RESET = "\033[0m"

BLACK = "\033[30m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

BOLD = "\033[1m"


# ========= BANNER ========= #

def show_banner():

    print(CYAN + BOLD)

    print("=" * 65)
    print("                 🤖 RuleBot AI Assistant")
    print("=" * 65)

    print(RESET)

    print(GREEN + "Hello! I'm RuleBot AI." + RESET)

    print()
    print("I can help you with:")

    print(YELLOW + " • Greetings")
    print(" • Artificial Intelligence")
    print(" • Python")
    print(" • Date & Time")
    print(" • Calculator")
    print(" • Jokes")
    print(" • Quotes")
    print(" • Internship Questions")
    print(" • General Conversation")
    print(RESET)

    print("-" * 65)


# ========= TYPING EFFECT ========= #

def typing_animation():

    print(GREEN + "\nRuleBot", end="")

    for _ in range(3):
        sys.stdout.flush()
        time.sleep(0.4)
        print(".", end="")

    print(RESET)


# ========= BOT MESSAGE ========= #

def bot(message):

    typing_animation()

    print(GREEN + "🤖 RuleBot:" + RESET, message)


# ========= USER MESSAGE ========= #

def user():

    return input(CYAN + "\n👤 You: " + RESET)
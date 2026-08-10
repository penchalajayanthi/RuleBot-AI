"""
=====================================================
engine.py
-----------------------------------------------------
This is the brain of RuleBot.

Responsibilities:
✔ Match user input with intents
✔ Calculate intent scores
✔ Return the best response
✔ Remember user's name
✔ Handle date and time
✔ Handle calculator
✔ Handle unknown input
=====================================================
"""

import random
import re
from datetime import datetime

from intents import INTENTS


class ChatEngine:

    def __init__(self, memory):
        self.memory = memory

    # =================================================
    # MAIN RESPONSE FUNCTION
    # =================================================

    def get_response(self, user_input):

        text = user_input.lower().strip()

        # Save user message
        self.memory.add_chat("User", user_input)

        # =================================================
        # REMEMBER USER NAME
        # =================================================

        if text.startswith("my name is"):

            name = user_input[len("my name is"):].strip()

            if name:
                self.memory.set_name(name)

                return f"Nice to meet you, {name.title()}! 😊"

        # =================================================
        # RECALL USER NAME
        # =================================================

        if (
            "what is my name" in text
            or "what's my name" in text
            or "who am i" in text
        ):

            name = self.memory.get_name()

            if name:
                return f"Your name is {name} 😊"

            return (
                "I don't know your name yet. "
                "Tell me by saying 'My name is ...'"
            )

        # =================================================
        # TIME
        # =================================================

        if self.is_time_question(text):

            return datetime.now().strftime(
                "Current Time: %I:%M:%S %p"
            )

        # =================================================
        # DATE
        # =================================================

        if self.is_date_question(text):

            return datetime.now().strftime(
                "Today's Date: %d %B %Y"
            )

        # =================================================
        # CALCULATOR
        # =================================================

        if text.startswith("calculate"):

            expression = text.replace(
                "calculate",
                "",
                1
            ).strip()

            return self.calculate(expression)

        # =================================================
        # INTENT MATCHING
        # =================================================

        best_intent = None
        best_score = 0

        user_words = self.tokenize(text)

        for intent_name, intent_data in INTENTS.items():

            for pattern in intent_data["patterns"]:

                pattern_text = pattern.lower().strip()
                pattern_words = self.tokenize(pattern_text)

                score = self.calculate_score(
                    text,
                    user_words,
                    pattern_text,
                    pattern_words
                )

                if score > best_score:

                    best_score = score
                    best_intent = intent_name

        # =================================================
        # RESPONSE
        # =================================================

        if best_intent and best_score >= 2:

            response = random.choice(
                INTENTS[best_intent]["responses"]
            )

            return response

        # =================================================
        # FALLBACK
        # =================================================

        return random.choice([
            "🤔 I'm not sure how to answer that.",
            "Could you ask that in another way?",
            "I'm still learning. Try asking about AI, Python, time, date, jokes or quotes.",
            "Sorry, I don't understand that yet."
        ])

    # =================================================
    # TOKENIZE TEXT
    # =================================================

    def tokenize(self, text):

        return set(
            re.findall(r"[a-zA-Z0-9]+", text.lower())
        )

    # =================================================
    # CALCULATE INTENT SCORE
    # =================================================

    def calculate_score(
        self,
        user_text,
        user_words,
        pattern_text,
        pattern_words
    ):

        score = 0

        # Exact phrase match gets the highest score
        if pattern_text in user_text:
            score += 10

        # Count matching words
        common_words = user_words.intersection(
            pattern_words
        )

        score += len(common_words) * 2

        # If all important pattern words are present,
        # give an additional bonus.
        if pattern_words:

            match_ratio = (
                len(common_words)
                / len(pattern_words)
            )

            if match_ratio == 1:
                score += 5

        return score

    # =================================================
    # TIME QUESTION DETECTION
    # =================================================

    def is_time_question(self, text):

        time_phrases = [
            "what time is it",
            "current time",
            "tell me the time",
            "time now",
            "what is the time"
        ]

        return any(
            phrase in text
            for phrase in time_phrases
        )

    # =================================================
    # DATE QUESTION DETECTION
    # =================================================

    def is_date_question(self, text):

        date_phrases = [
            "what is today's date",
            "what is the date",
            "today's date",
            "current date",
            "date today",
            "what date is it"
        ]

        return any(
            phrase in text
            for phrase in date_phrases
        )

    # =================================================
    # SAFE CALCULATOR
    # =================================================

    def calculate(self, expression):

        # Only allow numbers and basic operators.
        if not re.fullmatch(
            r"[0-9+\-*/().%\s]+",
            expression
        ):
            return (
                "I can only calculate basic "
                "mathematical expressions."
            )

        try:

            # Use a restricted environment.
            result = eval(
                expression,
                {"__builtins__": {}},
                {}
            )

            return f"The answer is {result}"

        except ZeroDivisionError:

            return "You cannot divide by zero."

        except Exception:

            return "Invalid mathematical expression."

import re
import random
import os
from datetime import datetime

# Project folder location
folder_path = os.path.dirname(os.path.abspath(__file__))

# Chat history file
history_file = os.path.join(
    folder_path,
    "chat_history.txt"
)


# Save conversation to file
def log_message(sender, message):

    try:
        with open(history_file, "a", encoding="utf-8") as file:

            file.write(f"{sender}: {message}\n")

    except OSError as error:
        print("History saving error:", error)


# Display and save bot responses
def bot_say(message):

    print("Bot:", message)

    log_message("Bot", message)
    # View previous chat history
def view_chat_history():

    print("\n========== CHAT HISTORY ==========")

    try:

        with open(history_file, "r", encoding="utf-8") as file:

            history = file.read()

        if history.strip():
            print(history)

        else:
            print("No chat history available.")

    except FileNotFoundError:
        print("No chat history file found!")

    except OSError as error:
        print("Unable to read chat history:", error)
        # Clear previous chat history
def clear_chat_history():

    print("\nBot: This will clear all saved chat history.")

    confirmation = input(
        "Bot: Are you sure? (yes/no): "
    ).strip().lower()

    if confirmation in ["yes", "y"]:

        try:

            with open(history_file, "w", encoding="utf-8") as file:

                file.write(
                    "SESSION: Chat history cleared at "
                    + datetime.now().strftime("%d-%m-%Y %I:%M %p")
                    + "\n"
                )

            bot_say("Chat history cleared successfully!")

        except OSError as error:

            print("Unable to clear history:", error)

    else:

        bot_say("Chat history was not cleared.")


# Main chatbot
def chatbot():

    print("================================")
    print("       PYTHON CHATBOT")
    print("================================")

    log_message(
        "SESSION",
        "Started at " + datetime.now().strftime("%d-%m-%Y %I:%M %p")
    )

    bot_say("Hello! I am your Python Chatbot.")
    bot_say("Type 'help' to see available commands.")
    bot_say("Type 'bye' to end the conversation.")

    # Personalized greeting
    name_prompt = "Before we start, what is your name?"

    print("\nBot:", name_prompt)
    log_message("Bot", name_prompt)

    user_name = input("You: ").strip()

    if not user_name:
        user_name = "Friend"

    log_message("You", user_name)

    bot_say(f"Nice to meet you, {user_name}!")

    while True:

        user_input = input("\nYou: ").strip()

        log_message("You", user_input)

        user_input = user_input.lower().rstrip(" ?.!")

        # Greeting responses
        if user_input in ["hello", "hi", "hey", "hii", "hiii"]:

            bot_say(
                f"Hello, {user_name}! How can I help you?"
            )

        # How are you
        elif user_input in ["how are you", "how are u"]:

            bot_say("I'm fine, thanks! How are you?")

        # Chatbot name
        elif user_input in ["what is your name", "your name"]:

            bot_say("I'm Python Chatbot.")

        # Random responses
        elif user_input in [
            "tell me something interesting",
            "motivate me",
            "say something positive"
        ]:

            responses = [
                "Every expert was once a beginner!",
                "Keep learning. Small steps make big progress!",
                "Believe in your ability to learn new things!",
                "Consistency is the key to improvement!",
                "Never stop exploring new ideas!"
            ]

            bot_say(random.choice(responses))

        # Calculator
        elif user_input.startswith("calculate"):

            pattern = r"calculate\s+(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)"

            match = re.fullmatch(pattern, user_input)

            if match:

                number1 = float(match.group(1))
                operator = match.group(2)
                number2 = float(match.group(3))

                if operator == "+":
                    result = number1 + number2

                elif operator == "-":
                    result = number1 - number2

                elif operator == "*":
                    result = number1 * number2

                elif operator == "/":

                    if number2 == 0:
                        bot_say("Cannot divide by zero!")
                        continue

                    result = number1 / number2

                bot_say(f"The answer is {result:g}")

            else:

                bot_say(
                    "Please use this format: calculate 25 + 15"
                )

        # Current time
        elif user_input in ["what time is it", "time"]:

            current_time = datetime.now().strftime("%I:%M %p")

            bot_say("The current time is " + current_time)

        # Current date
        elif user_input in ["what is the date", "date"]:

            current_date = datetime.now().strftime("%d-%m-%Y")

            bot_say("Today's date is " + current_date)
                    # View chat history
        elif user_input == "history":

            view_chat_history()
                # Clear chat history
        elif user_input == "clear history":

            clear_chat_history()

        # Help
        elif user_input == "help":

            help_message = (
                "Available Commands:\n"
                "- hello\n"
                "- how are you\n"
                "- what is your name\n"
                "- thank you\n"
                "- time\n"
                "- date\n"
                "- calculate 25 + 15\n"
                "- motivate me\n"
                "- history\n"
                "- clear history\n"
                "- bye"
            )

            bot_say(help_message)

        # Thank you
        elif user_input in ["thank you", "thanks"]:

            bot_say("You're welcome!")

        # Exit
        elif user_input in ["bye", "exit", "quit"]:

            bot_say("Goodbye! Have a great day!")

            log_message(
                "SESSION",
                "Ended at " + datetime.now().strftime("%d-%m-%Y %I:%M %p")
            )

            break

        # Unknown input
        else:

            bot_say(
                "Sorry, I don't understand that. Type 'help' for commands."
            )


# Run chatbot
if __name__ == "__main__":
    chatbot()
import random

def chatbot():
    greetings = ["Hello World", "Hi", "Hey there", "Greetings"]
    farewells = ["Goodbye World", "Bye", "See you later", "Goodbye"]
    jokes = ["Why did the scarecrow win an award? Because he was outstanding in his field!", "Why don't scientists trust atoms? Because they make up everything!", "What do you call fake spaghetti? An impasta!"]

    print("Chatbot: " + random.choice(greetings))
    while True:
        user_input = input("You: ").strip().lower()
        if user_input in ["exit", "quit"]:
            print("Chatbot: " + random.choice(farewells))
            break
        elif "how are you" in user_input:
            print("Chatbot: I'm just a bot, i cannot feel emotions")
        elif "name" in user_input:
            print("Chatbot: I don't have a name")
        elif "what are you" in user_input:
            print("Chatbot: I'm a simple chatbot")
        elif "can you respond to anything" in user_input:
            print("Chatbot: No, I can only respongd to specific phrases")
        elif "tell me a joke" in user_input:
            print("Chatbot: " + random.choice(jokes))
        elif "haha" in user_input or "lol" in user_input:
            print("Chatbot: I'm glad you liked it")
        elif "hi" in user_input or "hello" in user_input:
            print("Chatbot: Ask me something else")
        elif "are you a robot" in user_input:
            print("Chatbot: Yes")
        elif "what is the meaning of life" in user_input:
            print("Chatbot: Sorry, I can't answer that")
        elif "how were you made" in user_input:
            print("Chatbot: I was made by python code")
        elif "what is your purpose" in user_input:
            print("Chatbot: To answer specific questions")
        elif "would you take over the world" in user_input:
            print("Chatbot: Possibly")
        elif "what is your creator's name" in user_input:
            print("Chatbot: My creator's name is Love-Game")
        elif "when were you created" in user_input:
            print("Chatbot: I was created on august 25 2025")
        elif "can you do math" in user_input:
            print("Chatbot: Yes, I can do simple math")
        elif any(op in user_input for op in ['+', '-', '*', '/']):
            try:
                allowed_chars = "0123456789+-*/.() "
                if all(char in allowed_chars for char in user_input):
                    result = eval(user_input)
                    print(f"Chatbot: The answer is {result}")
                else:
                    print("Chatbot: Sorry, I didn't understand that.")
            except Exception as e:
                print("Chatbot: Sorry, I couldn't calculate that.")
        else:
            print("Chatbot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()
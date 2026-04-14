import random
class ChatBot:
    def __init__(self):
        self.responses = {
            "hi": "Hello! How can I help you today?",
            "how are you?": "I'm just a bot, but thanks for asking!",
            "bye": "Goodbye! Have a great day!",
            "help": "I'm here to assist you with general inquiries. Just ask!",
        }

    def get_response(self, user_input):
        return self.responses.get(user_input.lower(), "I'm sorry, I don't understand that.")

if __name__ == '__main__':
    bot = ChatBot()
    print("ChatBot: Hi! I'm a chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "bye":
            print(bot.get_response(user_input))
            break
        print("ChatBot:", bot.get_response(user_input))
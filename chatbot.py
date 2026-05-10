from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

bot = ChatBot('CustomerBot')

trainer = ListTrainer(bot)

trainer.train([
    "Hi",
    "Hello! How can I help you?",
    "Hello",
    "Hi there! What can I do for you?",
    "What are your working hours",
    "We are open from 9am to 6pm Monday to Friday.",
    "How can I place an order",
    "You can place an order on our website or call 1800-XXX-XXXX.",
    "How long does delivery take",
    "Delivery usually takes 3 to 5 business days.",
    "How do I return a product",
    "You can return any product within 30 days of purchase.",
    "What payment methods do you accept",
    "We accept credit cards, debit cards, and UPI.",
    "Is cash on delivery available",
    "Yes, cash on delivery is available for selected locations.",
    "Thanks",
    "You are welcome! Let me know if you need anything else.",
    "Bye",
    "Goodbye! Have a great day!"
])

print("Bot is ready! Type 'bye' to exit.")
print()

while True:
    message = input("You: ")
    reply = bot.get_response(message)
    print("Bot:", reply)
    if message.lower() == "bye":
        break



#chatbot ifelse
def chatbot():
    print("Welcome to Customer Support! Type 'bye' to exit.")
    print()

    while True:
        message = input("You: ").lower()

        if "hello" in message or "hi" in message:
            print("Bot: Hello! How can I assist you today?")

        elif "order" in message:
            print("Bot: You can place an order on our website or call 1800-XXX-XXXX.")

        elif "delivery" in message:
            print("Bot: Delivery usually takes 3 to 5 business days.")

        elif "return" in message:
            print("Bot: You can return any product within 30 days of purchase.")

        elif "payment" in message:
            print("Bot: We accept credit cards, debit cards, and UPI.")

        elif "cash" in message:
            print("Bot: Yes, cash on delivery is available for selected locations.")

        elif "hours" in message or "timing" in message:
            print("Bot: We are open from 9am to 6pm, Monday to Friday.")

        elif "thanks" in message or "thank you" in message:
            print("Bot: You are welcome! Is there anything else I can help with?")

        elif "bye" in message:
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I did not understand that. Can you please rephrase?")

chatbot()
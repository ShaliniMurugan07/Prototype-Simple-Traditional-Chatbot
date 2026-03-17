import re
import random
from datetime import datetime

def get_response(user_input):
    user_input = user_input.lower().strip()
    
    # Pattern matching (traditional rule-based approach)
    if re.search(r'\b(hello|hi|hey|good morning|good afternoon)\b', user_input):
        responses = ["Hello! How can I assist you today?", 
                     "Hi there! What’s on your mind?", 
                     "Hey! Great to see you."]
        return random.choice(responses)
        
    elif re.search(r'how are you|how r u', user_input):
        return "I'm a rule-based chatbot, so I'm always running at 100%! How about you?"
        
    elif re.search(r'what is your name|who are you', user_input):
        return "My name is SimpleBot – a classic traditional chatbot built with pattern matching."
        
    elif re.search(r'time|clock|what time is it', user_input):
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
        
    elif re.search(r'weather|how is the weather', user_input):
        return "I don't have live weather data (I'm a traditional chatbot!), but I hope it's sunny where you are!"
        
    elif re.search(r'joke|tell me a joke|funny', user_input):
        jokes = [
            " Because they make up everything!",
            "Why did the scarecrow win an award? Because he was outstanding in his field!",
            "Parallel lines have so much in common... it's a shame they'll never meet."
        ]
        return random.choice(jokes)
        
    elif re.search(r'bye|goodbye|see you|exit', user_input):
        return "Goodbye! It was nice chatting with you. Come back anytime!"
        
    else:
        return "Sorry, I didn't understand that. Try asking about the time, weather, a joke, or just say hello!"

# Main chat loop
print("=== Simple Traditional Chatbot (Rule-Based) ===")
print("Chatbot: Hello! I'm a classic non-LLM chatbot. Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['bye', 'goodbye', 'exit', 'quit']:
        print("Chatbot:", get_response(user_input))
        break
    print("Chatbot:", get_response(user_input))

def start_chatbot():
    print("==================================================")
    print("🤖 DecodeLabs Logic Engine v1.0 - Chatbot Active")
    print("Type 'exit' or 'quit' to terminate the conversation.")
    print("==================================================")
    
    while True:
        raw_input = input('\nYou: ')
        
        clean_input = raw_input.lower().strip()
        
        
        if clean_input in ['exit', 'quit', 'logout']:
            print("Bot: Thank you for your time! Good luck with your internship milestone at DecodeLabs. Goodbye! 👋")
            break  
            
    
        elif clean_input in ['hello', 'hi', 'hey', 'greetings', 'sup']:
            print("Bot: Welcome to the team! How can I assist you with your project architecture today? 🚀")
            
        elif 'project' in clean_input or 'milestone' in clean_input:
            print("Bot: We are currently focused on Project 1: The Rule-Based AI Chatbot phase, mastering control flow and structural logic.")
            
        elif 'criteria' in clean_input or 'qualification' in clean_input or 'unlock' in clean_input:
            print("Bot: To unlock next week's track, you must successfully complete and verify this foundation project.")
            
        elif 'deep learning' in clean_input or 'ai' in clean_input or 'llm' in clean_input:
            print("Bot: This track is strictly about mastering deterministic logic engines before managing probabilistic engines.")
            
        else:
            print("Bot: I didn't quite catch that. Try asking about 'project details', 'qualification criteria', or type 'exit'.")

if __name__ == "__main__":
    start_chatbot()
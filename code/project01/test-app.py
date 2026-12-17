from llm_client import get_llm
from utils.helpers import print_title, print_separator

def main():
    print_title("LangChain Chat Bot")
    llm = get_llm()
    print(f"LLM Loaded successfully: {llm.__class__.__name__}")
    print_separator()
    print("Type 'exit' to quit the chat.")
    
    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() in ["exit", "quit"]:
            break
        
        response = llm.invoke(user_input)
        print(f"\nBot: {response.content[0]['text']}\n")
        
if __name__ == "__main__":
    main()        
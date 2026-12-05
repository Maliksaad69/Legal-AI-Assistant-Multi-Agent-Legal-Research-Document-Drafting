from dotenv import load_dotenv
from Crew import legal_assistant_crew

load_dotenv()

def run(user_input:str):
    """
    Run the legal assistant crew with the provided user input.

    Args:
        user_input (str): The user's legal query.

    Returns:
        str: The response from the legal assistant crew.
    """
    response = legal_assistant_crew.kickoff(inputs={"user_input": user_input})
    
    return response

if __name__ == "__main__":
    user_input = input("Enter your legal query: ")
    response = run(user_input)
    print("Response from Legal Assistant Crew:")
    print(response)
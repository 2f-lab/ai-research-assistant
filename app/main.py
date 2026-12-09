
def get_research_question():
    """Ask the user what they want to research."""

    question = input("What would you like to research? ")

    if not question.strip():
        print("Please enter a valid research question.")
        return None

    return question

def get_name():
    name = input("what is your name: ")
    return name


def main():
    print("================================")
    print("     AI RESEARCH ASSISTANT")
    print("================================")

    name = get_name()
    print(f"\n welcome,{name}")
    
    question = get_research_question()
    


    if question:
        print("\nYour research question:")
        print(question)
        

    


if __name__ == "__main__":
    main()

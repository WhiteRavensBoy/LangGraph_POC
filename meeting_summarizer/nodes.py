from langchain_ollama import ChatOllama


llm = ChatOllama(
    model= "llama3.1:8b",
    temparature=0
)

def summarizer_node(state):
    prompt = f"""
            summarize the following meeting notes.

            {state['transcript']}
            """
    
    response = llm.invoke(prompt)

    return {
        "sumamry": response.content
    }


def action_item_node(state):
    prompt = f"""
    Extract action items for the persons, from:

    {state['transcript']}

    Format:
    Person - Task
    """

    response = llm.invoke(prompt)

    return {
        "action_items": response.content
    }


def decision_node(state):
    prompt = f"""
    Extract decisions made in this meeting:

    {state['transcript']}
    """

    response = llm.invoke(prompt)

    return {
        "decisions": response.content
    }


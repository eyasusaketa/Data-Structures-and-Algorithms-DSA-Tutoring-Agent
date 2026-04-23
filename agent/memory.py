from langchain.memory import ConversationBufferMemory

def get_conversation_memory() -> ConversationBufferMemory:
    """
    Initializes and returns a ConversationBufferMemory instance to
    keep track of the user's interaction history in the session.
    """
    return ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

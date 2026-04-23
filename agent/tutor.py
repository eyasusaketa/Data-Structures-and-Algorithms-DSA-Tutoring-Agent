import os
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain

from utils.logger import setup_logger
from agent.prompts import get_chat_prompt_template
from agent.memory import get_conversation_memory

logger = setup_logger(__name__)

class DSATutor:
    def __init__(self, model_name: str = "gpt-4o-mini"):
        """
        Initializes the DSA Tutor agent with the specified model, 
        sets up the memory, and compiles the Langchain LCEL/Chain.
        """
        logger.info(f"Initializing DSA Tutor with model: {model_name}")
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key or api_key == "your-openai-api-key-here":
            logger.warning("No valid OPENAI_API_KEY found in environment variables.")

        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.2, # Keep it slightly creative but mostly deterministic
            api_key=api_key,
        )
        self.memory = get_conversation_memory()
        self.prompt_template = get_chat_prompt_template()

        # Using the older LLMChain for simplicity with memory, or we can use LCEL.
        # LLMChain is straightforward for integrating ConversationBufferMemory.
        self.chain = LLMChain(
            llm=self.llm,
            prompt=self.prompt_template,
            memory=self.memory,
            verbose=False
        )

    def process_input(self, user_input: str) -> str:
        """
        Takes the user input, passes it through the chain (with memory),
        and returns the AI's Socratic response.
        """
        logger.debug(f"User Input: {user_input}")
        try:
            # We predict using the chain. The memory is automatically handled.
            response = self.chain.predict(input=user_input)
            logger.debug(f"Agent Response: {response}")
            return response
        except Exception as e:
            logger.error(f"Error during LLM generation: {e}", exc_info=True)
            return "I apologize, but I encountered an error processing your request. Please check your API keys and try again."

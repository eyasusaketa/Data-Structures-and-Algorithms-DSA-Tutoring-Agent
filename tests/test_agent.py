import os
from unittest.mock import MagicMock, patch

from agent.tutor import DSATutor
from agent.memory import get_conversation_memory
from agent.prompts import get_chat_prompt_template

def test_memory_initialization():
    memory = get_conversation_memory()
    assert memory.memory_key == "chat_history"
    assert memory.return_messages is True

def test_prompt_template_has_correct_variables():
    template = get_chat_prompt_template()
    assert "chat_history" in template.input_variables
    assert "input" in template.input_variables
    # The system prompt should ensure the tutor acts Socratically
    system_msg = template.messages[0].prompt.template
    assert "Socratic" in system_msg

@patch.dict(os.environ, {"OPENAI_API_KEY": "test-key-for-mock"})
@patch("agent.tutor.LLMChain")
@patch("agent.tutor.ChatOpenAI")
def test_dsa_tutor_initialization(MockChat, MockChain):
    tutor = DSATutor()
    
    # Assert model was constructed with test key
    MockChat.assert_called_once()
    assert MockChat.call_args[1]['api_key'] == "test-key-for-mock"
    assert MockChat.call_args[1]['model'] == "gpt-4o-mini"
    
    # Assert chain was constructed
    MockChain.assert_called_once()

@patch.dict(os.environ, {"OPENAI_API_KEY": "test-key-for-mock"})
@patch("agent.tutor.DSATutor.__init__", return_value=None)
def test_tutor_process_input(MockInit):
    tutor = DSATutor()
    
    # Manually configure the mock chain to avoid actual LLM calls
    tutor.chain = MagicMock()
    tutor.chain.predict.return_value = "What is a linked list, in your own words?"
    
    response = tutor.process_input("hello")
    assert response == "What is a linked list, in your own words?"
    tutor.chain.predict.assert_called_once_with(input="hello")

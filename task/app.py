import asyncio

from task.clients.client import DialClient
from task.clients.custom_client import CustomDialClient
from task.constants import DEFAULT_SYSTEM_PROMPT
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role


async def start(stream: bool) -> None:
    # 1.1. Create DialClient
    # Using gpt-4o as a default deployment name (you can get available deployment_name via 
    # https://ai-proxy.lab.epam.com/openai/models)
    deployment_name = "gpt-4o"
    dial_client = DialClient(deployment_name)
    
    # 1.2. Create CustomDialClient
    custom_dial_client = CustomDialClient(deployment_name)
    
    # For testing, you can switch between clients by uncommenting the one you want to test
    # client = dial_client  # Use DialClient (aidial-client library)
    client = custom_dial_client  # Use CustomDialClient (custom implementation with request/response printing)
    
    # 2. Create Conversation object
    conversation = Conversation()
    
    # 3. Get System prompt from console or use default -> constants.DEFAULT_SYSTEM_PROMPT
    print("Provide System prompt or press 'enter' to continue.")
    system_prompt_input = input("> ").strip()
    
    if system_prompt_input:
        system_prompt = system_prompt_input
        print(f"✓ System prompt set: {system_prompt[:60]}{'...' if len(system_prompt) > 60 else ''}")
    else:
        system_prompt = DEFAULT_SYSTEM_PROMPT
        print(f"✓ Using default system prompt")
    
    # Add system message to conversation
    system_message = Message(role=Role.SYSTEM, content=system_prompt)
    conversation.add_message(system_message)
    
        # 4. Use infinite cycle (while True) and get user message from console
    while True:
        print("\nType your question, '/clear' to reset conversation, or 'exit' to quit.")
        user_input = input("> ").strip()
        
        # 5. If user message is `exit` then stop the loop
        if user_input.lower() == "exit":
            print("Exiting the chat. Goodbye!")
            break
        
        # Handle /clear command to reset conversation
        if user_input.lower() == "/clear":
            conversation = Conversation()
            conversation.add_message(system_message)  # Keep system prompt
            print("✓ Conversation history cleared")
            continue
        
        if not user_input:
            continue
        
        # 6. Add user message to conversation history (role 'user')
        user_message = Message(role=Role.USER, content=user_input)
        conversation.add_message(user_message)
        
        # 7. If `stream` param is true -> call DialClient#stream_completion()
        #    else -> call DialClient#get_completion()
        try:
            print("AI: ", end="", flush=True)
            
            if stream:
                # Streaming completion
                assistant_message = await client.stream_completion(conversation.get_messages())
            else:
                # Regular completion
                assistant_message = client.get_completion(conversation.get_messages())
            
            # 8. Add generated message to history
            conversation.add_message(assistant_message)
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            # Remove the user message if there was an error, so we can retry
            conversation.messages.pop()


asyncio.run(
    start(True)
)

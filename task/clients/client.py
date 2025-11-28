from aidial_client import Dial, AsyncDial

from task.clients.base import BaseClient
from task.constants import DIAL_ENDPOINT
from task.models.message import Message
from task.models.role import Role


class DialClient(BaseClient):

    def __init__(self, deployment_name: str):
        super().__init__(deployment_name)
        # 1. Create Dial client
        self._dial_client = Dial(
            base_url=DIAL_ENDPOINT,
            api_key=self._api_key
        )
        # 2. Create AsyncDial client
        self._async_dial_client = AsyncDial(
            base_url=DIAL_ENDPOINT,
            api_key=self._api_key
        )

    def get_completion(self, messages: list[Message]) -> Message:
        # 1. Create chat completions with client
        # Convert messages to dict format using to_dict() method
        messages_dict = [msg.to_dict() for msg in messages]
        
        # Create chat completion request
        response = self._dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=messages_dict,
            stream=False
        )
        
        # 2. Get content from response, print it and return message with assistant role and content
        # 3. If choices are not present then raise Exception("No choices in response found")
        if not hasattr(response, 'choices') or not response.choices:
            raise Exception("No choices in response found")
        
        # Get the first choice's message content
        content = response.choices[0].message.content
        print(content, end="", flush=True)
        
        # Return message with assistant role and content
        return Message(role=Role.AI, content=content)

    async def stream_completion(self, messages: list[Message]) -> Message:
        # 1. Create chat completions with async client
        # Convert messages to dict format using to_dict() method
        messages_dict = [msg.to_dict() for msg in messages]
        
        # Create streaming chat completion request with stream=True
        stream = await self._async_dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=messages_dict,
            stream=True
        )
        
        # 2. Create array with `contents` name (here we will collect all content chunks)
        contents = []
        
        # 3. Make async loop from `chunks` (from 1st step)
        async for chunk in stream:
            # 4. Print content chunk and collect it contents array
            if hasattr(chunk, 'choices') and chunk.choices:
                delta = chunk.choices[0].delta
                if hasattr(delta, 'content') and delta.content:
                    content_chunk = delta.content
                    print(content_chunk, end="", flush=True)
                    contents.append(content_chunk)
        
        # 5. Print empty row `print()` (it will represent the end of streaming and in console we will print input from a new line)
        print()
        
        # 6. Return Message with assistant role and message collected content
        full_content = "".join(contents)
        return Message(role=Role.AI, content=full_content)

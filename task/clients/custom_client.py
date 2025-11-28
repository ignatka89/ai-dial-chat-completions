import json
import aiohttp
import requests

from task.clients.base import BaseClient
from task.constants import DIAL_ENDPOINT, DEBUG_MODE
from task.models.message import Message
from task.models.role import Role


class CustomDialClient(BaseClient):
    _endpoint: str
    _api_key: str

    def __init__(self, deployment_name: str):
        super().__init__(deployment_name)
        self._endpoint = DIAL_ENDPOINT + f"/openai/deployments/{deployment_name}/chat/completions"

    def get_completion(self, messages: list[Message]) -> Message:
        # Take a look at README.md of how the request and regular response are looks like!
        # 1. Create headers dict with api-key and Content-Type
        headers = {
            "api-key": self._api_key,
            "Content-Type": "application/json"
        }
        
        # 2. Create request_data dictionary with:
        #   - "messages": convert messages list to dict format using msg.to_dict() for each message
        request_data = {
            "messages": [msg.to_dict() for msg in messages]
        }
        
        # Print request for debugging (as per TODO #10)
        print(f"\n[REQUEST] POST {self._endpoint}")
        print(f"[REQUEST HEADERS] {json.dumps(headers, indent=2)}")
        print(f"[REQUEST BODY] {json.dumps(request_data, indent=2)}")
        
        # 3. Make POST request using requests.post() with:
        #   - URL: self._endpoint
        #   - headers: headers from step 1
        #   - json: request_data from step 2
        response = requests.post(
            url=self._endpoint,
            headers=headers,
            json=request_data
        )
        
        # 5. If status code != 200 then raise Exception with format: f"HTTP {response.status_code}: {response.text}"
        if response.status_code != 200:
            raise Exception(f"HTTP {response.status_code}: {response.text}")
        
        # Print response for debugging (as per TODO #10) - only if DEBUG_MODE is enabled
        response_json = response.json()
        if DEBUG_MODE:
            print(f"\n[RESPONSE] {json.dumps(response_json, indent=2)}")
        
        # 4. Get content from response, print it and return message with assistant role and content
        if "choices" not in response_json or not response_json["choices"]:
            raise Exception("No choices in response found")
        
        content = response_json["choices"][0]["message"]["content"]
        print(content, end="", flush=True)
        
        return Message(role=Role.AI, content=content)

    async def stream_completion(self, messages: list[Message]) -> Message:
        # Take a look at README.md of how the request and streamed response chunks are looks like!
        # 1. Create headers dict with api-key and Content-Type
        headers = {
            "api-key": self._api_key,
            "Content-Type": "application/json"
        }
        
        # 2. Create request_data dictionary with:
        #    - "stream": True  (enable streaming)
        #    - "messages": convert messages list to dict format using msg.to_dict() for each message
        request_data = {
            "stream": True,
            "messages": [msg.to_dict() for msg in messages]
        }
        
        # Print request for debugging (as per TODO #10) - only if DEBUG_MODE is enabled
        if DEBUG_MODE:
            print(f"\n[REQUEST] POST {self._endpoint}")
            print(f"[REQUEST HEADERS] {json.dumps(headers, indent=2)}")
            print(f"[REQUEST BODY] {json.dumps(request_data, indent=2)}")
        
        # 3. Create empty list called 'contents' to store content snippets
        contents = []
        
        # 4. Create aiohttp.ClientSession() using 'async with' context manager
        async with aiohttp.ClientSession() as session:
            # 5. Inside session, make POST request using session.post() with:
            #    - URL: self._endpoint
            #    - json: request_data from step 2
            #    - headers: headers from step 1
            #    - Use 'async with' context manager for response
            async with session.post(
                url=self._endpoint,
                json=request_data,
                headers=headers
            ) as response:
                # 6. Get content from chunks (don't forget that chunk start with `data: `, final chunk is `data: [DONE]`)
                # Read the response line by line (SSE format)
                buffer = ""
                async for chunk in response.content.iter_any():
                    buffer += chunk.decode('utf-8')
                    
                    # Process complete lines
                    while '\n' in buffer:
                        line, buffer = buffer.split('\n', 1)
                        line = line.strip()
                        
                        # Skip empty lines
                        if not line:
                            continue
                        
                        # Check if it's the final chunk
                        if line == "data: [DONE]":
                            break
                        
                        # Extract JSON from "data: {...}" format (starts with 'data: ' which is 6 chars)
                        if line.startswith("data: "):
                            json_str = line[6:]  # Skip "data: " prefix
                            content_snippet = self._get_content_snippet(json_str)
                            
                            if content_snippet:
                                # Print chunk and collect it
                                print(content_snippet, end="", flush=True)
                                contents.append(content_snippet)
        
        # Print empty row to represent the end of streaming
        print()
        
        # Print response summary for debugging - only if DEBUG_MODE is enabled
        if DEBUG_MODE:
            print(f"\n[RESPONSE] Stream completed. Total chunks: {len(contents)}")
        
        # Return assistant message with collected content
        full_content = "".join(contents)
        return Message(role=Role.AI, content=full_content)
    
    def _get_content_snippet(self, json_str: str) -> str:
        """
        Parse streaming data chunks and extract content.
        
        Args:
            json_str: JSON string from stream chunk (without "data: " prefix)
        
        Returns:
            Content string from the chunk, or empty string if no content found
        """
        try:
            chunk_data = json.loads(json_str)
            
            # Check if choices exist and have delta content
            if "choices" in chunk_data and chunk_data["choices"]:
                choice = chunk_data["choices"][0]
                if "delta" in choice:
                    delta = choice["delta"]
                    if "content" in delta:
                        return delta["content"]
            
            return ""
        except json.JSONDecodeError:
            # If JSON parsing fails, return empty string
            return ""


"""
Use GPT Series Models
"""

from openai import OpenAI
import time
from typing import Optional


class GPT():
    def __init__(self, model: str, base_url: str, api_key: str):
        self.model_name = model
        self.base_url = base_url
        self.api_key = api_key

        self._init_model()

    def _init_model(self):
        self.client = OpenAI(base_url=self.base_url, api_key=self.api_key)

    def build_prompt(self, question: str) -> list:
        """构建消息提示词"""
        return [
            {
                "role": "user",
                "content": [{"type": "text", "text": question}]
            }
        ]

    def call_gpt_eval(self, message, model_name, retries=10, wait_time=1, temperature=0.0):
        for i in range(retries):
            try:
                result = self.client.chat.completions.create(
                    model=model_name,
                    messages=message,
                    temperature=temperature
                )
                response_message = result.choices[0].message.content
                return response_message
            except Exception as e:
                if i < retries - 1:
                    print(f"Failed to call the API {i+1}/{retries}, will retry after {wait_time} seconds.")
                    print(e)
                    time.sleep(wait_time)
                    continue
                else:
                    print(f"Failed to call the API after {retries} attempts.")
                    print(e)
                    raise

    def inference(self, prompt: str, temperature: float = 0.7) -> str:
        prompt = self.build_prompt(prompt)
        response = self.call_gpt_eval(prompt, self.model_name, temperature=temperature)
        return response

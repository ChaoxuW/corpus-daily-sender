"""
Use Ollama Local Models
"""

import ollama


class Ollama():
    def __init__(self, model: str):
        self.model_name = model

    def inference(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Call local Ollama model
        
        Args:
            prompt: Input prompt
            temperature: Model temperature
            
        Returns:
            Model response
        """
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                stream=False,
                options={
                    "temperature": temperature
                }
            )
            return response.get("response", "")
        except Exception as e:
            print(f"Error calling Ollama model: {e}")
            raise


if __name__ == "__main__":
    # Test Ollama
    model = Ollama("deepseek-r1:7b")
    prompt = "Hello, who are you?"
    response = model.inference(prompt)
    print(response)

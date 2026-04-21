import base64
from openai import AsyncOpenAI

class KimiVisionClient:
    """
    Asynchronous minimalist client for Kimi VLM.
    """
    def __init__(self, api_key, base_url="https://api.siliconflow.cn/v1", model="Pro/moonshotai/Kimi-K2.5"):
        self.client = AsyncOpenAI(api_key=api_key, base_url=base_url)
        self.model = model

    def encode_image(self, image_path):
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

    async def chat_with_vision(self, prompt, image_path, temperature=0.0):
        base64_image = self.encode_image(image_path)
        
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{base64_image}"}
                        },
                    ],
                }
            ],
            temperature=temperature,
            max_tokens=4096
        )
        return response.choices[0].message.content

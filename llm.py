from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

OPENAI_LLM_ENPOINT = os.environ.get('OPENAI_LLM_ENPOINT')
OPENAI_LLM_APIKEY = os.environ.get('OPENAI_LLM_APIKEY')
MODEL = 'THUDM/GLM-4-9B-0414'

PROMPT = "你是一位神秘的讲故事者。一位用户正在聆听一首来自魔法音乐盒的音乐。请创作一个简短、奇思妙想、如梦似幻的故事或诗歌，捕捉这首歌曲所唤起的感受。不超过100字"
llm_client = OpenAI(base_url=OPENAI_LLM_ENPOINT, api_key=OPENAI_LLM_APIKEY)


def dream() -> str:
    completion = llm_client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                'role': 'user',
                'content': PROMPT
            }
        ]
    )
    return completion.choices[0].message.content


if __name__ == "__main__":
    t = dream()

    print(t)

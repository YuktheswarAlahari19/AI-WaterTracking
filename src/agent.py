import os
from dotenv import load_dotenv

from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()

AI_MODE = os.getenv("AI_MODE", "local").lower()
OPENAI_API_KEY = os.getenv("OPENAI_KEY")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


def get_llm():
    if AI_MODE == "local":
        print(f" Using LOCAL Ollama LLM at {OLLAMA_BASE_URL}")
        return ChatOllama(
            model="llama3:8b",
            base_url=OLLAMA_BASE_URL,
            temperature=0.5
        )
    else:
        print(" Using OpenAI LLM")
        return ChatOpenAI(
            api_key=OPENAI_API_KEY, # type: ignore
            model="gpt-4o-mini",
            temperature=0.5
        )


llm = get_llm()



class WaterIntakeAgent:
    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):
        prompt = f"""
        you are a hydration assistant, The user has consumed {intake_ml}ml of water today.
        provide a hydration status and suggest if they need to drink more water . 
        Keep it Concise"""

        response = llm.invoke([HumanMessage(content = prompt)])
        return response.content

if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake = 1500
    feedback = agent.analyze_intake(intake)
    print(f"Hydration Analysis:", {feedback})  # type: ignore
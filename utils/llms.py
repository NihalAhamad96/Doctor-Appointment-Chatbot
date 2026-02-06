import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()
# api_key = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY=os.getenv("GROQ_API_KEY")
#os.environ["OPENAI_API_KEY"]=OPENAI_API_KEY

class LLMModel:
    def __init__(self, model_name="moonshotai/kimi-k2-instruct"):
        if not model_name:
            raise ValueError("Model is not defined.")
        self.model_name = model_name
        self.api_key = os.getenv("GROQ_API_KEY") 
        self.api_base = "https://api.groq.com/openai/v1"

        self.openai_model = ChatOpenAI(
            model=self.model_name,
            openai_api_key=self.api_key,
            openai_api_base=self.api_base,
            temperature=0.7  # Optional
        )
        
    def get_model(self):
        return self.openai_model

if __name__ == "__main__":
    llm_instance = LLMModel()  
    llm_model = llm_instance.get_model()
    response=llm_model.invoke("I love You")

    print(response)
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from prompts import feedback_prompt
from schemas import StructuredOutput
load_dotenv()


model = ChatGroq(model="qwen/qwen3.8-27b")
chat_History =[]
structured_llm = model.with_structured_output(
    StructuredOutput
)

# Create chain
chain = feedback_prompt | structured_llm
user_input = input("You: ")
result = chain.invoke(user_input)





if __name__ == "__main__":
    print(result.model_dump_json(indent=4))
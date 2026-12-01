
from langchain_groq import ChatGroq
from dotenv import load_dotenv

from prompts import feedback_prompt
from schemas import StructuredOutput

load_dotenv()


model = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0
)

structured_llm = model.with_structured_output(
    StructuredOutput
)

# Create chain
chain = feedback_prompt | structured_llm


def analyze_feedback(user_input: str):

    result = chain.invoke({
        "feedback": user_input
    })

    return result


if __name__ == "__main__":

    user_input = input("You: ")

    result = analyze_feedback(user_input)

    print(result.model_dump_json(indent=4))

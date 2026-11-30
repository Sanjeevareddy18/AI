from langchain_core.prompts import  ChatPromptTemplate


feedback_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert customer feedback analyst.

        Analyze customer feedback and extract:
        1. Sentiment
        2. Customer name
        3. Service
        4. Positive points
        5. Negative points
        6. Priority
        7. Recommended action

        Do not invent customer details.
        If customer name is unavailable, return null.
        Follow the provided output schema.
        """
    ),
    (
        "human",
        "Analyze this feedback:\n{feedback}"
    )
])
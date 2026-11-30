from pydantic import BaseModel, Field
from typing import Literal, Optional, List

class StructuredOutput(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"] = Field( description="The sentiment of the text")
    customer_name : Optional[str] = None
    service: str = Field( description ='The service provided to the customer')
    positive_points : List[str] = Field(description='The positive points mentioned by the customer')
    negative_points : List[str] = Field(description='The negative points mentioned by the customer')
    priority: Literal["Low","medium","High"] = Field(description = "The priority level of the feedback")
    recommended_action: Optional[str] = Field(description="The recommended action based on the feedback")


from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

from config.settings import GOOGLE_API_KEY, GEMINI_MODEL
from models.schemas import QualificationResult
from prompts.qualification_prompt import SYSTEM_PROMPT, HUMAN_PROMPT


def qualify_lead(lead_data: dict, research: str) -> QualificationResult:
    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=0,
    )
    structured_llm = llm.with_structured_output(QualificationResult)

    human_msg = HUMAN_PROMPT.format(
        company=lead_data["company"],
        website=lead_data["website"],
        service=lead_data["service"],
        budget=lead_data["budget"],
        goal=lead_data["goal"],
        research=research,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=human_msg),
    ]

    result = structured_llm.invoke(messages)
    return result

from utils.validators import validate_lead_input
from services.research_service import research_company
from services.qualification_service import qualify_lead
from database.repository import save_lead


class LeadServiceError(Exception):
    pass


class ValidationError(LeadServiceError):
    pass


class ResearchError(LeadServiceError):
    pass


class QualificationError(LeadServiceError):
    pass


class DatabaseError(LeadServiceError):
    pass


def process_lead(lead_data: dict) -> dict:
    errors = validate_lead_input(lead_data)
    if errors:
        raise ValidationError("; ".join(errors))

    try:
        research = research_company(lead_data["company"], lead_data["website"])
    except Exception as e:
        raise ResearchError(f"Company research failed: {e}")

    try:
        result = qualify_lead(lead_data, research)
    except Exception as e:
        raise QualificationError(f"Qualification failed: {e}")

    result_dict = result.model_dump()
    result_dict["qualification"] = result_dict["qualification"].value

    try:
        save_lead(lead_data, result_dict)
    except Exception as e:
        raise DatabaseError(f"Failed to save lead: {e}")

    return result_dict

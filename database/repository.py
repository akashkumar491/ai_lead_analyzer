import json
from database.database import SessionLocal, Lead


def save_lead(lead_data: dict, result: dict) -> Lead:
    session = SessionLocal()
    try:
        lead = Lead(
            company=lead_data["company"],
            website=lead_data["website"],
            service=lead_data["service"],
            budget=lead_data["budget"],
            goal=lead_data["goal"],
            qualification=result["qualification"],
            reasoning=result["reasoning"],
            missing_information=json.dumps(result["missing_information"]),
            next_best_action=result["next_best_action"],
        )
        session.add(lead)
        session.commit()
        session.refresh(lead)
        return lead
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_leads(limit: int = 10) -> list[dict]:
    session = SessionLocal()
    try:
        leads = session.query(Lead).order_by(Lead.created_at.desc()).limit(limit).all()
        return [
            {
                "id": l.id,
                "company": l.company,
                "website": l.website,
                "service": l.service,
                "budget": l.budget,
                "goal": l.goal,
                "qualification": l.qualification,
                "reasoning": l.reasoning,
                "missing_information": json.loads(l.missing_information),
                "next_best_action": l.next_best_action,
                "created_at": l.created_at.isoformat(),
            }
            for l in leads
        ]
    finally:
        session.close()

import streamlit as st
from database.database import init_db
from services.lead_service import (
    process_lead,
    ValidationError,
    ResearchError,
    QualificationError,
    DatabaseError,
)
from database.repository import get_leads

init_db()

st.set_page_config(page_title="AI Lead Qualifier", page_icon="", layout="centered")
st.title("AI Lead Qualification Tool")

with st.form("lead_form", clear_on_submit=True):
    st.subheader("Lead Information")
    company = st.text_input("Company Name", placeholder="Acme Corp")
    website = st.text_input("Website URL", placeholder="https://acme.com")
    service = st.text_input("Service Required", placeholder="Cloud migration")
    budget = st.text_input("Budget", placeholder="$50,000 - $100,000")
    goal = st.text_area("Business Goal", placeholder="Reduce infrastructure costs by 40%")
    submitted = st.form_submit_button("Qualify Lead")

if submitted:
    lead_data = {
        "company": company,
        "website": website,
        "service": service,
        "budget": budget,
        "goal": goal,
    }

    try:
        with st.spinner("Researching company..."):
            result = process_lead(lead_data)

        st.success("Qualification complete!")

        qual = result["qualification"]
        if qual == "HIGH":
            st.markdown(f"### Qualification: :green[{qual}]")
        elif qual == "MEDIUM":
            st.markdown(f"### Qualification: :orange[{qual}]")
        else:
            st.markdown(f"### Qualification: :red[{qual}]")

        st.markdown("**Reasoning:**")
        st.write(result["reasoning"])

        st.markdown("**Missing Information:**")
        for item in result["missing_information"]:
            st.markdown(f"- {item}")

        st.markdown("**Next Best Action:**")
        st.write(result["next_best_action"])

    except ValidationError as e:
        st.error(str(e))
    except ResearchError as e:
        st.error(str(e))
    except QualificationError as e:
        st.error(str(e))
    except DatabaseError as e:
        st.error(str(e))
    except Exception as e:
        st.error("An unexpected error occurred. Please try again.")

st.divider()
st.subheader("Recent Qualifications")

leads = get_leads(limit=5)
if not leads:
    st.info("No qualified leads yet.")
else:
    for lead in leads:
        qual = lead["qualification"]
        with st.expander(f"{lead['company']} — {qual}"):
            st.markdown(f"**Service:** {lead['service']}")
            st.markdown(f"**Budget:** {lead['budget']}")
            st.markdown(f"**Goal:** {lead['goal']}")
            st.markdown(f"**Reasoning:** {lead['reasoning']}")
            st.markdown(f"**Missing:** {', '.join(lead['missing_information']) or 'None'}")
            st.markdown(f"**Next Action:** {lead['next_best_action']}")

import requests
import streamlit as st

API_URL = "http://localhost:8000/api/v1"

st.set_page_config(page_title="AI Test Case Generator", layout="wide")
st.title("AI Test Case Generator")
st.caption("Convert requirements into structured test suites with coverage and risk scoring")

with st.sidebar:
    st.header("Settings")
    api_url = st.text_input("API URL", value=API_URL)

title = st.text_input("Requirement title", value="User login feature")
requirement_text = st.text_area(
    "Requirement / user story",
    height=200,
    placeholder="As a user, I want to log in with email and password so that I can access my account.",
)

if st.button("Generate test cases", type="primary"):
    if not requirement_text.strip():
        st.error("Please enter requirement text.")
    else:
        with st.spinner("Generating..."):
            response = requests.post(
                f"{api_url}/requirements/generate",
                json={"text": requirement_text, "title": title},
                timeout=120,
            )
            if response.status_code != 200:
                st.error(f"API error: {response.text}")
            else:
                data = response.json()
                st.session_state["result"] = data
                st.success(f"Generated {len(data['test_suite']['test_cases'])} test cases")

if "result" in st.session_state:
    data = st.session_state["result"]
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Coverage matrix")
        st.json(data["coverage_matrix"])
    with col2:
        st.subheader("Test cases")
        for tc in data["test_suite"]["test_cases"]:
            with st.expander(f"[{tc['test_type']}] {tc['title']} (risk: {tc['risk_score']})"):
                st.write("**Steps:**")
                for step in tc["steps"]:
                    st.write(f"- {step}")
                st.write(f"**Expected:** {tc['expected_result']}")

    if st.button("Export to Excel"):
        export_resp = requests.post(
            f"{api_url}/export/excel",
            json={"test_cases": data["test_suite"]["test_cases"]},
        )
        if export_resp.status_code == 200:
            st.download_button(
                "Download test_cases.xlsx",
                data=export_resp.content,
                file_name="test_cases.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )

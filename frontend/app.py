
import os
import sys
import tempfile
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from backend.services.report_pipeline import process_medical_report


st.set_page_config(
    page_title="MediPath AI",
    page_icon="🩺",
    layout="wide"
)


st.title("🩺 MediPath AI")
st.subheader("Understand your medical reports in simple language")

st.markdown(
    """
    Upload a medical report to extract its test results,
    compare values with the reference ranges printed in the report,
    and receive simple educational explanations.
    """
)

st.warning(
    "MediPath AI is an educational assistant, not a medical diagnostic "
    "tool. It cannot replace a qualified healthcare professional."
)

st.info(
    "Development version: use synthetic or de-identified sample reports. "
    "Do not upload identifiable patient records."
)

uploaded_file = st.file_uploader(
    "Upload your medical report (PDF)",
    type=["pdf"],
    help="For this version, upload a text-based PDF."
)

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > 10 * 1024 * 1024:
        st.error("Please upload a PDF smaller than 10 MB.")

    elif not file_bytes.startswith(b"%PDF-"):
        st.error("The uploaded file does not appear to be a valid PDF.")

    else:
        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("Analyze Medical Report", type="primary"):

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    suffix=".pdf",
                    delete=False
                ) as temp_file:
                    temp_file.write(file_bytes)
                    temp_path = temp_file.name

                with st.spinner(
                    "MediPath AI is processing your report..."
                ):
                    result = process_medical_report(temp_path)

                st.session_state["medical_result"] = result

                st.success("Report processing completed!")

            except Exception as error:
                st.error(f"Unable to process the report: {error}")

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


result = st.session_state.get("medical_result")

if result:

    st.divider()

    st.header("Report Analysis")

    st.write(
        "**Report type:**",
        result.get("report_type") or "Not identified"
    )

    explanation = result.get("explanation", {})

    st.subheader("Simple Report Summary")

    st.write(
        explanation.get(
            "report_summary",
            "No summary was generated."
        )
    )

    st.divider()

    st.subheader("Extracted Test Results")

    observations = result.get("observations", [])
    analysis = result.get("analysis", [])

    analysis_by_name = {
        item["test_name"]: item
        for item in analysis
    }

    explanations_by_name = {
        item["test_name"]: item
        for item in explanation.get("observations", [])
    }

    if not observations:
        st.info("No medical observations were extracted.")

    for observation in observations:

        test_name = observation["test_name"]

        comparison = analysis_by_name.get(test_name, {})
        test_explanation = explanations_by_name.get(test_name, {})

        with st.expander(test_name, expanded=True):

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Reported value**")
                st.write(
                    f"{observation.get('value') or 'Not extracted'} "
                    f"{observation.get('unit') or ''}"
                )

                st.write("**Reference range**")
                st.write(
                    observation.get("reference_range") or "Not provided"
                )

            with col2:
                st.write("**Comparison with report range**")
                st.write(
                    comparison.get("status", "Not assessed")
                )

                st.write("**Original report flag**")
                st.write(
                    observation.get("report_flag") or "No flag extracted"
                )

            if observation.get("needs_verification"):
                st.warning(
                    "This extracted result needs manual verification "
                    "against the original report."
                )

            st.write("**What this test measures**")
            st.write(
                test_explanation.get(
                    "simple_explanation",
                    "Explanation unavailable."
                )
            )

            st.write("**Understanding this result**")
            st.write(
                test_explanation.get(
                    "result_context",
                    comparison.get("explanation", "Not assessed.")
                )
            )

            st.write("**What to discuss with your doctor**")
            st.write(
                test_explanation.get(
                    "doctor_discussion_note",
                    "Ask your healthcare professional to interpret this result."
                )
            )

            st.caption(
                f"Source text: {observation.get('source_text', 'Not available')}"
            )

    warnings = result.get("extraction_warnings", [])

    if warnings:
        st.divider()
        st.subheader("Extraction Warnings")

        for warning in warnings:
            st.warning(warning)

    st.divider()

    st.subheader("Questions to Ask Your Doctor")

    questions = explanation.get("doctor_questions", [])

    if questions:
        for index, question in enumerate(questions, start=1):
            st.write(f"{index}. {question}")
    else:
        st.write(
            "Ask your healthcare professional to explain any results "
            "you are unsure about."
        )

    st.divider()

    st.info(
        explanation.get(
            "safety_note",
            "This report explanation is educational and is not a diagnosis."
        )
    )

    if st.button("Clear displayed report"):
        st.session_state.pop("medical_result", None)
        st.rerun()

st.caption("MediPath AI | AI-powered medical report understanding")

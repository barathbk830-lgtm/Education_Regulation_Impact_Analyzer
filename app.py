import streamlit as st

from utils.pdf_extractor import extract_text_from_pdf
from utils.text_cleaner import clean_text

from utils.gemini_helper import (
    generate_full_analysis,
    classify_topic,
    generate_risk_scores
)

from utils.report_generator import (
    create_pdf_report
)

from utils.url_extractor import (
    extract_text_from_url
)

st.set_page_config(
    page_title="ERIA",
    page_icon="🎓",
    layout="wide"
)

st.title(
    "🎓 Education Regulation Impact Analyzer (ERIA)"
)

# ----------------------------------
# Input Selection
# ----------------------------------

input_type = st.radio(
    "Choose Input Type",
    [
        "PDF Upload",
        "URL Analysis"
    ]
)

uploaded_file = None
url_input = None

if input_type == "PDF Upload":

    uploaded_file = st.file_uploader(
        "Upload Regulation PDF",
        type=["pdf"]
    )

else:

    url_input = st.text_input(
        "Paste Official Regulation URL"
    )

# ----------------------------------
# Main Processing
# ----------------------------------

if uploaded_file or url_input:

    if uploaded_file:

        st.success(
            f"Uploaded: {uploaded_file.name}"
        )

        raw_text = extract_text_from_pdf(
            uploaded_file
        )

    else:

        st.success(
            "URL Loaded Successfully"
        )

        raw_text = extract_text_from_url(
            url_input
        )

    extracted_text = clean_text(
        raw_text
    )

    st.subheader(
        "Extracted Text"
    )

    st.text_area(
        "Content",
        extracted_text,
        height=400
    )

    # ----------------------------------
    # Topic Classification
    # ----------------------------------

    topic = classify_topic(
        extracted_text[:5000]
    )

    st.success(
        f"🎯 Detected Category: {topic}"
    )

    # ----------------------------------
    # Analysis Button
    # ----------------------------------

    if st.button(
        "Generate Full Analysis"
    ):

        with st.spinner(
            "Analyzing Regulation..."
        ):

            analysis = generate_full_analysis(
                extracted_text[:15000]
            )

            st.subheader(
                "Full AI Analysis"
            )

            st.markdown(
                analysis
            )

            # ----------------------------------
            # Stakeholder Overview
            # ----------------------------------

            st.subheader(
                "Stakeholder Overview"
            )

            col1, col2 = st.columns(2)

            with col1:

                st.info(
                    """
👨‍🎓 Students

• Understand admissions
• Scholarships
• Examinations
• Curriculum changes
• Academic opportunities
"""
                )

            with col2:

                st.info(
                    """
👨‍🏫 Faculty

• Teaching guidelines
• Research policies
• Accreditation standards
• Promotion criteria
"""
                )

            col3, col4 = st.columns(2)

            with col3:

                st.success(
                    """
🏫 Institutions

• Compliance requirements
• Accreditation readiness
• Governance improvements
• Strategic planning
"""
                )

            with col4:

                st.warning(
                    """
👨‍💼 Administrators

• Resource allocation
• Policy implementation
• Academic planning
• Decision making
"""
                )

            # ----------------------------------
            # Dynamic Risk Dashboard
            # ----------------------------------

            st.subheader(
                "Risk Score Dashboard"
            )

            risk_text = generate_risk_scores(
                extracted_text[:8000]
            )

            compliance = "5"
            academic = "5"
            operational = "5"

            for line in risk_text.split("\n"):

                if "Compliance:" in line:

                    compliance = (
                        line.split(":")[1]
                        .strip()
                    )

                elif "Academic:" in line:

                    academic = (
                        line.split(":")[1]
                        .strip()
                    )

                elif "Operational:" in line:

                    operational = (
                        line.split(":")[1]
                        .strip()
                    )

            risk_col1, risk_col2, risk_col3 = st.columns(3)

            with risk_col1:

                st.metric(
                    label="Compliance Risk",
                    value=f"{compliance}/10"
                )

            with risk_col2:

                st.metric(
                    label="Academic Risk",
                    value=f"{academic}/10"
                )

            with risk_col3:

                st.metric(
                    label="Operational Risk",
                    value=f"{operational}/10"
                )

            # ----------------------------------
            # PDF Download
            # ----------------------------------

            pdf_path = create_pdf_report(
                analysis,
                "ERIA_Report.pdf"
            )

            with open(
                pdf_path,
                "rb"
            ) as file:

                st.download_button(
                    label="📄 Download PDF Report",
                    data=file,
                    file_name="ERIA_Report.pdf",
                    mime="application/pdf"
                )
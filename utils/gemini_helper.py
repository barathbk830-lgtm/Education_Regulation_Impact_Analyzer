import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv(dotenv_path=".env")

api_key = os.getenv("GEMINI_API_KEY")

print("API KEY FOUND:", api_key is not None)

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


def classify_topic(text):

    prompt = f"""
    You are an education policy expert.

    Identify the most suitable category.

    Categories:
    - Accreditation
    - Scholarship
    - Curriculum
    - Faculty Policy
    - Examination
    - Admissions
    - General Education Policy

    Document:

    {text}

    Return ONLY the category name.
    """

    response = model.generate_content(prompt)

    return response.text.strip()


def generate_risk_scores(text):

    prompt = f"""
    You are an education policy risk analyst.

    Analyze the regulation and provide scores.

    Return ONLY in this exact format:

    Compliance: 7
    Academic: 5
    Operational: 8

    Document:

    {text}
    """

    response = model.generate_content(prompt)

    return response.text.strip()


def generate_full_analysis(text):

    prompt = f"""
    You are a Senior Education Policy Analyst.

    Analyze the following education regulation.

    Regulation:

    {text}

    Give output in this format:

    ## Executive Summary

    ## Main Objective

    ## Stakeholder Analysis
    - Students
    - Faculty
    - Institutions
    - Administrators

    ## Impact Analysis
    - Short Term (0-1 year)
    - Medium Term (1-5 years)
    - Long Term (5+ years)

    ## Risk Analysis
    - Compliance Risks
    - Academic Risks
    - Operational Risks

    ## Recommendations

    Keep language simple and beginner-friendly.
    """

    response = model.generate_content(prompt)

    return response.text
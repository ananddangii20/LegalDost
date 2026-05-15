from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME
import json
import re


def _get_client():
    if not GROQ_API_KEY or GROQ_API_KEY == "YOUR_API_KEY":
        raise ValueError(
            "Invalid API key. Set GROQ_API_KEY as an environment variable."
        )
    return Groq(api_key=GROQ_API_KEY)

def clean_json_response(text):
    # Remove ```json ``` or ``` wrappers
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # Remove extra whitespace
    text = text.strip()

    return text


def analyze_contract_with_llm(text):
    prompt = f"""
You are a legal AI assistant.

STRICT RULES:
- Return ONLY valid JSON
- Do NOT use ```json or markdown
- Do NOT add explanation

Format:
{{
  "clauses": ["..."],
  "risks": ["..."],
  "summary": "...",
  "risk_score": 0
}}

Contract:
{text[:4000]}
"""

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        raw_output = response.choices[0].message.content

        # Normalize model output to a strict JSON payload.
        cleaned = clean_json_response(raw_output)
        return json.loads(cleaned)

    except Exception as e:
        return {
            "clauses": [],
            "risks": [f"Analysis failed: {str(e)}"],
            "summary": "Could not parse structured response from LLM.",
            "risk_score": 0
        }

def analyze_contract(text):
    return analyze_contract_with_llm(text)


def compare_playbook(contract, playbook):
    prompt = f"""
    Compare contract with playbook and list mismatches:

    CONTRACT:
    {contract[:2000]}

    PLAYBOOK:
    {playbook[:2000]}
    """

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )

        return [response.choices[0].message.content]
    except Exception as e:
        return [f"Playbook comparison failed: {str(e)}"]


def chat_with_contract(text, question):
    prompt = f"""
    Answer based on this contract:

    {text[:3000]}

    Question: {question}
    """

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"Chat failed: {str(e)}"
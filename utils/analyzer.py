from utils.pdf_parser import extract_text
from utils.llm import analyze_contract, compare_playbook

def process_contract(contract_file, playbook_file=None):
    contract_text = extract_text(contract_file)

    analysis = analyze_contract(contract_text)

    playbook_diff = []
    if playbook_file:
        playbook_text = extract_text(playbook_file)
        playbook_diff = compare_playbook(contract_text, playbook_text)

    return {
        "summary": analysis.get("summary", ""),
        "risks": analysis.get("risks", []),
        "clauses": analysis.get("clauses", []),
        "risk_score": analysis.get("risk_score", 0),
        "playbook_diff": playbook_diff
    }
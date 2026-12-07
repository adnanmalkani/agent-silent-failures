from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PROMPTS = ROOT / "prompts"
LABELS = ROOT / "labels"
RESULTS = ROOT / "results"

SAMPLE_IDS = DATA / "sample_ids.json"
SAMPLE_QUESTIONS = DATA / "sample_questions.jsonl"
ANSWER_CATEGORIES = DATA / "answer_categories.json"
C4_PLAN = DATA / "c4_plan.json"
SYSTEM_PROMPT = PROMPTS / "system.txt"
CHECKER_PROMPT = PROMPTS / "checker.txt"
CHECKER_RETRY = PROMPTS / "checker_retry.txt"
ABSTAIN_PATTERNS = LABELS / "abstain_patterns.txt"


def read_prompt(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()

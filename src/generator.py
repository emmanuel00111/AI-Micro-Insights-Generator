import os
import datetime
import random

from src.model import generate_insight
from src.categories import CATEGORIES


def load_prompt_template() -> str:
    path = os.path.join("data", "prompts", "general.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(category: str) -> str:
    template = load_prompt_template()
    return template.replace("{{category}}", category)


def save_insight(category: str, insight: str) -> str:
    """
    Saves the generated insight into outputs/daily/YYYY-MM-DD.md
    and returns the file path.
    """
    # Ensure output directory exists
    output_dir = os.path.join("outputs", "daily")
    os.makedirs(output_dir, exist_ok=True)

    today = datetime.date.today().isoformat()
    filename = f"{today}.md"
    path = os.path.join(output_dir, filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# {category} – {today}\n\n")
        f.write(insight + "\n")

    return path


def run_daily():
    category = random.choice(CATEGORIES)
    prompt = build_prompt(category)
    insight = generate_insight(prompt)

    file_path = save_insight(category, insight)
    print(f"Generated insight for category '{category}' and saved to {file_path}")


if __name__ == "__main__":
    run_daily()

import json
import pandas as pd

INPUT_FILE = "candidates.jsonl"
OUTPUT_FILE = "submission.csv"

CORE_AI_SKILLS = {
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "llm",
    "large language models",
    "nlp",
    "natural language processing",
    "rag",
    "retrieval augmented generation",
    "retrieval systems",
    "embeddings",
    "ranking systems",
    "recommendation systems",
    "generative ai",
    "transformers"
}

TECH_SKILLS = {
    "python",
    "pytorch",
    "tensorflow",
    "langchain",
    "vector database",
    "faiss",
    "pinecone",
    "spark",
    "airflow",
    "aws",
    "gcp",
    "azure",
    "docker",
    "kubernetes",
    "mlops"
}


def normalize_skills(skills):
    cleaned = []

    for skill in skills:
        if isinstance(skill, dict):
            value = skill.get("name", "")
        else:
            value = str(skill)

        cleaned.append(value.lower().strip())

    return cleaned


def score_skills(candidate):
    skills = normalize_skills(candidate.get("skills", []))

    score = 0

    for skill in skills:
        if skill in CORE_AI_SKILLS:
            score += 8

        elif skill in TECH_SKILLS:
            score += 4

    return min(score, 40)


def score_experience(candidate):
    profile = candidate.get("profile", {})

    years = profile.get("years_of_experience", 0)

    if 5 <= years <= 9:
        return 20

    if 4 <= years <= 12:
        return 15

    if years >= 2:
        return 10

    return 5


def score_profile(candidate):
    profile = candidate.get("profile", {})

    headline = str(profile.get("headline", "")).lower()
    summary = str(profile.get("summary", "")).lower()

    keywords = [
        "ai",
        "ml",
        "machine learning",
        "llm",
        "nlp",
        "retrieval",
        "rag",
        "embedding",
        "recommendation"
    ]

    score = 0

    for word in keywords:
        if word in headline:
            score += 2

        if word in summary:
            score += 2

    return min(score, 15)


def score_redrob(candidate):
    signals = candidate.get("redrob_signals", {})

    score = 0

    score += min(
        signals.get("github_activity_score", 0) / 10,
        10
    )

    score += min(
        signals.get("recruiter_response_rate", 0) * 5,
        5
    )

    score += min(
        signals.get("interview_completion_rate", 0) * 5,
        5
    )

    score += min(
        signals.get("saved_by_recruiters_30d", 0) / 2,
        5
    )

    score += min(
        signals.get("search_appearance_30d", 0) / 20,
        5
    )

    return score


def score_availability(candidate):
    signals = candidate.get("redrob_signals", {})

    score = 0

    if signals.get("open_to_work_flag"):
        score += 3

    if signals.get("willing_to_relocate"):
        score += 3

    notice_period = signals.get("notice_period_days", 90)

    if notice_period <= 30:
        score += 4

    elif notice_period <= 60:
        score += 2

    return score


def calculate_score(candidate):
    total = 0

    total += score_skills(candidate)
    total += score_experience(candidate)
    total += score_profile(candidate)
    total += score_redrob(candidate)
    total += score_availability(candidate)

    return round(total, 2)


def generate_reason(candidate):
    profile = candidate.get("profile", {})
    skills = normalize_skills(candidate.get("skills", []))

    top_skills = skills[:5]

    return (
        f"{profile.get('years_of_experience', 0)} years experience | "
        f"Skills: {', '.join(top_skills)}"
    )


def load_candidates(path):
    candidates = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                candidates.append(json.loads(line))

    return candidates


def main():
    candidates = load_candidates(INPUT_FILE)

    ranked = []

    for candidate in candidates:

        score = calculate_score(candidate)

        ranked.append(
            {
                "candidate_id": candidate["candidate_id"],
                "score": score,
                "reasoning": generate_reason(candidate)
            }
        )

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    top_100 = ranked[:100]

    for index, candidate in enumerate(top_100, start=1):
        candidate["rank"] = index

    submission = pd.DataFrame(top_100)

    submission = submission[
        [
            "candidate_id",
            "rank",
            "score",
            "reasoning"
        ]
    ]

    submission.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("Submission file created successfully.")
    print(f"Top candidates saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
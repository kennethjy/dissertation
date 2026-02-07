import csv
import random


def distribute_multi_answers(tallies, num_respondents):
    """
    Distribute answers for a multi-select question.
    Guarantees:
      - each respondent gets at least ONE answer
      - no duplicate answers per respondent
      - all tallies are satisfied
    """

    total_answers = sum(tallies.values())

    if total_answers < num_respondents:
        raise ValueError(
            "Not enough tallies to ensure at least one answer per respondent."
        )

    # Expand answer pool: ["A", "A", "A", "B", "B", ...]
    answer_pool = []
    for answer, count in tallies.items():
        answer_pool.extend([answer] * count)

    random.shuffle(answer_pool)

    # Prepare respondent buckets (sets to prevent duplicates)
    respondents = [set() for _ in range(num_respondents)]

    # ----------------------------------------------------
    # STEP 1: Ensure each respondent gets at least one answer
    # ----------------------------------------------------
    for i in range(num_respondents):
        # Pop an answer and assign it
        if not answer_pool:
            raise RuntimeError("Ran out of answers during mandatory assignment.")
        ans = answer_pool.pop()
        respondents[i].add(ans)

    # ----------------------------------------------------
    # STEP 2: Distribute remaining answers to random respondents
    # ----------------------------------------------------
    for ans in answer_pool:
        attempts = 0
        while attempts < num_respondents * 2:
            idx = random.randrange(num_respondents)
            if ans not in respondents[idx]:
                respondents[idx].add(ans)
                break
            attempts += 1
        else:
            raise RuntimeError(
                f"Could not assign answer '{ans}' without duplication."
            )

    # Convert to comma-separated strings
    return [", ".join(sorted(r)) for r in respondents]



def distribute_single_answer(tallies, num_respondents):
    """Distribute single-answer tallies normally."""
    total = sum(tallies.values())
    if total != num_respondents:
        raise ValueError("Single-answer question must total respondents exactly.")

    answers = []
    for ans, count in tallies.items():
        answers.extend([ans] * count)
    random.shuffle(answers)
    return answers



def generate_survey_csv(questions, num_respondents, filename="survey_output.csv"):
    """Routes each question to single- or multi-answer handling."""
    results = {}

    for qname, tallies in questions.items():
        total = sum(tallies.values())

        if total == num_respondents:
            # Single-answer question
            results[qname] = distribute_single_answer(tallies, num_respondents)

        elif total > num_respondents:
            # Multi-answer question
            results[qname] = distribute_multi_answers(tallies, num_respondents)

        else:
            raise ValueError(
                f"Question {qname} has tallies < respondents — cannot ensure at least one answer."
            )

    # Write CSV
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        header = ["respondent_id"] + list(questions.keys())
        writer.writerow(header)

        for i in range(num_respondents):
            row = [i + 1]
            for qname in questions:
                row.append(results[qname][i])
            writer.writerow(row)

    print("CSV written:", filename)

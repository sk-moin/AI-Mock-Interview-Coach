import json
from crewai import Task, Crew
from agents import interviewer, evaluator, coach

# Load prompts
def load_prompt(path):
    with open(path, "r") as f:
        return f.read()


INTERVIEWER_PROMPT = load_prompt("prompts/interviewer.txt")
EVALUATOR_PROMPT = load_prompt("prompts/evaluator.txt")
COACH_PROMPT = load_prompt("prompts/coach.txt")


def create_question(state):
    history = "\n".join([
        f"Q: {h['question']}\nA: {h['answer']}"
        for h in state.history
    ])

    task = Task(
        description=INTERVIEWER_PROMPT.format(
            role=state.role,
            focus=state.focus,
            background=state.background,
            difficulty=state.difficulty
        ) + f"\n\nHistory:\n{history}",
        agent=interviewer,
        expected_output="A single interview question"
    )

    crew = Crew(agents=[interviewer], tasks=[task])
    return crew.kickoff().raw.strip()


def evaluate_answer(question, answer):
    task = Task(
        description=f"{EVALUATOR_PROMPT}\n\nQuestion: {question}\nAnswer: {answer}",
        agent=evaluator,
        expected_output="JSON evaluation"
    )

    crew = Crew(agents=[evaluator], tasks=[task])
    output = crew.kickoff().raw

    try:
        return json.loads(output)
    except:
        return {
            "scores": {"clarity": 3, "depth": 3, "accuracy": 3, "communication": 3},
            "strengths": "Parsing failed",
            "weaknesses": "Parsing failed",
            "suggestions": "Improve structure"
        }


def generate_feedback(state):
    history_json = json.dumps([
        {
            "question": h["question"],
            "answer": h["answer"],
            "evaluation": h["evaluation"]
        }
        for h in state.history
    ],indent=2)

    task = Task(
        description=f"{COACH_PROMPT}\n\nInterview Data:\n{history_json}",
        agent=coach,
        expected_output="Structured feedback"
    )

    crew = Crew(agents=[coach], tasks=[task])
    return crew.kickoff().raw
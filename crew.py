from state import InterviewState
from tasks import create_question, evaluate_answer, generate_feedback

def run_interview(role, focus, background):
    state = InterviewState(role, focus, background)

    NUM_TURNS = 5

    for _ in range(NUM_TURNS):
        question = create_question(state)
        print("\nQ:", question)

        answer = input("Your Answer: ")

        evaluation = evaluate_answer(question, answer)

        state.history.append({
            "question": question,
            "answer": answer,
            "evaluation": evaluation
        })

        state.update(evaluation)

        print("Scores:", evaluation["scores"])

    print("\nFinal Feedback:\n")
    print(generate_feedback(state))
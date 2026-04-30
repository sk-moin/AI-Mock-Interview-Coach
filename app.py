import streamlit as st
from state import InterviewState
from tasks import create_question, evaluate_answer, generate_feedback

# =========================
# 🧠 INIT SESSION STATE
# =========================
if "state" not in st.session_state:
    st.session_state.state = None
    st.session_state.question = None
    st.session_state.turn = 0
    st.session_state.finished = False
    st.session_state.feedback = None
    st.session_state.show_next = False

st.title("🤖 AI Mock Interview Coach")

# =========================
# 🚀 SETUP SCREEN
# =========================
if st.session_state.state is None:
    role = st.text_input("Target Role")
    focus = st.selectbox("Focus Area", ["technical", "behavioral", "mixed"])
    background = st.text_area("Background")

    if st.button("Start Interview"):
        st.session_state.state = InterviewState(role, focus, background)
        st.session_state.question = create_question(st.session_state.state)
        st.session_state.turn = 1
        st.session_state.finished = False
        st.session_state.feedback = None
        st.session_state.show_next = False
        st.rerun()

# =========================
# 🎤 INTERVIEW FLOW
# =========================
if st.session_state.state:

    state = st.session_state.state

    # -------------------------
    # SHOW QUESTION
    # -------------------------
    if not st.session_state.finished:
        st.subheader(f"Question {st.session_state.turn}")
        st.write(st.session_state.question)

        answer = st.text_area(
            "Your Answer",
            key=f"answer_{st.session_state.turn}"
        )

        # -------------------------
        # SUBMIT ANSWER
        # -------------------------
        if st.button("Submit Answer"):

            if not answer.strip():
                st.warning("Please enter an answer before submitting.")
                st.stop()

            evaluation = evaluate_answer(st.session_state.question, answer)

            # Save history
            state.history.append({
                "question": st.session_state.question,
                "answer": answer,
                "evaluation": evaluation
            })

            # Update difficulty
            state.update(evaluation)

            # Store evaluation for display
            st.session_state.last_scores = evaluation["scores"]

            # Show Next button instead of jumping
            st.session_state.show_next = True

            st.rerun()

    # -------------------------
    # SHOW SCORES (PERSISTENT)
    # -------------------------
    if "last_scores" in st.session_state:
        st.subheader("📊 Scores")
        st.json(st.session_state.last_scores)

        avg = sum(st.session_state.last_scores.values()) / 4
        st.metric("Average Score", round(avg, 2))

    # -------------------------
    # NEXT QUESTION BUTTON
    # -------------------------
    if st.session_state.show_next and not st.session_state.finished:

        if st.button("Next Question"):

            if st.session_state.turn < 5:
                st.session_state.turn += 1
                st.session_state.question = create_question(state)
                st.session_state.show_next = False

            else:
                # ✅ FINISH INTERVIEW
                st.session_state.finished = True
                st.session_state.feedback = generate_feedback(state)

            st.rerun()

# =========================
# 🧠 FINAL FEEDBACK
# =========================
if st.session_state.finished:
    st.success("✅ Interview Complete!")

    st.subheader("🧠 Final Feedback")

    if st.session_state.feedback:
        st.markdown(st.session_state.feedback)
    else:
        st.error("Feedback not generated. Check backend.")
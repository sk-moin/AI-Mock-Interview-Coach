# 🤖 AI Mock Interview Coach

A multi-agent AI system that conducts adaptive mock interviews and provides structured, actionable feedback using CrewAI.

---

## 🚀 Setup & Run Instructions

### 1. Clone the repository

```bash
git clone https://github.com/sk-moin/AI-Mock-Interview-Coach
cd ai-mock-interview-coach
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_openai_api_key
OR
OPENROUTER_API_KEY=your_openrouter_api_key
```

> Note: This project uses OpenRouter for LLM access.

---

### 4. Run the application

```bash
streamlit run app.py
```

---

## 🧠 Architecture Overview

### 🔹 Agents

**1. Interviewer Agent**

* Generates adaptive interview questions
* Adjusts difficulty based on candidate performance
* Probes deeper on weak answers

**2. Evaluator Agent**

* Evaluates answers across:

  * Clarity
  * Depth
  * Accuracy
  * Communication
* Returns structured JSON output

**3. Coach Agent**

* Analyzes entire interview history
* Identifies performance patterns
* Generates structured feedback:

  * Strengths
  * Weaknesses (gaps)
  * Actionable improvement plan

---

### 🔄 Orchestration Flow

1. User provides role, focus, and background
2. Interviewer generates a question
3. User submits answer
4. Evaluator scores the response
5. System updates state (difficulty, history)
6. Loop continues for 5 turns
7. Coach generates final feedback

---

### 🧠 State Management

A shared state object maintains:

* Conversation history
* Evaluation scores
* Difficulty level

This ensures consistency across agents and prevents loss of context.

---

## ⚙️ Key Design Decisions & Tradeoffs

### 1. Multi-Agent Separation

**Decision:** Separate Interviewer, Evaluator, Coach
**Tradeoff:** Slight overhead vs much cleaner logic and scalability

---

### 2. Structured JSON Evaluation

**Decision:** Evaluator returns JSON
**Tradeoff:** Reliable parsing vs occasional formatting errors

---

### 3. Fixed Turn Limit (5 Questions)

**Decision:** Bound interview length
**Tradeoff:** Predictable flow vs less flexibility

---

### 4. No RAG (Knowledge Base)

**Decision:** Keep system simple
**Tradeoff:** Faster prototyping vs less domain grounding

---

### 5. Streamlit UI

**Decision:** Simple interactive interface
**Tradeoff:** Quick development vs limited frontend flexibility

---

## 📊 Example Interview Transcripts

---

### 🟢 Strong Candidate

**Q:** Explain vector databases
**A:**
Vector databases store embeddings of data and enable semantic search using similarity metrics like cosine similarity. They are widely used in RAG systems where embeddings are retrieved based on user queries and passed to LLMs for context.

**Scores:**

* Clarity: 5
* Depth: 5
* Accuracy: 5
* Communication: 4

**Feedback:**
Strong conceptual clarity and ability to connect theory with real-world applications.

---

### 🔴 Weak Candidate

**Q:** What is overfitting?
**A:**
It means model is not good and gives wrong answers.

**Scores:**

* Clarity: 2
* Depth: 1
* Accuracy: 2
* Communication: 2

**Feedback:**
Lacks depth and technical understanding. Needs to improve conceptual explanations.

---

### 🟡 Edge Case (Partial Knowledge)

**Q:** Explain transformers
**A:**
I’m not fully sure, but I think it uses attention to process data.

**Scores:**

* Clarity: 3
* Depth: 2
* Accuracy: 2
* Communication: 3

**Feedback:**
Shows partial understanding. Needs deeper knowledge and confidence in explanations.

---

## 🎯 Summary

This system demonstrates:

* Multi-agent orchestration using CrewAI
* Adaptive interview flow
* Structured evaluation and feedback
* Real-time scoring with Streamlit

---



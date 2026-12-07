import uuid
from app.memory.memory_store import MemoryStore
from app.agents.question_agent import QuestionAgent
from app.agents.evaluation_agent import EvaluationAgent
from app.agents.feedback_agent import FeedbackAgent

memory = MemoryStore()


class InterviewOrchestrator:

    def start_interview(self, role, level):
        session_id = str(uuid.uuid4())

        memory.create_session(session_id, role, level)

        agent = QuestionAgent()
        result = agent.run({"role": role, "level": level})

        memory.add_interaction(session_id, {
            "question": result["question"],
            "answer": None,
            "evaluation": None,
            "feedback": None
        })

        return {
            "session_id": session_id,
            "question": result["question"]
        }

    async def next_question(self, session_id, answer):
        if not memory.session_exists(session_id):
            raise KeyError("Session not found")

        history = memory.get_history(session_id)
        if not history:
            raise KeyError("Session has no questions yet")

        meta = memory.get_meta(session_id) or {}
        role = meta.get("role", "software engineer")
        level = meta.get("level", "beginner")

        # 1. Get last interaction
        last_interaction = history[-1]

        # 2. Save answer
        last_interaction["answer"] = answer

        # 3. Evaluate answer (async)
        evaluator = EvaluationAgent()
        evaluation = await evaluator.run({
            "question": last_interaction["question"],
            "answer": answer
        })

        # 4. Store evaluation
        last_interaction["evaluation"] = evaluation

        # 🔥 Track weak area
        memory.add_weak_area(session_id, evaluation.get("weak_area"))

        # 5. Generate detailed feedback (async)
        feedback_agent = FeedbackAgent()
        feedback = await feedback_agent.run({
            "question": last_interaction["question"],
            "answer": answer,
            "evaluation": evaluation
        })

        # 6. Store feedback
        last_interaction["feedback"] = feedback

        # 7. Build context from history
        context = ""
        for item in history:
            context += f"""
Question: {item['question']}
Answer: {item['answer']}
Evaluation: {item.get('evaluation')}
Feedback: {item.get('feedback')}
"""

        # 🔥 Get weak areas
        weak_areas = memory.get_weak_areas(session_id)

        # 8. Generate next question (adaptive)
        agent = QuestionAgent()
        result = agent.run({
            "role": role,
            "level": level,
            "context": context,
            "weak_areas": weak_areas
        })

        # 9. Save new question
        memory.add_interaction(session_id, {
            "question": result["question"],
            "answer": None,
            "evaluation": None,
            "feedback": None
        })

        # 10. Return full response
        return {
            "evaluation": evaluation,
            "feedback": feedback,
            "weak_areas": weak_areas,
            "next_question": result["question"]
        }
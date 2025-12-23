from utils.llm_client import LLMClient

class HybridAgent:
    def __init__(self, mongo_agent, rag_agent):
        self.mongo_agent = mongo_agent
        self.rag_agent = rag_agent
        self.llm = LLMClient() 

    def ask(self, question: str, employee_id: str):
        query_lower = question.lower()

        # 1. Intent Classification
        intent_prompt = f"""
        Analyze this HR question: "{question}"
        Classify as:
        - PERSONAL: specific attendance or leave count for an employee.
        - POLICY: general company rules, leave types, or policy details.
        Reply with ONLY the category name.
        """
        intent = self.llm.get_completion(intent_prompt).strip().upper()

        # 2. PERSONAL ROUTE (MongoDB)
        if "PERSONAL" in intent:
            if "how many leaves" in query_lower:
                count = self.mongo_agent.get_detailed_leave_count(employee_id)
                return f"Employee {employee_id} took {count} leaves."
            
            data = self.mongo_agent.get_attendance_summary(employee_id)
            return (f"{employee_id} was present for {data['Present']} days, "
                    f"absent for {data['Absent']} day, and "
                    f"worked from home for {data['WFH']} day in September 2024.")

        # 3. POLICY ROUTE (RAG/PDF)
        if "POLICY" in intent:
            return self.rag_agent.ask(question)

        return "I'm sorry, I couldn't process that request."
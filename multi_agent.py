# Multi-Agent Assistant - DAS017076
# Task: AI-AG-001 - DAS-AI-AG-001

class ResearchAgent:
    def run(self, topic):
        print("[Research Agent] Mahiti shodhat ahe...")
        return f"{topic} yavar mahiti: AI mhanje computer la shikavne, Data Science mhanje data varun nirnay ghene."

class AnalysisAgent:
    def run(self, data):
        print("[Analysis Agent] Mahiti tapasat ahe...")
        return data + " Mahatvache mudde: 1) AI 2) Data 3) Agents"

class WriterAgent:
    def run(self, data):
        print("[Writer Agent] Report lihit ahe...")
        return f"--- FINAL REPORT ---\n{data}\n--- Samapla ---"

class CriticAgent:
    def run(self, report):
        print("[Critic Agent] Chuka tapasat ahe...")
        return report + "\n[Critic: Report barobar ahe]"

class CoordinatorAgent:
    def __init__(self):
        self.researcher = ResearchAgent()
        self.analyst = AnalysisAgent()
        self.writer = WriterAgent()
        self.critic = CriticAgent()
    def start(self, topic):
        print(f"[Coordinator] Kam suru: {topic}")
        data = self.researcher.run(topic)
        analysed = self.analyst.run(data)
        report = self.writer.run(analysed)
        final = self.critic.run(report)
        print(final)

if __name__ == "__main__":
    boss = CoordinatorAgent()
    boss.start("AI Multi-Agent Assistant")
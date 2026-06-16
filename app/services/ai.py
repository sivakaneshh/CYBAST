from langchain_community.llms import Ollama
from langchain.prompts import ChatPromptTemplate
from app.core.config import settings
from app.services.vector import VectorService

class AIService:
    def __init__(self):
        self.llm = Ollama(base_url=settings.OLLAMA_BASE_URL, model=settings.LLM_MODEL)
        self.vector_service = VectorService()

    def get_security_advice(self, query: str):
        # 1. Search for relevant context in the vector DB
        context_results = self.vector_service.search_similar(query)
        context_docs = context_results.get("documents", [[]])[0]
        
        context_str = "\n".join(context_docs) if context_docs else "No specific context found."

        # 2. Prepare the prompt
        prompt = ChatPromptTemplate.from_template("""
        You are a professional Cyber Security Assistant. Use the following context of previous incidents to help the user.
        
        Context:
        {context}
        
        User Query: {query}
        
        Provide a detailed security assessment and recommendations.
        """)
        
        chain = prompt | self.llm
        
        # 3. Generate response
        response = chain.invoke({"context": context_str, "query": query})
        return response

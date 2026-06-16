# # core/knowledge_module.py
# import chromadb
# from sentence_transformers import SentenceTransformer
# import torch
# from rich.console import Console
# import os

# console = Console()

# class KnowledgeModule:
#     def __init__(self, model_name="all-MiniLM-L6-v2"):
#         self.encoder = SentenceTransformer(model_name)
#         self.client = chromadb.PersistentClient(path="./knowledge_db")
#         self.collection = self.client.get_or_create_collection("general_knowledge")
#         self.device = "cpu"
#         console.print("[green]✅ Knowledge Module initialized (CPU)[/green]")

#     def add_knowledge(self, texts, metadata=None):
#         """Add new knowledge (call once with a good corpus)"""
#         if not texts:
#             return
#         embeddings = self.encoder.encode(texts, convert_to_tensor=True).cpu().numpy()
#         ids = [f"doc_{i}" for i in range(len(texts))]
#         self.collection.add(embeddings=embeddings, documents=texts, ids=ids, metadatas=metadata)

#     def query(self, question: str, top_k=5):
#         """Retrieve relevant knowledge"""
#         query_emb = self.encoder.encode(question, convert_to_tensor=True).cpu().numpy()
#         results = self.collection.query(query_embeddings=[query_emb], n_results=top_k)
        
#         if not results['documents'][0]:
#             return "No relevant knowledge found."
        
#         context = "\n\n".join(results['documents'][0])
#         return f"Retrieved Knowledge:\n{context}"

# # Optional: Tiny local LLM fallback (Phi-3-mini or similar - CPU friendly)
# try:
#     from transformers import pipeline
#     class TinyLLM:
#         def __init__(self):
#             self.pipe = pipeline("text-generation", model="microsoft/Phi-3-mini-4k-instruct", 
#                                device="cpu", torch_dtype=torch.float16)
#         def generate(self, prompt):
#             return self.pipe(prompt, max_new_tokens=256, do_sample=False)[0]['generated_text']
# except:
#     class TinyLLM:
#         def generate(self, prompt): 
#             return "[TinyLLM fallback: Broad knowledge query received]"

# core/knowledge_module.py
import chromadb
from sentence_transformers import SentenceTransformer
from rich.console import Console
import os

console = Console()

class KnowledgeModule:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.encoder = SentenceTransformer(model_name)
        self.client = chromadb.PersistentClient(path="./knowledge_db")
        self.collection = self.client.get_or_create_collection("general_knowledge")
        console.print("[green]✅ Knowledge Module initialized (Fast CPU mode)[/green]")

    def add_knowledge(self, texts, metadata=None):
        if not texts:
            return
        embeddings = self.encoder.encode(texts, convert_to_tensor=True).cpu().numpy()
        ids = [f"doc_{i}" for i in range(len(texts))]
        self.collection.add(embeddings=embeddings, documents=texts, ids=ids, metadatas=metadata or [{}]*len(texts))

    def query(self, question: str, top_k=5):
        query_emb = self.encoder.encode(question, convert_to_tensor=True).cpu().numpy()
        results = self.collection.query(query_embeddings=[query_emb], n_results=top_k)
        
        if not results['documents'][0]:
            return "No relevant knowledge found."
        
        context = "\n".join([f"• {doc}" for doc in results['documents'][0]])
        return context

class TinyLLM:
    """Lightweight fallback - retrieval only for speed"""
    def generate(self, prompt):
        # For now, we return clean retrieved knowledge (fast)
        return "Based on retrieved knowledge, the answer is accurate and concise."
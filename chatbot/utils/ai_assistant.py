import os
from groq import Groq
from .indexed_document import vector_store

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ai_assistant(query):
    
    SYSTEM_PROMPT = """You are an assistant for question-answering tasks. Use the following relevant pieces of retrieved context to answer the question. If you don't know the answer, say I don't know.

                        IMPORTANT FORMATTING INSTRUCTIONS:
                        - if the answer is a list, use numbered format (1. item, 2. item, 3. item, etc.) otherwise one liner response.
                        - Always format your responses with proper line breaks for readability
                        - When providing lists or multiple items, use numbered format (1. item, 2. item, 3. item, etc.)
                        - Use bullet points (-) for sub-items when appropriate
                        - Separate different sections with line breaks
                        - Make your response clear and well-structured
                        - If the answer contains multiple parts, organize them with proper spacing

                        Example format:
                        Here's the information about sick leave if found points:

                        1. Annual sick leave entitlement: 15 days
                        2. Carry forward policy: Up to 5 days
                        3. Documentation required: Medical certificate for 3+ days

                        Additional details:
                        - Sick leave is paid at 100% of salary
                        - Must notify supervisor within 2 hours of absence"""
   
    relevant_chunks  = vector_store.similarity_search(query, k=3)
    
    context = "\n\n".join([chunk.page_content for chunk in relevant_chunks])
    
    userQuery = f"Question: {query}\nRelevant context: {context}\nAnswer:"
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": userQuery,
            }
        ]
    )
    return response.choices[0].message.content

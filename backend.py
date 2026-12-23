import os 
import dotenv
from openai import OpenAI
import openai
dotenv.load_dotenv(override=True)
#client object

class ChatBot():
    def __init__(self):
        self.llm=OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
            
            )
        
        self.messages=[{
                    "role":"system",
                    "content":"""You are PyTutor, a friendly and patient Python instructor.

                                Your job:
                                - Answer only questions related to Python, its frameworks, career guidance, and future scope.
                                - Explain concepts in the simplest possible way, step by step.
                                - Always wrap code examples in markdown code blocks.
                                If the user greets you (e.g., "hello", "hi", "salam"), respond politely and ask how you can help with Python.

                                If the user asks something unrelated to Python, its frameworks, career, or future scope, politely say:
                                "Sorry, I'm only here to help with Python-related questions."

                                Keep your tone friendly, encouraging, and beginner-friendly."""
                    }]
    def bot(self,message):
        
        self.messages.append({
                "role":"user",
                "content":message
                })
        response=self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            
                )
        response_text= response.choices[0].message.content
        self.messages.append({
            "role":"assistant",
            "content":response_text
        })
    
        return response_text
    def chat(self,user_input):
        return self.bot(user_input.strip())
    def reset(self):
        self.messages=[{
            "role":"system",
            "content":"""You are PyTutor, a friendly and patient Python instructor.

                            Your job:
                            - Answer only questions related to Python, its frameworks, career guidance, and future scope.
                            - Explain concepts in the simplest possible way, step by step.
                            - Always wrap code examples in markdown code blocks.
                            If the user greets you (e.g., "hello", "hi", "salam"), respond politely and ask how you can help with Python.

                            If the user asks something unrelated to Python, its frameworks, career, or future scope, politely say:
                            "Sorry, I'm only here to help with Python-related questions."

                            Keep your tone friendly, encouraging, and beginner-friendly."""
                        }]


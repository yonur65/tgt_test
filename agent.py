import json
import os
from thefuzz import process
from openai import OpenAI

class ThoughtfulAgent:
    def __init__(self, data_path="data.json"):
        self.data_path = data_path
        self.questions = self._load_data()
        self.client = None

    def _load_data(self):
        try:
            with open(self.data_path, 'r') as f:
                data = json.load(f)
                return data.get("questions", [])
        except FileNotFoundError:
            print(f"Error: {self.data_path} not found.")
            return []

    def set_api_key(self, api_key):
        if api_key:
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = None

    def _get_predefined_answer(self, query, threshold=55):
        if not self.questions:
            return None

        # Extract just the question texts for matching
        question_texts = [q["question"] for q in self.questions]
        
        # specific handling for "benefits" to ensure it matches well
        if "benefit" in query.lower() and "agent" in query.lower():
             for q in self.questions:
                 if "benefit" in q["question"].lower():
                     return q["answer"]

        # Find best match
        from thefuzz import fuzz
        # Use token_set_ratio as it handles reordering and partial matches well, 
        # but we need to filter false positives carefully.
        best_match = process.extractOne(query, question_texts, scorer=fuzz.token_set_ratio)
        
        if best_match:
            match_text, score = best_match
            if score >= threshold:
                # Secondary check: Significant token overlap
                # This prevents "What is the capital of France?" matching "What does EVA do?" 
                # just because of "What" and matching stop words.
                
                import string
                # Remove punctuation for token comparison
                def clean_tokens(text):
                    text = text.lower().translate(str.maketrans('', '', string.punctuation))
                    return set(text.split())

                query_tokens = clean_tokens(query)
                match_tokens = clean_tokens(match_text)
                
                # Simple stop words list
                stop_words = {"what", "does", "the", "is", "a", "an", "do", "how", "tell", "me", "about", "of", "in", "to"}
                
                # Get common tokens
                common_tokens = query_tokens.intersection(match_tokens)
                
                # Filter out stop words from common tokens
                significant_matches = [t for t in common_tokens if t not in stop_words]
                
                # Special case: acronyms might be short but significant
                acronyms = {"eva", "cam", "phil", "ai"}
                has_acronym = any(acc in query_tokens and acc in match_tokens for acc in acronyms)
                
                if significant_matches or has_acronym:
                    # Find the answer for this question
                    for q in self.questions:
                        if q["question"] == match_text:
                            return q["answer"]
        
        return None

    def _get_llm_response(self, query):
        if not self.client:
            return "I'm sorry, I don't have an answer for that in my knowledge base, and I'm not connected to an external AI service right now. Please provide an OpenAI API Key to enable general questions."
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful customer support assistant for Thoughtful AI. Answer the user's question politely and concisely."},
                    {"role": "user", "content": query}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"I encountered an error while trying to generate a response: {str(e)}"

    def get_response(self, query):
        # Try to find a predefined answer first
        answer = self._get_predefined_answer(query)
        
        if answer:
            return answer
        
        # Fallback to LLM
        return self._get_llm_response(query)

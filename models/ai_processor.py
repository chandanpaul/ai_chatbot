import openai
from transformers import pipeline
from config import OPENAI_API_KEY, HUGGINGFACE_API_KEY

class AIProcessor:
    def __init__(self):
        # Initialize OpenAI API
        openai.api_key = OPENAI_API_KEY
        
        # Initialize Hugging Face transformers
        self.classifier = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")
        self.generator = pipeline("text-generation", model="gpt2")

    def process_query(self, query, language, category, location, season):
        # System prompt for AI
        SYSTEM_PROMPT = f"""
        You are an agricultural expert AI assistant helping farmers.
        Provide practical, actionable advice in the requested language.
        Focus on: {category}
        User location context: {location}
        Current season: {season}
        Format responses as structured data for web display.
        """

        # Use OpenAI API for query processing
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": query}
            ]
        )

        # Process the response and format for web display
        ai_response = self.format_response(response.choices[0].message['content'])

        return ai_response

    def format_response(self, response_text):
        # Parse the AI response and format it for web display
        # This is a simplified version - you may need to adjust based on your actual AI response format
        lines = response_text.split('\n')
        formatted_response = {
            "title": lines[0] if len(lines) > 0 else "",
            "summary": lines[1] if len(lines) > 1 else "",
            "description": "\n".join(lines[2:5]) if len(lines) > 5 else "",
            "detailed_info": "\n".join(lines[5:]) if len(lines) > 5 else "",
            "source": "AI Assistant",
            "confidence": 90  # This would be calculated based on your actual confidence metric
        }
        return formatted_response

    def get_categories(self):
        # Return available information categories
        return [
            {"id": "general", "name": "General"},
            {"id": "seeds", "name": "Seeds"},
            {"id": "medicines", "name": "Medicines"},
            {"id": "soil", "name": "Soil Care"}
        ]

    def get_suggestions(self, query):
        # Generate search suggestions based on the query
        # This is a simplified version - you may want to implement a more sophisticated suggestion system
        suggestions = [
            f"{query} for {season}",
            f"Best {query} practices",
            f"{query} alternatives",
            f"How to use {query}"
        ]
        return suggestions

    def classify_query(self, query):
        # Classify the query to determine the focus area
        result = self.classifier(query)
        return result[0]['label']

    def generate_response(self, query):
        # Generate a response using the text generation model
        result = self.generator(query, max_length=150, num_return_sequences=1)
        return result[0]['generated_text']
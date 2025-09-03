from datetime import datetime
import pytz

# Timezone for location-based recommendations
def get_location_context():
    # In a real application, this would use the user's IP or GPS to determine location
    # For this example, we'll return a default location
    return "Default Location"

def get_season():
    # Determine the current season based on the date
    now = datetime.now(pytz.utc)
    month = now.month

    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Autumn"

def sanitize_input(text):
    # Basic input sanitization to prevent XSS and SQL injection
    # In a real application, you would use a more comprehensive sanitization library
    return text.replace('<', '&lt;').replace('>', '&gt;')

def format_ai_response(response):
    # Format the AI response for display
    # This is a simplified version - you may need to adjust based on your actual response format
    formatted = {
        "title": response.get("title", ""),
        "summary": response.get("summary", ""),
        "description": response.get("description", ""),
        "detailed_info": response.get("detailed_info", ""),
        "source": response.get("source", "AI Assistant"),
        "confidence": response.get("confidence", 0)
    }
    return formatted
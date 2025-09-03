import re
from config import SUPPORTED_LANGUAGES

def validate_search_query(query):
    # Basic validation for search queries
    if not query or len(query.strip()) < 3:
        return False, "Query must be at least 3 characters long"
    return True, ""

def validate_language(language):
    # Validate that the language is supported
    if language not in SUPPORTED_LANGUAGES:
        return False, f"Unsupported language. Supported languages are: {', '.join(SUPPORTED_LANGUAGES)}"
    return True, ""

def validate_category(category):
    # Validate that the category is one of the supported categories
    supported_categories = ['general', 'seeds', 'medicines', 'soil']
    if category not in supported_categories:
        return False, f"Unsupported category. Supported categories are: {', '.join(supported_categories)}"
    return True, ""

def validate_email(email):
    # Basic email validation
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email):
        return False, "Invalid email address"
    return True, ""
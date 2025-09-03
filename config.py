# Configuration settings for the Agricultural AI Web Application

# Application settings
DEBUG = True
SECRET_KEY = 'your-secret-key-here'

# Database configuration
DATABASE_URI = 'sqlite:///agricultural_ai.db'  # For development
# DATABASE_URI = 'postgresql://user:password@localhost/agricultural_ai'  # For production

# AI API configuration
OPENAI_API_KEY = 'your-openai-api-key'
HUGGINGFACE_API_KEY = 'your-huggingface-api-key'

# Language settings
DEFAULT_LANGUAGE = 'en'
SUPPORTED_LANGUAGES = [
    'en', 'hi', 'bn', 'ta', 'te'
    # Add more languages as needed
]

# Cache settings
CACHE_TYPE = 'simple'
CACHE_DEFAULT_TIMEOUT = 300

# Rate limiting
RATE_LIMIT = '100 per minute'

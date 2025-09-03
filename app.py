from flask import Flask, request, jsonify, render_template
from models.ai_processor import AIProcessor
from models.translator import Translator
from utils.helpers import get_location_context, get_season

app = Flask(__name__)

# Initialize components
processor = AIProcessor()
translator = Translator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    data = request.json
    query = data.get('query', '')
    language = data.get('language', 'en')
    category = data.get('category', 'general')
    location = get_location_context()
    season = get_season()

    # Process the query with AI
    ai_response = processor.process_query(query, language, category, location, season)

    # Translate if needed
    if language != 'en':
        ai_response = translator.translate(ai_response, language)

    return jsonify(ai_response)

@app.route('/api/languages', methods=['GET'])
def get_languages():
    languages = translator.get_available_languages()
    return jsonify(languages)

@app.route('/api/categories', methods=['GET'])
def get_categories():
    categories = processor.get_categories()
    return jsonify(categories)

@app.route('/api/translate', methods=['POST'])
def translate_content():
    data = request.json
    content = data.get('content', '')
    target_language = data.get('language', 'en')
    translated = translator.translate(content, target_language)
    return jsonify({'translated': translated})

@app.route('/api/suggestions', methods=['GET'])
def get_suggestions():
    query = request.args.get('query', '')
    suggestions = processor.get_suggestions(query)
    return jsonify(suggestions)

if __name__ == '__main__':
    app.run(debug=True)
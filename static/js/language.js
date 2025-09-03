// Language switching functionality

document.addEventListener('DOMContentLoaded', function() {
    const languageSelector = document.querySelector('.language-selector');
    const translateElements = document.querySelectorAll('[data-translate]');

    // Load saved language preference
    const savedLanguage = localStorage.getItem('preferredLanguage');
    if (savedLanguage) {
        languageSelector.value = savedLanguage;
        translatePage(savedLanguage);
    }

    // Set up language selector change handler
    languageSelector.addEventListener('change', function() {
        const selectedLanguage = this.value;
        localStorage.setItem('preferredLanguage', selectedLanguage);
        translatePage(selectedLanguage);
    });

    // Function to translate the page
    function translatePage(language) {
        // Translate static elements
        translateElements.forEach(element => {
            const key = element.getAttribute('data-translate');
            fetch(`/locales/${language}.json`)
                .then(response => response.json())
                .then(data => {
                    if (data[key]) {
                        element.textContent = data[key];
                    }
                });
        });

        // Translate dynamic content
        const dynamicElements = document.querySelectorAll('[data-translate-dynamic]');
        dynamicElements.forEach(element => {
            const content = element.textContent;
            fetch('/api/translate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    content: content,
                    language: language
                })
            })
            .then(response => response.json())
            .then(data => {
                element.textContent = data.translated;
            });
        });
    }
});
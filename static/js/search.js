// Search functionality

document.addEventListener('DOMContentLoaded', function() {
    const searchForm = document.querySelector('.search-form');
    const searchInput = document.querySelector('.search-input');
    const languageSelector = document.querySelector('.language-selector');
    const categoryButtons = document.querySelectorAll('.category-btn');
    const searchBtn = document.querySelector('.search-btn');
    const loadingIndicator = document.querySelector('.loading');
    const exampleItems = document.querySelectorAll('.example-item');

    let selectedCategory = 'general';

    // Set up category button event listeners
    categoryButtons.forEach(button => {
        button.addEventListener('click', function() {
            categoryButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            selectedCategory = this.dataset.category;
        });
    });

    // Set up example query click handlers
    exampleItems.forEach(item => {
        item.addEventListener('click', function() {
            searchInput.value = this.textContent;
        });
    });

    // Set up search form submission
    searchForm.addEventListener('submit', function(e) {
        e.preventDefault();
        performSearch();
    });

    // Set up search button click
    searchBtn.addEventListener('click', performSearch);

    // Function to perform search
    function performSearch() {
        const query = searchInput.value.trim();
        const language = languageSelector.value;

        if (query) {
            loadingIndicator.style.display = 'block';
            searchBtn.disabled = true;

            fetch('/api/search', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    query: query,
                    language: language,
                    category: selectedCategory
                })
            })
            .then(response => response.json())
            .then(data => {
                displayResults(data);
            })
            .catch(error => {
                console.error('Error:', error);
                alert('An error occurred while searching. Please try again.');
            })
            .finally(() => {
                loadingIndicator.style.display = 'none';
                searchBtn.disabled = false;
            });
        }
    }

    // Function to display search results
    function displayResults(results) {
        const resultsContainer = document.querySelector('.results-container');
        resultsContainer.innerHTML = '';

        if (results.length === 0) {
            resultsContainer.innerHTML = '<p>No results found. Please try a different query.</p>';
            return;
        }

        results.forEach(result => {
            const card = document.createElement('div');
            card.className = 'result-card';

            card.innerHTML = `
                <div class="card-header">
                    <h3 class="card-title">${result.title}</h3>
                </div>
                <div class="card-body">
                    <p class="card-summary">${result.summary}</p>
                    <div class="card-description">${result.description}</div>
                    <div class="card-meta">
                        <span class="source">Source: ${result.source}</span>
                        <span class="confidence">Confidence: ${result.confidence}%</span>
                    </div>
                    <div class="learn-more">
                        <p>${result.detailed_info}</p>
                    </div>
                    <button class="learn-more-btn">Learn More</button>
                </div>
            `;

            resultsContainer.appendChild(card);

            // Set up learn more button
            const learnMoreBtn = card.querySelector('.learn-more-btn');
            const learnMoreDiv = card.querySelector('.learn-more');

            learnMoreBtn.addEventListener('click', function() {
                if (learnMoreDiv.style.display === 'block') {
                    learnMoreDiv.style.display = 'none';
                    learnMoreBtn.textContent = 'Learn More';
                } else {
                    learnMoreDiv.style.display = 'block';
                    learnMoreBtn.textContent = 'Show Less';
                }
            });
        });
    }
});
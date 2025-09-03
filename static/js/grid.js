// Grid interactions

document.addEventListener('DOMContentLoaded', function() {
    // Set up event delegation for learn more buttons
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('learn-more-btn')) {
            const card = e.target.closest('.result-card');
            const learnMoreDiv = card.querySelector('.learn-more');

            if (learnMoreDiv.style.display === 'block') {
                learnMoreDiv.style.display = 'none';
                e.target.textContent = 'Learn More';
            } else {
                learnMoreDiv.style.display = 'block';
                e.target.textContent = 'Show Less';
            }
        }
    });

    // Set up responsive grid adjustments
    function adjustGrid() {
        const grid = document.querySelector('.results-grid');
        if (grid) {
            const width = window.innerWidth;
            if (width < 768) {
                grid.style.gridTemplateColumns = '1fr';
            } else if (width < 1024) {
                grid.style.gridTemplateColumns = 'repeat(2, 1fr)';
            } else {
                grid.style.gridTemplateColumns = 'repeat(auto-fill, minmax(300px, 1fr))';
            }
        }
    }

    // Initial adjustment
    adjustGrid();

    // Adjust on window resize
    window.addEventListener('resize', adjustGrid);
});
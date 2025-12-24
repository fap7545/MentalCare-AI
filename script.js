/**
 * MentalCare AI - Frontend Application Logic
 * Handles form submission, API communication, and results display
 */

// Configuration
const API_URL = 'http://localhost:5000';

// Global variables
let currentQuestionIndex = 0;
let totalQuestions = 20;

// Initialize application
document.addEventListener('DOMContentLoaded', () => {
    initializeForm();
});

/**
 * Initialize form submission handler and step-by-step logic
 */
function initializeForm() {
    const form = document.getElementById('questionnaireForm');
    const questions = document.querySelectorAll('.question-group');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');

    totalQuestions = questions.length;

    // Initialize first question
    showQuestion(currentQuestionIndex);

    // Previous button handler
    prevBtn.addEventListener('click', () => {
        if (currentQuestionIndex > 0) {
            currentQuestionIndex--;
            showQuestion(currentQuestionIndex);
        }
    });

    // Next button handler
    nextBtn.addEventListener('click', () => {
        const currentQuestion = questions[currentQuestionIndex];
        const selectedOption = currentQuestion.querySelector('input[type="radio"]:checked');

        if (!selectedOption) {
            alert('Mohon pilih salah satu jawaban sebelum melanjutkan.');
            return;
        }

        if (currentQuestionIndex < totalQuestions - 1) {
            currentQuestionIndex++;
            showQuestion(currentQuestionIndex);
        }
    });

    // Auto-advance on radio selection (optional)
    const radioButtons = form.querySelectorAll('input[type="radio"]');
    radioButtons.forEach(radio => {
        radio.addEventListener('change', () => {
            // Small delay for better UX
            setTimeout(() => {
                if (currentQuestionIndex < totalQuestions - 1) {
                    currentQuestionIndex++;
                    showQuestion(currentQuestionIndex);
                }
            }, 300);
        });
    });

    // Form submission handler
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Collect responses
        const formData = new FormData(form);
        const responses = {};

        for (let [key, value] of formData.entries()) {
            responses[key] = parseInt(value);
        }

        // Validate all questions answered
        const requiredFields = [
            'sleep_quality', 'appetite_change', 'energy_level', 'concentration',
            'social_withdrawal', 'mood_swings', 'worry_frequency', 'restlessness',
            'irritability', 'physical_symptoms', 'work_performance', 'relationship_quality',
            'self_esteem', 'hopelessness', 'panic_attacks', 'obsessive_thoughts',
            'fatigue', 'muscle_tension', 'breathing_difficulty', 'heart_palpitations'
        ];

        const missingFields = requiredFields.filter(field => !(field in responses));
        if (missingFields.length > 0) {
            alert(`Mohon jawab semua pertanyaan sebelum melanjutkan.\n\nPertanyaan yang belum dijawab:\n${missingFields.join(', ')}`);
            console.log('Missing fields:', missingFields);
            console.log('Current responses:', responses);
            return;
        }

        console.log('Sending data to API:', { responses });

        // Send to API
        try {
            const response = await fetch(`${API_URL}/api/predict`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ responses })
            });

            console.log('Response status:', response.status);

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
                console.error('Error response:', errorData);
                throw new Error(`HTTP error! status: ${response.status} - ${errorData.error || 'Unknown error'}`);
            }

            const data = await response.json();
            console.log('Success response:', data);

            if (data.success) {
                displayResults(data);
            } else {
                throw new Error(data.error || 'Unknown error occurred');
            }

        } catch (error) {
            console.error('Error:', error);
            alert(`Terjadi kesalahan: ${error.message}\n\nPastikan server Flask sudah berjalan di ${API_URL}\n\nBuka Console (F12) untuk detail lebih lanjut.`);
        }
    });
}

/**
 * Show specific question by index
 */
function showQuestion(index) {
    const questions = document.querySelectorAll('.question-group');
    const progressBar = document.getElementById('progressBar');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    const questionBadge = document.getElementById('question-badge');
    const progressText = document.getElementById('progressText');

    // Hide all questions
    questions.forEach(q => {
        q.classList.remove('active');
    });

    // Show current question
    if (questions[index]) {
        questions[index].classList.add('active');
    }

    // Update progress bar
    if (progressBar) {
        const progress = ((index + 1) / totalQuestions) * 100;
        progressBar.style.width = `${progress}%`;
    }

    // Update badge text
    if (questionBadge) {
        questionBadge.textContent = `Pertanyaan ${index + 1} dari ${totalQuestions}`;
    }

    // Update progress text
    if (progressText) {
        progressText.textContent = `${index + 1} dari ${totalQuestions} pertanyaan telah dijawab`;
    }

    // Handle previous button
    if (prevBtn) {
        prevBtn.disabled = index === 0;
        prevBtn.style.opacity = index === 0 ? '0.5' : '1';
    }

    // Handle next/submit button
    if (index === totalQuestions - 1) {
        // Last question - show submit button, hide next button
        if (nextBtn) nextBtn.style.display = 'none';
        if (submitBtn) {
            submitBtn.style.display = 'block';
            submitBtn.classList.add('active');
        }
    } else {
        // Not last question - show next button, hide submit button
        if (nextBtn) nextBtn.style.display = 'flex';
        if (submitBtn) {
            submitBtn.style.display = 'none';
            submitBtn.classList.remove('active');
        }
    }

    // Scroll to top of questionnaire
    document.querySelector('.questionnaire').scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}

/**
 * Display prediction results
 */
function displayResults(data) {
    // Hide questionnaire
    document.querySelector('.questionnaire').style.display = 'none';

    // Populate SVM results
    document.getElementById('svm-severity').textContent = data.predictions.svm.severity;
    document.getElementById('svm-confidence').textContent =
        (data.predictions.svm.confidence * 100).toFixed(1) + '%';

    displayProbabilities('svm-probabilities', data.predictions.svm.probabilities);

    // Populate Naive Bayes results
    document.getElementById('nb-severity').textContent = data.predictions.naive_bayes.severity;
    document.getElementById('nb-confidence').textContent =
        (data.predictions.naive_bayes.confidence * 100).toFixed(1) + '%';

    displayProbabilities('nb-probabilities', data.predictions.naive_bayes.probabilities);

    // Show results section
    document.getElementById('results').classList.add('active');

    // Scroll to results
    setTimeout(() => {
        document.getElementById('results').scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }, 300);
}

/**
 * Display probability bars for each severity level
 */
function displayProbabilities(containerId, probabilities) {
    const container = document.getElementById(containerId);
    const levels = ['normal', 'mild', 'moderate', 'severe'];
    const labels = ['Normal', 'Ringan', 'Sedang', 'Parah'];

    container.innerHTML = '';

    levels.forEach((level, index) => {
        const probability = probabilities[level];
        const percentage = (probability * 100).toFixed(1);

        const item = document.createElement('div');
        item.className = 'probability-item';
        item.innerHTML = `
            <div class="probability-label">
                <span>${labels[index]}</span>
                <span>${percentage}%</span>
            </div>
            <div class="probability-bar">
                <div class="probability-fill" style="width: 0%"></div>
            </div>
        `;

        container.appendChild(item);

        // Animate bar fill
        setTimeout(() => {
            const fill = item.querySelector('.probability-fill');
            fill.style.width = percentage + '%';
        }, 100 * index);
    });
}

/**
 * Smooth scroll for navigation links
 */
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

/**
 * Add scroll-based animations for feature cards
 */
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe feature cards
document.querySelectorAll('.feature-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(30px)';
    card.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
    observer.observe(card);
});

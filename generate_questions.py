"""
Script untuk generate HTML kuesioner dengan radio button
"""

questions = [
    ("sleep_quality", "Seberapa sering Anda mengalami kesulitan tidur atau tidur berlebihan?"),
    ("appetite_change", "Apakah Anda mengalami perubahan nafsu makan yang signifikan?"),
    ("energy_level", "Seberapa sering Anda merasa kekurangan energi atau mudah lelah?"),
    ("concentration", "Apakah Anda kesulitan berkonsentrasi atau membuat keputusan?"),
    ("social_withdrawal", "Seberapa sering Anda menarik diri dari interaksi sosial?"),
    ("mood_swings", "Apakah Anda mengalami perubahan suasana hati yang drastis?"),
    ("worry_frequency", "Seberapa sering Anda merasa cemas atau khawatir berlebihan?"),
    ("restlessness", "Apakah Anda merasa gelisah atau tidak bisa diam?"),
    ("irritability", "Seberapa sering Anda merasa mudah marah atau tersinggung?"),
    ("physical_symptoms", "Apakah Anda mengalami gejala fisik seperti sakit kepala atau sakit perut?"),
    ("work_performance", "Seberapa sering performa kerja/studi Anda menurun?"),
    ("relationship_quality", "Apakah hubungan Anda dengan orang lain terganggu?"),
    ("self_esteem", "Seberapa sering Anda merasa rendah diri atau tidak berharga?"),
    ("hopelessness", "Apakah Anda merasa putus asa tentang masa depan?"),
    ("panic_attacks", "Seberapa sering Anda mengalami serangan panik atau kecemasan akut?"),
    ("obsessive_thoughts", "Apakah Anda memiliki pikiran obsesif yang mengganggu?"),
    ("fatigue", "Seberapa sering Anda merasa lelah meskipun sudah beristirahat?"),
    ("muscle_tension", "Apakah Anda mengalami ketegangan otot atau nyeri tubuh?"),
    ("breathing_difficulty", "Seberapa sering Anda mengalami kesulitan bernapas atau sesak napas?"),
    ("heart_palpitations", "Apakah Anda merasakan jantung berdebar-debar atau detak jantung tidak teratur?"),
]

options = [
    ("0", "Tidak Pernah"),
    ("1", "Jarang"),
    ("2", "Kadang-kadang"),
    ("3", "Sering"),
    ("4", "Sangat Sering"),
    ("5", "Selalu"),
]

html_questions = ""
for idx, (name, question) in enumerate(questions, 1):
    html_questions += f'''                <div class="question-group" style="--index: {idx}">
                    <label class="question-label">{idx}. {question}</label>
                    <div class="options-grid">
'''
    for value, label in options:
        html_questions += f'''                        <label class="option-card">
                            <input type="radio" name="{name}" value="{value}" required>
                            <span class="option-label">{label}</span>
                        </label>
'''
    html_questions += '''                    </div>
                </div>
                
'''

# Write to file
with open("questions_html.txt", "w", encoding="utf-8") as f:
    f.write(html_questions)

print("✓ HTML questions generated successfully!")
print(f"Total questions: {len(questions)}")

from flask import Flask, render_template, request, send_file
import csv
import random
import io

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    subject = request.form['subject']
    hours = int(request.form['hours'])
    text = request.form['text']

    subject_lower = subject.lower()

    # -------------------
    # Advanced Study Plan Logic (Time-based Intelligence)
    # -------------------
    if hours <= 2:
        plan = "Light Plan: 1 hr theory + 1 hr practice."
    elif 3 <= hours <= 5:
        plan = "Moderate Plan: Theory + Practice + Short Revision."
    elif 6 <= hours <= 8:
        plan = "Intensive Plan: Deep Theory + Practice + Mock Test + Revision."
    else:
        plan = "Advanced Strategic Plan: Full Syllabus Coverage + Mock Exams + Weak Area Focus."

    # -------------------
    # Expanded Subject-Based Quiz System
    # -------------------
    quiz_bank = {
        "math": [
            "What is the derivative of x²?",
            "Define integration.",
            "What is a matrix?",
            "Explain probability theory.",
            "What is a limit?"
        ],
        "science": [
            "What is Newton’s First Law?",
            "Define photosynthesis.",
            "What is gravity?",
            "Explain energy conservation.",
            "What is matter?"
        ],
        "physics": [
            "State Ohm’s Law.",
            "Define velocity.",
            "What is acceleration?",
            "Explain momentum.",
            "What is kinetic energy?"
        ],
        "chemistry": [
            "What is atomic number?",
            "Define chemical bonding.",
            "What is pH scale?",
            "Explain periodic table.",
            "What is valency?"
        ],
        "biology": [
            "What is a cell?",
            "Define DNA.",
            "What is photosynthesis?",
            "Explain human heart function.",
            "What is evolution?"
        ],
        "python": [
            "What is a function?",
            "What is a loop?",
            "Difference between list and tuple?",
            "What is a dictionary?",
            "Explain indentation."
        ],
        "c++": [
            "What is OOP?",
            "Define inheritance.",
            "What is polymorphism?",
            "Explain pointers.",
            "What is a constructor?"
        ],
        "history": [
            "When was World War II?",
            "Who was Mahatma Gandhi?",
            "What caused the French Revolution?",
            "Explain Industrial Revolution.",
            "What is colonialism?"
        ],
        "english": [
            "What is a noun?",
            "Define metaphor.",
            "What is grammar?",
            "Explain active voice.",
            "What is a paragraph?"
        ]
    }

    quiz_pool = quiz_bank.get(subject_lower, [
        f"What is the main concept of {subject}?",
        f"Explain applications of {subject}.",
        f"Why is {subject} important?"
    ])

    quiz = random.sample(quiz_pool, min(3, len(quiz_pool)))

    # -------------------
    # Smarter Summary
    # -------------------
    sentences = text.split(".")
    summary = ".".join(sentences[:3])

    # -------------------
    # Improved NLP Keyword Tips
    # -------------------
    words = text.lower().split()
    stopwords = ["the", "is", "and", "in", "of", "to", "a", "it", "for", "on"]
    keywords = [w for w in words if w not in stopwords and len(w) > 4]

    unique_keywords = list(dict.fromkeys(keywords))
    top_keywords = unique_keywords[:5]

    if top_keywords:
        tips = "AI suggests focusing on: " + ", ".join(top_keywords)
    else:
        tips = "AI recommends revising important concepts carefully."

    # -------------------
    # Motivational Feedback (Dynamic)
    # -------------------
    motivation_lines = [
        f"Excellent dedication towards {subject}!",
        f"You're improving in {subject} every day!",
        "Consistency builds mastery.",
        "Keep pushing forward!",
        "Your discipline will bring success!"
    ]
    feedback = random.choice(motivation_lines)

    # -------------------
    # Resource Suggestion System
    # -------------------
    resource_links = {
        "math": "https://www.khanacademy.org/math",
        "science": "https://www.nasa.gov",
        "physics": "https://www.physicsclassroom.com",
        "chemistry": "https://chemguide.co.uk",
        "biology": "https://www.biologyonline.com",
        "python": "https://www.w3schools.com/python/",
        "c++": "https://www.geeksforgeeks.org/c-plus-plus/",
        "history": "https://www.history.com",
        "english": "https://www.grammarly.com/blog/"
    }

    resource = resource_links.get(subject_lower, "https://www.wikipedia.org")

    # -------------------
    # Advanced Study Schedule Generator
    # -------------------
    schedule_data = []

    for i in range(1, hours + 1):
        if i % 4 == 1:
            task = "Theory Study - " + subject
        elif i % 4 == 2:
            task = "Practice Questions - " + subject
        elif i % 4 == 3:
            task = "Mock Test - " + subject
        else:
            task = "Revision + Weak Areas - " + subject

        schedule_data.append([f"Hour {i}", task])

    # with open("schedule.csv", "w", newline="") as file:
    #     writer = csv.writer(file)
    #     writer.writerow(["Time", "Task"])
    #     writer.writerows(schedule_data)

    return render_template(
    'result.html',
    plan=plan,
    quiz=quiz,
    summary=summary,
    tips=tips,
    feedback=feedback,
    resource=resource,
    schedule_data=schedule_data
)

@app.route('/download', methods=['POST'])
def download_file():
    subject = request.form['subject']
    hours = int(request.form['hours'])

    schedule_data = []

    for i in range(1, hours + 1):
        if i % 4 == 1:
            task = "Theory Study - " + subject
        elif i % 4 == 2:
            task = "Practice Questions - " + subject
        elif i % 4 == 3:
            task = "Mock Test - " + subject
        else:
            task = "Revision + Weak Areas - " + subject

        schedule_data.append([f"Hour {i}", task])

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Time", "Task"])
    writer.writerows(schedule_data)

    memory_file = io.BytesIO()
    memory_file.write(output.getvalue().encode("utf-8"))
    memory_file.seek(0)

    return send_file(
        memory_file,
        mimetype="text/csv",
        as_attachment=True,
        download_name="schedule.csv"
    )

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, Response
from pypdf import PdfReader

skills_list = [
    "python",
    "java",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "react",
    "flask",
    "aws",
    "docker",
    "git",
    "github",
    "mongodb"
]

app = Flask(__name__)

latest_report = ""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    global latest_report

    file = request.files["resume"]
    job_description = request.form["job_description"]

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    resume_text = text.lower()
    clean_resume = "".join(resume_text.split())

    jd_text = job_description.lower()
    clean_jd = "".join(jd_text.split())

    resume_skills = []

    for skill in skills_list:
        if skill.replace(" ", "") in clean_resume:
            resume_skills.append(skill)

    jd_skills = []

    for skill in skills_list:
        if skill.replace(" ", "") in clean_jd:
            jd_skills.append(skill)

    matching_skills = []

    for skill in jd_skills:
        if skill in resume_skills:
            matching_skills.append(skill)

    missing_skills = []

    for skill in jd_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    recommendations = []

    for skill in missing_skills:
        recommendations.append(
            f"Add {skill} to your resume if you have relevant knowledge or project experience."
        )

    if len(jd_skills) > 0:
        match_percentage = (
            len(matching_skills) / len(jd_skills)
        ) * 100
    else:
        match_percentage = 0

    ats_score = match_percentage

    if match_percentage >= 80:
        match_message = "Excellent Match! Your resume strongly matches this job."
        overall_advice = "Your resume is well aligned with this job. Focus on presenting your projects and achievements clearly."
    elif match_percentage >= 60:
        match_message = "Good Match! Your resume matches many of the required skills."
        overall_advice = "Your resume has a good foundation. Improve it by addressing the missing technical skills."
    else:
        match_message = "Needs Improvement. Consider adding relevant skills and projects."
        overall_advice = "Your resume needs improvement for this role. Focus on the missing skills and relevant projects."

    latest_report = f"""
CLOUD AI RESUME ANALYZER

Match Score: {match_percentage:.0f}%

ATS Keyword Score: {ats_score:.0f}%

Resume Skills:
{", ".join(resume_skills)}

Required Skills:
{", ".join(jd_skills)}

Matching Skills:
{", ".join(matching_skills)}

Missing Skills:
{", ".join(missing_skills)}

Recommendations:
{" ".join(recommendations)}

Overall Recommendation:
{overall_advice}
"""

    return f"""
<!DOCTYPE html>
<html>

<head>

    <title>Cloud AI Resume Analyzer</title>

    <style>

        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            margin: 0;
            padding: 40px 20px;
        }}

        .container {{
            max-width: 800px;
            margin: auto;
            background: white;
            padding: 35px;
            border-radius: 14px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }}

        h1 {{
            text-align: center;
            color: #222;
            margin-bottom: 30px;
        }}

        h2 {{
            color: #333;
            font-size: 21px;
        }}

        .score {{
            text-align: center;
            font-size: 42px;
            font-weight: bold;
            margin: 20px;
            padding: 20px;
            border-radius: 12px;
            background-color: #f1f1f1;
        }}

        .progress {{
            width: 100%;
            height: 24px;
            background-color: #ddd;
            border-radius: 15px;
            overflow: hidden;
            margin: 20px 0;
        }}

        .progress-bar {{
            height: 24px;
            width: {match_percentage:.0f}%;
            background-color: green;
        }}

        .match-message {{
            text-align: center;
            font-size: 18px;
            margin: 20px 0;
            padding: 14px;
            background-color: #f1f1f1;
            border-radius: 8px;
        }}

        .section {{
            margin-top: 28px;
        }}

        .skills {{
            padding: 18px;
            background-color: #f1f1f1;
            border-radius: 10px;
            line-height: 2;
        }}

        .badge {{
            display: inline-block;
            padding: 7px 13px;
            margin: 4px;
            border-radius: 20px;
            background-color: #e8f0fe;
            color: #1a73e8;
            font-size: 14px;
            font-weight: bold;
        }}

        .button {{
            display: block;
            text-align: center;
            margin-top: 20px;
            padding: 14px;
            background-color: #333;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            font-weight: bold;
        }}

        .button:hover {{
            background-color: #555;
        }}

        @media (max-width: 600px) {{

            body {{
                padding: 20px 10px;
            }}

            .container {{
                padding: 20px;
            }}

            .score {{
                font-size: 34px;
            }}

        }}

    </style>

</head>

<body>

<div class="container">

    <h1>Cloud AI Resume Analyzer</h1>

    <div class="score">
        {match_percentage:.0f}%
    </div>

    <div class="progress">
        <div class="progress-bar"></div>
    </div>

    <div class="match-message">
        {match_message}
    </div>

    <div class="section">

        <h2>ATS Keyword Score</h2>

        <div class="skills">

            {ats_score:.0f}% of the required technical skills
            were found in your resume.

        </div>

    </div>

    <div class="section">

        <h2>Overall Recommendation</h2>

        <div class="skills">

            {overall_advice}

        </div>

    </div>

    <div class="section">

        <h2>Resume Skills</h2>

        <div class="skills">

            {"".join(f'<span class="badge">{skill}</span>' for skill in resume_skills)
            if resume_skills else "No skills detected"}

        </div>

    </div>

    <div class="section">

        <h2>Required Skills</h2>

        <div class="skills">

            {"".join(f'<span class="badge">{skill}</span>' for skill in jd_skills)
            if jd_skills else "No technical skills detected"}

        </div>

    </div>

    <div class="section">

        <h2>Matching Skills</h2>

        <div class="skills">

            {"".join(f'<span class="badge">{skill}</span>' for skill in matching_skills)
            if matching_skills else "No matching skills"}

        </div>

    </div>

    <div class="section">

        <h2>Missing Skills</h2>

        <div class="skills">

            {"".join(f'<span class="badge">{skill}</span>' for skill in missing_skills)
            if missing_skills else "No missing skills"}

        </div>

    </div>

    <div class="section">

        <h2>Recommendations</h2>

        <div class="skills">

            {"<br>".join(recommendations)
            if recommendations
            else "Your resume matches all detected technical skills!"}

        </div>

    </div>

    <div class="section">

        <h2>Resume Improvement Tips</h2>

        <div class="skills">

            <p>Highlight projects related to the target job.</p>

            <p>Mention technologies you actually used.</p>

            <p>Add measurable results to project descriptions.</p>

            <p>Keep your resume concise and ATS-friendly.</p>

        </div>

    </div>

    <a class="button" href="/download">
        Download Analysis Report
    </a>

    <a class="button" href="/">
        Analyze Another Resume
    </a>

</div>

</body>

</html>
"""


@app.route("/download")
def download():

    return Response(
        latest_report,
        mimetype="text/plain",
        headers={
            "Content-Disposition": "attachment; filename=resume_analysis.txt"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
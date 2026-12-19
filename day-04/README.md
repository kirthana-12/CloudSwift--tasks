# Day 04 – Structured Resume Parsing with Gemini and Pydantic

## Objective
Convert unstructured resume text into structured, validated JSON using the Gemini API and Pydantic.

## Technologies Used
- Python
- Google Gemini API (`gemini-3.5-flash-lite`)
- `google-genai` – Gemini Python SDK
- `pydantic` – data schema and validation
- `Enum` – predefined domain choices
- `python-dotenv` – API key configuration

## Features
- Extracts candidate name, email, technical skills, experience and primary domain.
- Uses a Pydantic `CandidateProfile` model to validate output.
- Restricts the primary domain to Backend, Frontend, AI/ML, Cloud/DevOps or Other.
- Generates formatted JSON using Gemini structured output.
- Tests three different resume text formats.

## Project Structure

```text
CloudSwift-tasks/
├── .env                 # Private API key
├── .gitignore
└── day-04/
    ├── main.py
    └── README.md
```

## Setup and Execution

From the repository root, activate your existing virtual environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install google-genai python-dotenv pydantic
```

Ensure the root `.env` file contains your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

Keep `.env` and `.venv/` in `.gitignore`. Never commit your actual API key.

Run the program from the `day-04` directory:

```powershell
cd day-04
python main.py
```

## How It Works
1. Load the API key and initialize the Gemini client.
2. Define the `Domain` Enum and `CandidateProfile` Pydantic model.
3. Send resume text to Gemini using structured output configuration:

```python
response_mime_type="application/json"
response_schema=CandidateProfile
```

4. Retrieve the parsed response or validate the JSON using `model_validate_json()`.
5. Print the candidate profile using `model_dump_json(indent=4)`.

## Example Output

```json
{
    "name": "Rahul Sharma",
    "email": "rahul@example.com",
    "skills": ["Python", "Django", "PostgreSQL", "REST API"],
    "experience_years": 2.0,
    "primary_domain": "Backend"
}
```

The email above is an illustrative placeholder.

## Test Results

| Candidate | Resume format | Experience | Domain | Result |
| --- | --- | --- | --- | --- |
| Rahul Sharma | Clean | 2 years | Backend | Passed |
| Priya R | Messy / informal | 1.5 years | Frontend | Passed |
| Arjun Kumar | Professional | 3 years | AI/ML | Passed |

All three sample resumes produced structured JSON during the original program run.

## Key Learnings
- Defining structured data using Pydantic `BaseModel`.
- Using Enum to restrict allowed values.
- Generating JSON with Gemini's `response_schema` and `response_mime_type`.
- Parsing and validating AI-generated output.
- Managing API keys securely with environment variables.

## Limitations
The program processes resume text, not PDF or Word files directly. Schema validation checks data structure and types, but does not guarantee factual extraction accuracy or verify email addresses. Missing or ambiguous resume information requires additional handling for production use.

## Conclusion
Day 04 demonstrates how Gemini and Pydantic can convert unstructured resume text into machine-readable candidate profiles for recruitment applications.

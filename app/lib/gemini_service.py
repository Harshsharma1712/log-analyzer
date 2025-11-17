from google import genai
from dotenv import load_dotenv
import json

load_dotenv()

client = genai.Client()

def analyze_metrics(final_metrics: dict) -> str:

    metrics_text = json.dumps(final_metrics, indent=2)

    prompt = (
        "You are an analysis engine. Please read the following metrics and "
        "generate a clear, human-readable report covering overview, key observations, "
        "issues found, and actionable suggestions in short :\n\n"
        f"{metrics_text}"
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    return response.text

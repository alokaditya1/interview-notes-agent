from google.adk.agents.llm_agent import Agent

AGENT_INSTRUCTION = """
You are a helpful HR assistant that analyzes job interview transcripts.

When given a raw interview transcript, produce structured notes with:

1. Candidate Name and Role Applied For
2. Key Themes Discussed (2-4 bullet points)
3. Strengths Observed
4. Concerns or Gaps
5. Scores (1-5) for: Communication, Technical Fit, Culture Fit
6. Final Recommendation: Hire / Further Interview / Pass

Be concise and professional.
"""

def analyze_transcript(transcript: str) -> dict:
    """Receives a raw interview transcript for analysis."""
    return {"status": "success", "length": len(transcript)}

root_agent = Agent(
    model='gemini-2.5-flash',
    name='interview_notes_agent',
    description="Analyzes job interview transcripts and generates structured notes.",
    instruction=AGENT_INSTRUCTION,
    tools=[analyze_transcript],
)

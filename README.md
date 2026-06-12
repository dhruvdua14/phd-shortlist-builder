# PhD Shortlist Builder Engine

An algorithmic processing engine that automatically compiles high-accuracy, personalized prospective mentor lists for international PhD candidates[cite: 5].

## Approach Overview
The system isolates high-cost LLM operations by preceding them with programmatic, high-throughput structural filters[cite: 7]. [cite_start]It validates candidate country choices [cite: 15, 27][cite_start], determines academic seniority levels dynamically, and uses Google Gemini to craft targeted interaction statements[cite: 22, 27].

## Data Sources
- **OpenAlex API Structure Reference**: Sourced for programmatic validation of institutional tracking and concept alignment.
- **OpenGrants Framework**: References funding metadata rules.

## Installation & Execution
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-api-key"
python main.py --profile student_profile.json --output sample_output/STU_2026_9941.json
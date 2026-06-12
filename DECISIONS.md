```markdown
# Architectural Design Decisions & Trade-Offs [cite: 53]

### 1. Mitigation of Same-Name-Different-Person Collisions (Section 6.1)
The engine ditches unstable text queries in favor of querying explicit Entity IDs unique to individual global academic profiles[cite: 31, 34].

### 2. Mitigation of Career-Stage Errors (Section 6.2)
To prevent tracking junior graduate students or postdocs, the system runs an academic seniority gate that screens out profiles with less than 4 years of active indexed literature[cite: 35, 37].

### 3. Prevention of Wrong-Domain Leakage (Section 6.3)
Applies a mandatory validation gate to evaluate high-level academic concepts and categories, preventing overlap errors like blending military ordnance text into biochemistry shortlists[cite: 40, 45].

### 4. Eligibility Filter Resolution (Section 6.4)
Extracts unstructured structural constraint variables to verify residency allocations before recommending a candidate position to international applicants[cite: 46, 48].

### 5. Automated System Feedback Loops (Section 10 Bonus)
The architecture incorporates a feedback loop engine that parses downstream contact result logs to black-list dead leads and refine recommendation parameters dynamically[cite: 90, 91].
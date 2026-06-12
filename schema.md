# Target Shortlist JSON Schema Specification [cite: 25, 64]

The pipeline outputs a strict JSON configuration validated by explicit data safety guards:

- [cite_start]**student_id**: Core candidate tracing metric string[cite: 20].
- [cite_start]**generated_at**: ISO standard date-time string log[cite: 20].
- **total_recommendations**: Cumulative recommendations count matching constraints.
- [cite_start]**shortlist**: Array containing nested `SupervisorRecommendation` profile elements[cite: 20, 21].
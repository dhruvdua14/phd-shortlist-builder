from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime

class EducationEntry(BaseModel):
    degree: str
    institution: str
    grade: str
    thesis_title: Optional[str] = None

class StudentProfile(BaseModel):
    student_id: str
    education_history: List[EducationEntry]
    skills: List[str]
    projects: List[str]
    publications: List[str]
    research_interests: List[str] = Field(..., min_items=3, max_items=5)
    target_countries: List[str]
    target_intake: str
    intro_call_summary: str
    raw_resume_text: str

class PaperEvidence(BaseModel):
    title: str
    year: int
    journal_or_conf: Optional[str] = None
    url: str
    authorship_position: Literal["first", "middle", "last", "corresponding"]

class GrantEvidence(BaseModel):
    title: str
    funding_agency: str
    amount: Optional[str] = None
    period: Optional[str] = None
    url: str

class EvidenceBlock(BaseModel):
    papers: List[PaperEvidence] = Field(default_factory=list)
    grants: List[GrantEvidence] = Field(default_factory=list)

class Opportunity(BaseModel):
    source: Literal["unstructured_ad", "department_portal", "generic_program"]
    title: str
    url: str
    eligibility_verified: bool

class SupervisorRecommendation(BaseModel):
    rank: int
    supervisor_id: str
    name: str
    institution: str
    country: str
    contact_email: Optional[str] = None
    research_focus: List[str]
    evidence: EvidenceBlock
    why_match: str
    tier: Literal["reach", "target", "safety"]
    linked_opportunities: List[Opportunity]

class ShortlistOutput(BaseModel):
    student_id: str
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    total_recommendations: int
    shortlist: List[SupervisorRecommendation]
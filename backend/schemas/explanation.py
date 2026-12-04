
from typing import List
from pydantic import BaseModel, Field


class ObservationExplanation(BaseModel):
    test_name: str
    simple_explanation: str
    result_context: str
    doctor_discussion_note: str


class MedicalReportExplanation(BaseModel):
    report_summary: str
    observations: List[ObservationExplanation] = Field(
        default_factory=list
    )
    doctor_questions: List[str] = Field(default_factory=list)
    safety_note: str

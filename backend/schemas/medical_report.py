
from typing import List, Optional
from pydantic import BaseModel, Field


class MedicalObservation(BaseModel):
    test_name: str = Field(
        description="Name of the medical test exactly as shown in the report"
    )
    value: Optional[str] = Field(
        default=None,
        description="Reported result, preserving its original formatting"
    )
    unit: Optional[str] = Field(
        default=None,
        description="Unit exactly as shown in the report"
    )
    reference_range: Optional[str] = Field(
        default=None,
        description="Reference range exactly as shown in the report"
    )
    report_flag: Optional[str] = Field(
        default=None,
        description="Flag printed in the report, such as H, L, High or Low"
    )
    source_text: str = Field(
        description="Exact source text supporting this extracted observation"
    )
    needs_verification: bool = Field(
        default=False,
        description="True if the extracted information is unclear or incomplete"
    )


class MedicalReportExtraction(BaseModel):
    report_type: Optional[str] = None
    observations: List[MedicalObservation] = Field(default_factory=list)
    extraction_warnings: List[str] = Field(default_factory=list)

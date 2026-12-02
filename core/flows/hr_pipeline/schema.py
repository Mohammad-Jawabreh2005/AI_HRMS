from pydantic import BaseModel, Field


class HRPipelineState(BaseModel):
    candidate_id: int | None = None
    job_position_id: int | None = None

    # Inputs
    candidate_resume: str = ""
    job_title: str = ""
    job_description: str = ""
    required_skills: str = ""

    # Outputs
    screening_output: dict[str, object] = Field(default_factory=dict)
    interview_output: dict[str, object] | None = None
    final_output: dict[str, object] = Field(default_factory=dict)
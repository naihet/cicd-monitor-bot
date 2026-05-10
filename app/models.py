from pydantic import BaseModel

class CICDPayload(BaseModel):
    repository: str
    branch: str
    commit: str
    author: str
    status: str
    reason: str
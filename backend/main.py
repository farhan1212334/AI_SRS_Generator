from fastapi import FastAPI
from pydantic import BaseModel

from agents.graph import graph

app = FastAPI(title="AI SRS Generator API")


class SRSRequest(BaseModel):
    idea: str


class SRSResponse(BaseModel):
    requirements: str
    actors: str
    uml: str   # UML is now TEXT
    srs: dict
    docx_path: str
    pdf_path: str


@app.post("/generate_srs", response_model=SRSResponse)
def generate_srs_api(request: SRSRequest):

    result = graph.invoke({
        "idea": request.idea
    })

    return {
        "requirements": result["requirements"],
        "actors": result["actors"],
        "uml": result["uml"],
        "srs": result["srs"],
        "docx_path": result["docx_path"],
        "pdf_path": result["pdf_path"]
    }
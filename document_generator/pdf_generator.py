from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
import os
from datetime import datetime


class SRSPdfGenerator:

    def __init__(self, output_dir="outputs"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate(self, srs_data, filename="SRS.pdf"):

        file_path = os.path.join(self.output_dir, filename)
        doc = SimpleDocTemplate(file_path, pagesize=letter)

        styles = getSampleStyleSheet()
        content = []

        # Title
        content.append(Paragraph("Software Requirement Specification (SRS)", styles["Title"]))
        content.append(Spacer(1, 12))

        content.append(Paragraph(f"Generated on: {datetime.now()}", styles["Normal"]))
        content.append(Spacer(1, 12))

        # Problem Statement
        content.append(Paragraph("1. Problem Statement", styles["Heading2"]))
        content.append(Paragraph(str(srs_data.get("problem_statement", "")), styles["Normal"]))
        content.append(Spacer(1, 12))

        # Functional Requirements
        content.append(Paragraph("2. Functional Requirements", styles["Heading2"]))
        for item in srs_data.get("functional_requirements", []):
            content.append(Paragraph(f"- {item}", styles["Normal"]))

        content.append(Spacer(1, 12))

        # Non Functional
        content.append(Paragraph("3. Non-Functional Requirements", styles["Heading2"]))
        for item in srs_data.get("non_functional_requirements", []):
            content.append(Paragraph(f"- {item}", styles["Normal"]))

        content.append(Spacer(1, 12))

        # Actors
        content.append(Paragraph("4. Actors", styles["Heading2"]))
        for item in srs_data.get("actors", []):
            content.append(Paragraph(f"- {item}", styles["Normal"]))

        content.append(Spacer(1, 12))

        # User Stories
        content.append(Paragraph("5. User Stories", styles["Heading2"]))
        for item in srs_data.get("user_stories", []):
            content.append(Paragraph(f"- {item}", styles["Normal"]))

        content.append(Spacer(1, 12))

        # Assumptions
        content.append(Paragraph("6. Assumptions", styles["Heading2"]))
        for item in srs_data.get("assumptions", []):
            content.append(Paragraph(f"- {item}", styles["Normal"]))

        # Build PDF
        doc.build(content)

        return file_path
from docx import Document
from datetime import datetime
import os


class SRSDocxGenerator:

    def __init__(self, output_dir="outputs"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate(self, srs_data, filename="SRS.docx"):
        """
        srs_data = dictionary containing structured SRS output
        """

        doc = Document()

        # Title
        doc.add_heading("Software Requirement Specification (SRS)", 0)

        doc.add_paragraph(f"Generated on: {datetime.now()}")

        # Problem Statement
        doc.add_heading("1. Problem Statement", level=1)
        doc.add_paragraph(srs_data.get("problem_statement", ""))

        # Functional Requirements
        doc.add_heading("2. Functional Requirements", level=1)
        for fr in srs_data.get("functional_requirements", []):
            doc.add_paragraph(f"• {fr}")

        # Non-Functional Requirements
        doc.add_heading("3. Non-Functional Requirements", level=1)
        for nfr in srs_data.get("non_functional_requirements", []):
            doc.add_paragraph(f"• {nfr}")

        # Actors
        doc.add_heading("4. Actors", level=1)
        for actor in srs_data.get("actors", []):
            doc.add_paragraph(f"• {actor}")

        # User Stories
        doc.add_heading("5. User Stories", level=1)
        for story in srs_data.get("user_stories", []):
            doc.add_paragraph(f"• {story}")

        # Assumptions
        doc.add_heading("6. Assumptions", level=1)
        for assumption in srs_data.get("assumptions", []):
            doc.add_paragraph(f"• {assumption}")

        # Save file
        file_path = os.path.join(self.output_dir, filename)
        doc.save(file_path)

        return file_path
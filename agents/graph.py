from document_generator.docx_generator import SRSDocxGenerator

from agents.tools import (
    generate_requirements,
    generate_actors,
    generate_plantuml,
    generate_srs
)


class SimpleGraph:

    def invoke(self, state):

        idea = state["idea"]

        requirements = generate_requirements(idea)
        actors = generate_actors(idea)

        # UML now structured (NOT SINGLE STRING ONLY)
        uml_code = generate_plantuml(idea)

        srs_data = generate_srs(idea)

        # DOCX now uses FULL ENGLISH document
        docx_gen = SRSDocxGenerator()

        docx_path = docx_gen.generate(
            srs_data,
            filename="SRS.docx"
        )

        pdf_path = ""

        return {
            "requirements": requirements,
            "actors": actors,

            # still string (backend safe)
            "uml": uml_code,

            "srs": srs_data,

            "docx_path": docx_path,
            "pdf_path": pdf_path
        }


graph = SimpleGraph()
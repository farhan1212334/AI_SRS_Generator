from document_generator.docx_generator import SRSDocxGenerator

srs_data = {
    "problem_statement": "Test system",
    "functional_requirements": ["Login", "Signup"],
    "non_functional_requirements": ["Fast response"],
    "actors": ["User"],
    "user_stories": ["As a user I can login"],
    "assumptions": ["Internet required"]
}

gen = SRSDocxGenerator()
path = gen.generate(srs_data)

print("Generated:", path)
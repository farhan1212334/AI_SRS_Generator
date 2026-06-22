from agents.tools import (
    generate_requirements,
    generate_actors,
    generate_plantuml,
    generate_srs
)

idea = "Online Food Delivery System"

print("\nFUNCTIONAL REQUIREMENTS")
print(generate_requirements(idea))

print("\nACTORS")
print(generate_actors(idea))

print("\nPLANTUML")
print(generate_plantuml(idea))

print("\nFULL SRS")
print(generate_srs(idea))
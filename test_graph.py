from agents.graph import graph

state = {
    "idea": "Online Food Delivery System",
    "requirements": "",
    "actors": "",
    "uml": "",
    "srs": ""
}

result = graph.invoke(state)

print("\n====== REQUIREMENTS ======\n")
print(result["requirements"])

print("\n====== ACTORS ======\n")
print(result["actors"])

print("\n====== UML ======\n")
print(result["uml"])

print("\n====== FULL SRS ======\n")
print(result["srs"])
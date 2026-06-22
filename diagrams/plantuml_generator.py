
from plantuml import PlantUML
import os
import urllib.parse
import requests

server = PlantUML(url="http://www.plantuml.com/plantuml/img/")


def encode_plantuml(text: str) -> str:
    """Encode PlantUML text for server URL"""
    def encode64(data):
        import zlib, base64
        zlibbed_str = zlib.compress(data.encode("utf-8"))
        return base64.b64encode(zlibbed_str).decode("utf-8")

    return encode64(text)


def save_uml(uml_code, filename):
    os.makedirs("outputs", exist_ok=True)

    path = os.path.join("outputs", filename)

    encoded = encode_plantuml(uml_code)
    url = f"http://www.plantuml.com/plantuml/png/{encoded}"

    response = requests.get(url)

    with open(path, "wb") as f:
        f.write(response.content)

    return path


def generate_all_diagrams(idea, uml_dict):

    paths = {}

    for name, code in uml_dict.items():
        filename = f"{name}.png"
        paths[name] = save_uml(code, filename)

    return paths
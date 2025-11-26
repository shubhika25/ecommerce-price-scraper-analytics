import re

def clean_product_name(name: str):
    if not name:
        return None

    name = re.sub(r"[\(\[].*?[\)\]]", "", name)

    name = name.replace("-", " ")
    name = re.sub(r"\s+", " ", name)

    return name.strip()

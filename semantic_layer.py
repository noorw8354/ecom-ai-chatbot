import yaml
import os

def load_semantic_context(yml_path: str) -> str:
    with open(yml_path, 'r') as f:
        schema = yaml.safe_load(f)

    context = ""
    for model in schema['models']:
        context += f"Table: {model['name']}\n"
        context += f"Description: {model['description']}\n"
        context += "Columns:\n"
        for col in model['columns']:
            context += f"  - {col['name']}: {col['description']}\n"
        context += "\n"
    return context

if __name__ == "__main__":
    yml_path = os.path.join(
        "dbt_project", "models", "marts", "schema.yml"
    )
    context = load_semantic_context(yml_path)
    print(context)
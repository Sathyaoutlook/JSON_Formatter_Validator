import json

def format_json(file_path):
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
        formatted = json.dumps(data, indent=4)
        print("✅ Valid JSON:")
        print(formatted)
    except Exception as e:
        print(f"❌ Invalid JSON: {e}")

if __name__ == "__main__":
    path = input("Enter JSON file path: ").strip()
    format_json(path)
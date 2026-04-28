import json

def validate_output(output):
    try:
        data = json.loads(output)
        required_keys = ["summary_en", "summary_ar", "pros", "cons", "sentiment", "confidence"]

        for key in required_keys:
            if key not in data:
                return False

        return True

    except:
        return False
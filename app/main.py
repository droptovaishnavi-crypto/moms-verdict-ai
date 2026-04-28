from summarizer import generate_moms_verdict
import json

# ✅ Correct file path
with open("data/reviews.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("\n🚀 Running Moms Verdict AI\n")

for product in data:
    print(f"\n📦 Product: {product['product_name']}")

    try:
        result = generate_moms_verdict(product)
        print(result)

    except Exception as e:
        print("❌ Error:", str(e))


# 🧪 Optional: Run evaluation
try:
    from evaluator import run_evaluation

    print("\n🧪 Running Evaluations...\n")
    results = run_evaluation()
    print(results)

except:
    print("\n⚠️ Evaluation not available")
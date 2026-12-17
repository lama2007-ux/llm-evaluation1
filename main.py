
import json

from model import generate_sql
from evaluate import execute_sql, evaluate

# Load the golden dataset

with open("dataset/questions.json", "r") as file:
    dataset = json.load(file)

total = len(dataset)
passed = 0

print("\n===== LLM EVALUATION HARNESS =====\n")

for item in dataset:

    question_id = item["id"]
    question = item["question"]
    expected = item["expected_result"]

    print(f"\nQuestion {question_id}: {question}")

    try:
        # Generate SQL using AI
        generated_sql = generate_sql(question)

        print("Generated SQL:", generated_sql)
        print("Expected Result:", expected)
        print("Actual Result:", actual)

        # Execute generated SQL
        actual = execute_sql(generated_sql)

        print("Actual Result:", actual)

        # Evaluate the result
        result = evaluate(generated_sql, expected)

        if result:
            passed += 1
            print("Status: PASS")
        else:
            print("Status: FAIL")

    except Exception as e:
        print("Error:", e)
        print("Status: ERROR")


# Calculate final performance

accuracy = (passed / total) * 100 if total else 0

print("\n===== FINAL EVALUATION REPORT =====")

print("Total Questions:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print(f"Pass Rate: {accuracy:.2f}%")

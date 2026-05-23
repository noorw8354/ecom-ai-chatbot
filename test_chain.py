import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from chatbot.chain import ask

# Test questions
questions = [
    "which product category makes the most revenue?",
]

for question in questions:
    print("\n" + "="*60)
    result = ask(question)
    print(f"\n✅ ANSWER:\n{result['answer']}")
    if 'error' in result:
        print(f"❌ ERROR: {result['error']}")
    print("="*60)
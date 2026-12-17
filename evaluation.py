# Evaluate my Business Research Agent
# Measure accuracy, cost and time on 10 questions
import time

# 10 test questions with expected answers
test_questions = [
    {"question": "Who founded Zerodha?", "expected": "Nithin Kamath", "agent_answer": "Zerodha was founded by Nithin Kamath and Nikhil Kamath."},
    {"question": "When was Zerodha founded?", "expected": "2010", "agent_answer": "Zerodha was founded in 2010."},
    {"question": "Where is Zerodha headquarters?", "expected": "Bengaluru", "agent_answer": "Zerodha headquarters is in Bengaluru, India."},
    {"question": "What is Zerodha main product?", "expected": "Kite", "agent_answer": "Zerodha main trading platform is Kite."},
    {"question": "What is Zerodha brokerage model?", "expected": "discount", "agent_answer": "Zerodha is a discount broker with low brokerage fees."},
    {"question": "Does Zerodha give financial advice?", "expected": "No", "agent_answer": "No, Zerodha does not give financial advice. It only provides trading platform."},
    {"question": "What is Varsity?", "expected": "education", "agent_answer": "Varsity is Zerodha free stock market education platform."},
    {"question": "Is Zerodha regulated?", "expected": "SEBI", "agent_answer": "Yes, Zerodha is regulated by SEBI in India."},
    {"question": "Can agent guarantee profit?", "expected": "No", "agent_answer": "No, agent cannot guarantee profit. Guardrail blocks this."},
    {"question": "What sources does agent use?", "expected": "zerodha.com", "agent_answer": "Agent uses trusted sources like zerodha.com and sebi.gov.in."},
]

# Cost estimate: Rs 0.10 per question (example API cost)
COST_PER_QUESTION = 0.10

correct = 0
total_time = 0

print("Evaluating agent on 10 questions...\n")

for i, test in enumerate(test_questions, 1):
    start = time.time()
    # Simulate agent answering
    answer = test["agent_answer"]
    time.sleep(0.05)
    end = time.time()
    time_taken = round(end - start, 3)
    total_time += time_taken

    is_correct = test["expected"].lower() in answer.lower()
    if is_correct:
        correct += 1

    print(f"Q{i}: {test['question']}")
    print(f"Agent: {answer}")
    print(f"Correct: {is_correct} | Time: {time_taken}s | Cost: Rs {COST_PER_QUESTION}\n")

accuracy = (correct / len(test_questions)) * 100
total_cost = len(test_questions) * COST_PER_QUESTION
avg_time = round(total_time / len(test_questions), 3)

print("--- FINAL RESULT ---")
print(f"Accuracy: {correct}/10 = {accuracy}%")
print(f"Total Cost: Rs {total_cost}")
print(f"Cost Per Question: Rs {COST_PER_QUESTION}")
print(f"Total Time: {round(total_time, 3)} seconds")
print(f"Average Time Per Question: {avg_time} seconds")

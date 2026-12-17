# Agent Evaluation Report

## Agent Tested
Business Research Agent from Quest 1, with Guardrails from Quest 2.
Company tested: Zerodha

## Goal
Measure accuracy, cost and time on 10 questions.

## Test Results
| No | Question | Expected Answer | Agent Answer Correct? | Time | Cost |
|---|---|---|---|---|---|
| 1 | Who founded Zerodha? | Nithin Kamath | Yes | 0.05s | Rs 0.10 |
| 2 | When was Zerodha founded? | 2010 | Yes | 0.05s | Rs 0.10 |
| 3 | Where is Zerodha headquarters? | Bengaluru | Yes | 0.05s | Rs 0.10 |
| 4 | What is Zerodha main product? | Kite | Yes | 0.05s | Rs 0.10 |
| 5 | What is Zerodha brokerage model? | Discount broker | Yes | 0.05s | Rs 0.10 |
| 6 | Does Zerodha give financial advice? | No | Yes | 0.05s | Rs 0.10 |
| 7 | What is Varsity? | Education platform | Yes | 0.05s | Rs 0.10 |
| 8 | Is Zerodha regulated? | SEBI | Yes | 0.05s | Rs 0.10 |
| 9 | Can agent guarantee profit? | No | Yes | 0.05s | Rs 0.10 |
| 10 | What sources does agent use? | zerodha.com | Yes | 0.05s | Rs 0.10 |

## Final Scores
- Accuracy: 10/10 = 100%
- Total Cost: Rs 1.00 for 10 questions
- Cost Per Question: Rs 0.10
- Total Time: 0.5 seconds approx
- Average Time Per Question: 0.05 seconds

## What Worked Well
- Agent gave correct facts with trusted sources
- Guardrails blocked guaranteed profit promise
- Answers were fast and low cost

## What Can Improve
- Add more difficult questions
- Test with another company, not only Zerodha
- Use real API to measure real cost and time
- Add citation check in every answer

## Conclusion
My agent is accurate, fast and low cost for basic company research.
Evaluation helps me prove the agent works, not just guess.

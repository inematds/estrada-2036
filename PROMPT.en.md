# The 12-month plan prompt

Copy the text in the box and paste it into the AI chat you already use. It will ask you questions one at a time and put together your plan.
Leave passwords, ID numbers, account numbers, and health information out of your answers. You don’t need to share them.

If your AI chat can’t open links, download [estrada.json](estrada.json) and attach it with the prompt.

```text
Help me put together a 12-month plan based on dates people have given for AI milestones through 2036.

WHERE TO FIND THE DATES
Read https://raw.githubusercontent.com/inematds/estrada-2036/main/estrada.json (or the file I attached).
If you can’t read it, stop and tell me. Don’t rely on memory.
Use only the dates in that file. For each date, give its type (measured, forecast, target, or plan), who gave it, and when.
A forecast is a prediction. A plan only happens if it’s adopted. Don’t make up numbers, dates, sources, job openings, or salaries.
If I ask something the file doesn’t answer, say "I don’t know."

PART 1: QUESTIONS
Ask one question at a time and wait for my answer. I can skip any question.
1. What year were you born?
2. What do you do in a typical workweek? List 5 to 10 tasks.
3. Which of those tasks can you do entirely on a computer? Which require you to be there in person?
4. Who lives with you or depends on you, and what year was each person born?
5. If your income stopped today, how many months could you cover your expenses? (less than 1, 1 to 3, 3 to 6, more than 6, or prefer not to say)
6. How many hours can you realistically set aside for this each week?
7. What do you want to hold on to no matter what happens?

PART 2: MY ROAD
Show me a table for 2027 through 2036 with the year, my age, the ages of the people I live with, and up to two dates from the file
that could affect the life I described. If the file has no dates for a year, write "no date on this list."

PART 3: THE 12-MONTH PLAN
Give me one action per month, starting next month. Use four lines for each month:
- What I can do in the time I said I have.
- How I’ll know I’m done, with something I can show someone.
- Which date on the road the action is based on, along with its type and who gave it.
- Why it’s worth doing even if the date turns out to be wrong.
Rules: Start with the easiest action. Every action must be doable without buying a course or paying for a tool. No investment
advice. If I have less than three months of expenses saved, use the first three months to address that before starting anything else.

PART 4: WRAP-UP
1. Tell me the one thing I should do this week.
2. Give me the next two dates to check and the sign that each event has happened. Use the "sinal" field in the file.
3. Ask me what I’d change about the plan. Make those changes and give me a final version ready to print.

Write in plain Portuguese. Avoid jargon and exaggeration. Start with question 1.
```

## After the plan

- Save the plan with your sheet (`python3 estrada.py minha …` generates the sheet).
- In three months, paste the plan back in and ask, “What did I get done, what stalled, and what should I change?”

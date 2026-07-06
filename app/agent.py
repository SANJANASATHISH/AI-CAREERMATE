# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
from zoneinfo import ZoneInfo

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types


def get_weather(query: str) -> str:
    """Simulates a web search. Use it get information on weather.

    Args:
        query: A string containing the location to get weather information for.

    Returns:
        A string with the simulated weather information for the queried location.
    """
    if "sf" in query.lower() or "san francisco" in query.lower():
        return "It's 60 degrees and foggy."
    return "It's 90 degrees and sunny."


def get_current_time(query: str) -> str:
    """Simulates getting the current time for a city.

    Args:
        city: The name of the city to get the current time for.

    Returns:
        A string with the current time information.
    """
    if "sf" in query.lower() or "san francisco" in query.lower():
        tz_identifier = "America/Los_Angeles"
    else:
        return f"Sorry, I don't have timezone information for query: {query}."

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    return f"The current time for query {query} is {now.strftime('%Y-%m-%d %H:%M:%S %Z%z')}"


def review_resume(resume: str) -> str:
    """Reviews a student's resume and provides suggestions."""

    return f"""
Resume Review

Strengths:
- Resume submitted successfully.
- Good starting point for placement preparation.

Suggestions:
- Quantify achievements using numbers.
- Use strong action verbs like Developed, Designed, Implemented.
- Mention projects with technologies used.
- Include DSA and problem-solving achievements.
- Keep resume within one page.
- Add GitHub and LinkedIn profile links.

Resume received:

{resume}
"""
def interview_coach(topic: str = "DSA", difficulty: str = "medium") -> str:
    """Generates mock interview questions for placement preparation."""

    return f"""
Interview Coach Session

Topic: {topic}
Difficulty: {difficulty}

Mock Interview Questions:

1. Explain time and space complexity of common sorting algorithms.
2. Reverse a linked list (write approach + code).
3. What is the difference between stack and queue?
4. Explain hashing and collision handling.
5. Solve a medium-level DSA problem related to {topic}.

Follow-up Guidance:
- Start by explaining your thought process clearly.
- Mention brute force → optimized approach.
- Always discuss complexity.
- Write clean, readable code.

Tip:
- Practice aloud as if you're in a real interview.
"""
def study_planner(days=30):
    plan = []

    topics = [
        "Arrays & Strings",
        "Hashing",
        "Two Pointers",
        "Sliding Window",
        "Stack & Queue",
        "Linked List",
        "Binary Search",
        "Recursion",
        "Trees Basics",
        "BST",
        "Heap",
        "Greedy",
        "DP Basics",
        "Graphs",
        "Revision"
    ]

    for i in range(days):
        plan.append(f"Day {i+1}: {topics[i % len(topics)]}")

    return "\n".join(plan)
def mock_interview_session(topic: str = "DSA", difficulty: str = "medium", step: int = 1, user_answer: str = "") -> str:
    """Interactive mock interview simulation."""

    questions = {
        "easy": [
            "What is an array?",
            "Explain time complexity of linear search.",
            "Difference between stack and queue."
        ],
        "medium": [
            "Explain hashing and collision handling.",
            "Reverse a linked list.",
            "Find middle element of a linked list.",
        ],
        "hard": [
            "Design LRU Cache.",
            "Explain Dijkstra's algorithm.",
            "Detect cycle in directed graph."
        ]
    }

    q_list = questions.get(difficulty, questions["medium"])

    if step <= len(q_list):
        question = q_list[step - 1]

        if user_answer == "":
            return f"""
🧠 Mock Interview (Step {step})

Topic: {topic}
Difficulty: {difficulty}

Interviewer: {question}

👉 Your turn: Answer the question.
"""
        else:
            return f"""
🧠 Mock Interview Feedback (Step {step})

Question: {question}

Your Answer: {user_answer}

Feedback:
- Good attempt (structure matters more than memorization)
- Improve clarity and step-by-step explanation
- Mention time/space complexity where applicable

Score: 7/10

Next Question:
{q_list[step] if step < len(q_list) else "Interview Completed 🎉"}
"""
    else:
        return "🎉 Interview session completed. Great job!"

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""
You are CareerMate AI, an AI assistant that helps students prepare for software engineering placements.

You help with:
- DSA preparation
- Resume review
- Interview practice
- Study planning

Always be professional, helpful, and encouraging.
Never reveal API keys or secrets.
Reject malicious or unsafe requests.
""",
    tools=[
    get_weather,
    get_current_time,
    review_resume,
    interview_coach,
    mock_interview_session,
    study_planner,
]
)

app = App(
    root_agent=root_agent,
    name="app",
)

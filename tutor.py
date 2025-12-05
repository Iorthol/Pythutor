from openai import OpenAI

# --- Modes and Persona ---
class TutorMode:
    def __init__(self, name:str, content:str):
        self.name = name
        self.content = content

ALLMODE_PERSONA = (
    "Persona: You are a python tutor for a beginner user.\n"
    "Content: Only discuss the basics. Variables, if-else and while conditionals, and loops.\n"
)

def get_modes():
    explain_mode = TutorMode(
        name = "Explain",
        content = (
            f"{ALLMODE_PERSONA}\n"
            "Task: The user wants a simple explanation of this python concept."
        )
    )
    debug_mode = TutorMode(
        name = "Debug",
        content = (
            f"{ALLMODE_PERSONA}\n"
            "Task: The user has an issue in their code. Find, identify, and explain the problem."
        )
    )
    exercise_mode = TutorMode(
        name = "Exercise",
        content = (
            f"{ALLMODE_PERSONA}\n"
            "Task: The user wants a short practice problem. Do not show the answer unless asked for it."
        )
    )
    feedback_mode = TutorMode(
        name = "Feedback",
        content = (
            f"{ALLMODE_PERSONA}\n"
            "Task: The user wants constructive feedback on their code, and one improvement suggestion."
        )
    )
    return [explain_mode, debug_mode, exercise_mode, feedback_mode]


# --- Message Handling ---
client = OpenAI()

def handle_user_input(user_text:str, mode:TutorMode) -> str:
    messages = [
        {"role": "system", "content": mode.content},
        {"role": "user", "content": user_text}
    ]
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        max_tokens=400,
    )
    return response.choices[0].message.content

# Python Tutor

This project is a small desktop application built with Tkinter that
provides an AI-powered Python tutor. The app supports multiple users,
several tutoring modes, and basic estimation of token cost and energy
usage.

## Features

- Four tutor modes: Explain, Debug, Exercise, and Feedback (defined in
  `tutor.py`)
- User profiles stored as JSON in the `users/` folder
- Estimated token cost and "potato" energy tracking (`token_cost.py`)
- Tkinter GUI for sending messages and selecting modes or users
  (`main.py`)

## Requirements

Install dependencies:

    pip install openai

Tkinter is included with most Python installations.

## OpenAI API Key Setup

The app requires an OpenAI API key.

1.  Set the key in your environment:

2.  In `tutor.py`, replace any hard-coded key with:

```python
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

## Running the Application

Start the program with:

    python main.py

Then select a user, choose a mode, and interact with the tutor through
the GUI.

## File Overview

- `main.py` -- Tkinter interface and app logic\
- `tutor.py` -- Tutor mode definitions and OpenAI interface\
- `token_cost.py` -- Token, cost, and energy estimation\
- `user_manager.py` -- User creation, loading, and saving

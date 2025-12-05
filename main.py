import tkinter as tk
from tkinter import scrolledtext
from token_cost import estimate_cost, estimate_potatoes
from user_manager import load_all_users, getmk_user, save_user
from tutor import TutorMode, get_modes, handle_user_input

cost:float
potatoes:float
current_user = None
current_mode:TutorMode = None
modes:list[TutorMode] = get_modes()

def on_send():
    global current_user, cost, potatoes
    # - User Entry
    user_text = input_box.get("1.0", tk.END).strip()
    if not user_text:
        return
    if current_mode is None:
        chat_display.insert(tk.END, "\n[System] Please select a mode first.\n")
        chat_display.see(tk.END)
        return
    chat_display.insert(tk.END, f"You: {user_text}\n")

    # - Prompt and Response Building
    prompt = ( current_mode.content + "\nUser: " + user_text )
    response = handle_user_input(user_text, current_mode) # Call to OpenAI
    chat_display.insert(tk.END, f"Pyth-Tutor:\n{response}\n")
    chat_display.see(tk.END)
    input_box.delete("1.0", tk.END)

    # - Costs
    message_dosh = estimate_cost(prompt, response)
    message_spud = estimate_potatoes(prompt, response)
    if current_user is not None:
        current_user["total_cost"] += message_dosh
        current_user["total_potatoes"] += message_spud
        save_user(current_user)


# --- GUI ---

# - Main window
root = tk.Tk()
root.title("Python Tutor (Prototype)")
root.geometry("560x420")
root.grid_rowconfigure(0, weight=1)     # chat + right panel stretch vertically
root.grid_rowconfigure(1, weight=0)     # input row stays fixed
root.grid_columnconfigure(0, weight=1)  # chat column expands horizontally
root.grid_columnconfigure(1, weight=0)  # button column is fixed width

# - Chat display
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=20)
chat_display.grid(row=0, column=0, padx=10, pady=10, stick="nsew")

# - Input field
input_box = tk.Text(root, width=40, height=3)
input_box.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

# - Send button
send_button = tk.Button(root, text="Send", width=10, command=on_send)
send_button.grid(row=1, column=1, padx=10, pady=(0,10), sticky="e")


# - Right Panel
right_panel = tk.Frame(root)
right_panel.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
right_panel.grid_rowconfigure(0, weight=0)
right_panel.grid_rowconfigure(1, weight=1)
right_panel.grid_rowconfigure(2, weight=0)
right_panel.grid_columnconfigure(0, weight=1)

# - User Selection
 #Selector Function
def open_user_selector():
    global current_user

    select_window = tk.Toplevel(root)
    select_window.title("Select User")
    select_window.geometry("400x300")
    scrollbar = tk.Scrollbar(select_window)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    listbox = tk.Listbox(select_window, yscrollcommand=scrollbar.set)
    listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=listbox.yview)
    users = load_all_users()

    for each in users:
        line = (
            f"{each['name']} |"
            f"Topics: {len(each['learned_topics'])} |"
            f"Cost: ${each['total_cost']:.4f} |"
            f"Potato: {each['total_potatoes']:.4f}"
        )
        listbox.insert(tk.END, line)
    
    def on_select():
        global current_user
        sel = listbox.curselection()
        if not sel: 
            return
        index = sel[0]
        selected = users[index]
        current_user = selected
        chat_display.insert(
            tk.END,
            f"\n--- User Selected: {current_user['name']} ---\n"
        )
        chat_display.see(tk.END)
        select_window.destroy()

    select_botton = tk.Button(select_window, text="Use Selected", command=on_select)
    select_botton.pack(pady=5)

    new_user_entry = tk.Entry(select_window)
    new_user_entry.pack(pady=(10, 2))
    new_user_entry.insert(0, "New user name")

    def create_new_user():
        name = new_user_entry.get().strip()
        if not name:
            return
        new_user = getmk_user(name)
        users.append(new_user)
        line = (f"{new_user['name']} | Topics: 0 | Cost: $0.0000 | Potatoes: 0.0000")
        listbox.insert(tk.END, line)

    new_user_btn = tk.Button(select_window, text="Create New User", command=create_new_user)
    new_user_btn.pack(pady=2)

 #Selector Button
select_user_button = tk.Button(
    right_panel,
    text="Select User",
    width=12,
    command=lambda: open_user_selector()
)
select_user_button.grid(row=0, column=0, pady=(0,10), sticky="n")

# - Mode Buttons
modes_frame = tk.Frame(right_panel)
modes_frame.grid(row=1, column=0)

def set_mode(mode:TutorMode):
    global current_mode
    current_mode = mode
    chat_display.insert(tk.END, f"\n--- {mode.name} Mode ---\n")
    chat_display.see(tk.END)

for each in modes:
    btn = tk.Button(
        modes_frame, 
        text=each.name, 
        width=8, height=2,
        command=lambda e=each: set_mode(e)
    )
    btn.pack(pady=5)

# - Cost Button

def show_user_stats():
    if current_user is None:
        chat_display.insert(tk.END, "\n[System] No user selected.\n")
    else:
        name = current_user["name"]
        cost = current_user["total_cost"]
        potatoes = current_user["total_potatoes"]
        chat_display.insert(
            tk.END,
            f"\n--- Costs from {name} ---\n"
            f"Total cost: ${cost:.6f}\n"
            f"Total potatoes: {potatoes:.4f}\n"
        )
    chat_display.see(tk.END)

stats_button = tk.Button(
    right_panel,
    text="Resource Quote",
    width=12,
    command=show_user_stats
)
stats_button.grid(row=2, column=0, pady=(10, 0), sticky="s")

# - Event Loop
root.mainloop()
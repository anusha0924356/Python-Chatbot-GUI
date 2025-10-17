import tkinter as tk
from tkinter import scrolledtext
import random

# --- Chatbot responses ---
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "how are you": ["I'm just a bot, but I'm doing great!", "All good here!", "Feeling chatty!"],
    "your name": ["I'm PyBot.", "You can call me PyBot!", "I am PyBot, your friendly chatbot."],
    "bye": ["Goodbye!", "See you later!", "Bye! Have a nice day!"],
    "help": ["I can chat with you! Try saying 'hello', 'how are you', 'your name', or 'bye'."],
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "Sorry, I didn't understand that. Can you rephrase?"

# --- GUI Application ---
class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PyBot - Python Chatbot")
        self.root.geometry("500x500")
        self.root.configure(bg="#2C3E50")

        # Chat display
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', bg="#ECF0F1", font=("Helvetica", 12))
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Entry box
        self.entry_box = tk.Entry(root, font=("Helvetica", 12))
        self.entry_box.pack(padx=10, pady=(0,10), fill=tk.X)
        self.entry_box.bind("<Return>", self.send_message)

        # Send button
        self.send_button = tk.Button(root, text="Send", command=self.send_message, bg="#3498DB", fg="white", font=("Helvetica", 12))
        self.send_button.pack(pady=(0,10))

        # Welcome message
        self.display_message("PyBot: Welcome! Type 'help' for instructions.")

    # Display messages in chat area
    def display_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message + "\n")
        self.chat_area.yview(tk.END)
        self.chat_area.config(state='disabled')

    # Handle sending messages
    def send_message(self, event=None):
        user_input = self.entry_box.get().strip()
        if user_input == "":
            return
        self.display_message("You: " + user_input)
        self.entry_box.delete(0, tk.END)

        if "bye" in user_input.lower():
            self.display_message("PyBot: " + random.choice(responses["bye"]))
            self.root.after(1000, self.root.destroy)
            return

        bot_response = get_response(user_input)
        self.display_message("PyBot: " + bot_response)

# --- Run the app ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()

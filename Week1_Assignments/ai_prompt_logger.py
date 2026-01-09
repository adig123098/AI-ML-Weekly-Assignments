# Task 5: Real-World Mini Project
# AI Prompt Logger

from datetime import datetime

# Accept user input
prompt = input("Enter your AI prompt: ")

# Get current timestamp
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Append prompt to file
with open("prompt_history.txt", "a") as file:
    file.write(f"[{timestamp}] {prompt}\n")

print("Prompt saved successfully!")


# My first MP090 Python programme
import json
import re
import os
from datetime import datetime
import matplotlib.pyplot as plt

HISTORY_FILE = "history.json"

project_name = "Prompt Template Manager"
version = 1.0
language = "Python"

print("PROJECT INFORMATION")
print("--------------------")
print("Project:", project_name)
print("Version:", version)
print("Language:", language)


# Read templates from JSON file
def load_templates(filename="templates.json"):
    """Load prompt templates from the JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            templates = data.get("templates", [])
            if not isinstance(templates, list):
                print("Error: templates must be a list.")
                return []
            return templates
    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
    except json.JSONDecodeError:
        print("Error: The JSON file contains invalid formatting.")
    return []

def load_history(filename=HISTORY_FILE):
    """Load the saved history. Return an empty list if there is none."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            history = json.load(file)
            if isinstance(history, list):
                return history
            print("Error: The history file must contain a JSON list.")
            return []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: The history file contains invalid formatting.")
        return []


def save_history(template, values, prompt, filename=HISTORY_FILE):
    """Add one filled prompt to the history file and return the new entry."""
    history = load_history(filename)

    entry = {
        "version": len(history) + 1,
        "template_id": template["id"],
        "template_name": template["name"],
        "values": values,
        "prompt": prompt,
        "word_count": count_words(prompt),
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    history.append(entry)

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)
    except OSError:
        print("Error: Could not save the history file.")
        return None

    return entry 

def format_history_entry(entry):
    """Return one history entry as text, ready to print."""
    return (
        "Version " + str(entry["version"])
        + " | " + entry["saved_at"]
        + " | " + entry["template_name"]
        + " (ID " + str(entry["template_id"]) + ")"
        + " | " + str(entry["word_count"]) + " words"
        + "\n    " + entry["prompt"]
    )


def view_history(filename=HISTORY_FILE):
    """Show every saved prompt, oldest first."""
    history = load_history(filename)

    if not history:
        print("\nNo history yet.")
        return

    print("\nPROMPT HISTORY")
    for entry in history:
        print(format_history_entry(entry))
    print("Total saved prompts:", len(history))             




def test_load_history():
    """Check that load_history always gives back a list."""
    history = load_history()
    if isinstance(history, list):
        print("History test 1 passed")
    else:
        print("History test 1 FAILED")

def display_history(history):
    """Display all prompts saved in the history."""
    print("\nPROMPT HISTORY")

    if not history:
        print("No prompts saved yet.")
        return

    number = 1
    for entry in history:
        print(number, "- Template", entry["template_id"])
        print("   ", entry["prompt"])
        print("    Words:", count_words(entry["prompt"]))
        number = number + 1 

def plot_prompt_lengths(history):
    """Draw a bar chart of how many words each saved prompt has."""
    if not history:
        print("Nothing to plot yet.")
        return

    numbers = []
    lengths = []
    number = 1
    for entry in history:
        numbers.append(number)
        lengths.append(count_words(entry["prompt"]))
        number = number + 1

    plt.bar(numbers, lengths)
    plt.title("Prompt Lengths")
    plt.xlabel("Prompt number")
    plt.ylabel("Number of words")
    plt.savefig("prompt_lengths.png")
    print("Chart saved as prompt_lengths.png") 
    plt.show()

def show_menu():
    """Show the menu and return the user's choice."""
    print("\nMAIN MENU")
    print("1 - Create a prompt")
    print("2 - View history")
    print("3 - Plot prompt lengths")
    print("4 - Quit")
    return input("Choose an option: ")  

def create_prompt(templates, history):
    """Ask for a template, fill it in, and save the new prompt."""
    list_templates(templates)

    try:
        choice = int(input("\nEnter the template ID: "))
    except ValueError:
        print("Please enter a number.")
        return

    template = find_template(templates, choice)

    if template is None:
        print("Template not found")
        return

    print("Template found:", template["name"])

    # Ask for a value for each {placeholder}
    text = template["content"]
    values = {}
    for name in find_placeholders(text):
        values[name] = input("Enter " + name + ": ")

    # Fill the template, save it and show the result
    prompt = fill_template(text, values)
    if prompt is not None:
        entry = save_history(template, values, prompt)
        if entry is None:
            return
        history.append(entry)
        print("\nYOUR PROMPT:")
        print(prompt)
        print("Word count:", count_words(prompt))
        print("Prompts created:", len(history))

def get_template(template_id):
    templates = load_templates()
    return find_template(templates, template_id)
def get_template_by_id(templates, template_id):
    for template in templates:
        if template["id"] == template_id:
            return template
    return None  # no template with that id

def get_template_by_name(name, path="templates.json"):
    templates = load_templates(path)
    for template in templates:
        if template["name"].lower() == name.lower():
            return template
    return None  # nothing matched

def test_retrieval_from_file():
    """Check that templates loaded from templates.json can be found."""
    templates = load_templates()

    # Test 1: the file loaded at least one template
    if len(templates) > 0:
        print("File test 1 passed")
    else:
        print("File test 1 FAILED")
        return  # nothing to test

    first = templates[0]

    # Test 2: find the first template by its ID
    if find_template(templates, first["id"]) == first:
        print("File test 2 passed")
    else:
        print("File test 2 FAILED")

    # Test 3: find the first template by its name
    if get_template_by_name(first["name"]) == first:
        print("File test 3 passed")
    else:
        print("File test 3 FAILED")

    # Test 4: an ID that does not exist gives None
    if find_template(templates, -1) is None:
        print("File test 4 passed")
    else:
        print("File test 4 FAILED")


def generate_prompt(template_id, values):
    # Step 1: find the template
    template = get_template(template_id)
    if template is None:
        return None   # no template with that ID

    # Step 2: fill in the {placeholders}
    prompt = template["content"].format(**values)
    return prompt

def count_words(text):
    """Return how many words are in a piece of text."""
    return len(text.split()) 

def test_count_words():
    """Check that count_words works on template text and filled prompts."""
    sample = [
        {"id": 1, "name": "Email", "text": "Write a {tone} email to {name}"},
        {"id": 2, "name": "Summary", "text": "Summarise {topic}"},
    ]

    # Test 1: raw template text (each {placeholder} counts as one word)
    if count_words(sample[0]["content"]) == 6:
        print("Word test 1 passed")
    else:
        print("Word test 1 FAILED")

    # Test 2: a filled prompt, using fill_template
    prompt = fill_template(sample[0]["content"], {"tone": "friendly", "name": "Sam"})
    if count_words(prompt) == 6:
        print("Word test 2 passed")
    else:
        print("Word test 2 FAILED")

    # Test 3: a value with several words makes the prompt longer
    prompt = fill_template(sample[1]["content"], {"topic": "the history of Kenya"})
    if count_words(prompt) == 5:
        print("Word test 3 passed")
    else:
        print("Word test 3 FAILED")

    # Test 4: empty text
    if count_words("") == 0:
        print("Word test 4 passed")
    else:
        print("Word test 4 FAILED")

# Display the loaded information
def list_templates(templates):
    """Display all available prompt templates."""
    print("\nAVAILABLE PROMPT TEMPLATES")
    for template in templates:
        print(template["id"], "-", template["name"])

def find_placeholders(template):
    return re.findall(r"\{(\w+)\}",template) 

def fill_template(template, values):
    needed = find_placeholders(template)
    missing = [p for p in needed if p not in values]
    if missing:
        print("Missing values for:", missing)
        return None
    for key, val in values.items():
        template = template.replace("{" + key + "}",val)
    return template    



def find_template(templates, template_id):
    """Find a template using its ID."""
    for template in templates:
        if template["id"] == template_id:
            return template

    return None


def count_templates(templates):
    """Return how many templates there are."""
    return len(templates)


def test_count_templates():
    """Check that count_templates gives the right answer."""
    sample = [
        {"id": 1, "name": "A"},
        {"id": 2, "name": "B"},
        {"id": 3, "name": "C"},
    ]

    # Test 1: a list with 3 templates
    if count_templates(sample) == 3:
        print("Test 1 passed")
    else:
        print("Test 1 FAILED")

    # Test 2: an empty list
    if count_templates([]) == 0:
        print("Test 2 passed")
    else:
        print("Test 2 FAILED")

def main():
    """Run the Prompt Template Manager."""
    templates = load_templates()

    if not templates:
        print("No valid templates to work with. Exiting.")
        return

    history = load_history()
    print("Total templates:", count_templates(templates))

    while True:
        choice = show_menu()
        if choice == "1":
            create_prompt(templates, history)
        elif choice == "2":
            view_history()
        elif choice == "3":
            plot_prompt_lengths(load_history())
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")
def show_menu():
    """Show the menu and return the user's choice."""
    print("\nMAIN MENU")
    print("1 - Create a prompt")
    print("2 - View history")
    print("3 - Plot prompt lengths")
    print("4 - Quit")
    return input("Choose an option: ")        


if __name__ == "__main__":
    main()



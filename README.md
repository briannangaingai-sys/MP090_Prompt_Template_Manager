# Prompt Template Manager

A small Python program (MP090) that stores prompt templates, fills in their `{placeholders}`, and keeps a history of the prompts you create.

## What it does

- Loads prompt templates from `templates.json` and checks that each one has an `id`, a `name` and some `text`
- Lists the available templates
- Finds a template by its ID or by its name (capital letters do not matter)
- Asks you for a value for each `{placeholder}` and builds the finished prompt
- Warns you if a value is missing
- Counts the words in each prompt
- Saves every prompt you create to `history.json` and shows the history on request
- Draws a bar chart of prompt lengths and saves it as `prompt_lengths.png`
- Runs built-in tests every time the program starts

## Requirements

- Python 3
- matplotlib (for the chart)

Install matplotlib with:

```
pip install matplotlib
```

If that does not work, try `python -m pip install matplotlib`.

## Files

| File | Purpose |
|------|---------|
| `main.py` | The whole program |
| `templates.json` | The prompt templates (you write this file) |
| `history.json` | Created automatically when you make your first prompt |
| `prompt_lengths.png` | Created automatically when you plot prompt lengths |

## The templates file

`templates.json` must contain a list called `"templates"`. Each template has an `id`, a `name` and `text`. Put placeholders in curly brackets inside the text.

```json
{
  "templates": [
    {
      "id": 1,
      "name": "Greeting",
      "text": "Write a friendly greeting for {person}."
    },
    {
      "id": 2,
      "name": "Explain",
      "text": "Explain {topic} to a beginner in {number} sentences."
    }
  ]
}
```

## How to run

Open a terminal in the project folder and run:

```
python main.py
```

The program first runs its tests, then shows the menu:

```
MAIN MENU
1 - Create a prompt
2 - View history
3 - Plot prompt lengths
4 - Quit
```

1. **Create a prompt**: choose a template ID, then type a value for each placeholder. The finished prompt, its word count and the total number of prompts are shown, and the prompt is saved to `history.json`.
2. **View history**: prints every saved prompt with its template ID and word count.
3. **Plot prompt lengths**: shows a bar chart with one bar per saved prompt and saves it as `prompt_lengths.png`.
4. **Quit**: ends the program.

## Example

```
Enter the template ID: 2
Template found: Explain
Enter topic: loops
Enter number: 3

YOUR PROMPT:
Explain loops to a beginner in 3 sentences.
Word count: 7
```

## Tests

The tests run automatically each time you start the program. They use `assert`, so if a test fails the program stops and shows an `AssertionError` that names the failing test. If everything is fine, you see messages saying the tests passed.

## Error handling

- A missing `templates.json` shows an error and the program exits
- A `templates.json` with invalid formatting, or without a `"templates"` list, shows an error and the program exits
- A template missing its `id`, `name` or `text` is rejected
- A missing `history.json` is normal on the first run and starts an empty history
- A non-number template ID, an unknown ID, or a wrong menu choice shows a message instead of crashing

## Starting fresh

Delete `history.json` to clear the history. The program creates a new one the next time you make a prompt.

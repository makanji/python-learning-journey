# Day 1 — Python Fundamentals

## Objective
Understand Python syntax, console input and output, strings, variables and debugging, and build a Band Name Generator.

## Learning completed
- Printing with `print()`, string concatenation and newline characters.
- Collecting information with `input()`.
- Assigning and reassigning variables, using `len()`, and naming variables.
- Commenting code and correcting common beginner errors.
- Swapping two variables using a temporary variable.
- Building a console-based Band Name Generator.

## Project files

| File | Purpose |
| --- | --- |
| `Day_one.ipynb` | My original learning notebook, exercises and console project (add your existing notebook here). |
| `app.py` | Streamlit web version of the Band Name Generator. |
| `requirements.txt` | External package required to run the web app. |
| `README.md` | Project documentation. |

## Run the web app locally

Open a terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The app opens in a browser. Enter the city and pet name, then click **Generate band name**. If one field is empty, the app displays a warning.

## Additional concepts introduced
- Importing a Python package with `import streamlit as st`.
- Conditional statements (`if`, `else`), truth values and `and`.
- F-strings and browser-based input/output.
- Local versus cloud deployment.

## Deployment

Push the folder to GitHub. Connect the repository to [Streamlit Community Cloud](https://share.streamlit.io/), choose the branch and select `day-01/app.py` (adjust the path to match your repository). After deployment, add the live URL here.

**Live app:** Not deployed yet; replace this line with your URL once available.

## Assessment

Day 1 exercises and course materials completed, as reported by the learner. The earlier assessment score is provisional (19/30 assessed); the original five questions are needed for a final grade out of 50. Key revision points: a variable is a name referring to a value, and assignment to a new name is not necessarily reassignment.

# Day 4 — Rock, Paper, Scissors

An interactive game developed as part of my Python learning journey. Choose Rock, Paper or Scissors, face a randomly selected computer move, and see the outcome. The app preserves the ASCII artwork from my original exercise without requiring separate image files.

## Learning objectives

- Import and use the standard-library `random` module.
- Create lists and access elements through indexes.
- Generate a random integer with `random.randint(0, 2)`.
- Combine conditions using logical `and`.
- Validate input and control program execution with indentation.
- Separate game rules from console and web interfaces.

## Rules

| Player / Computer | Rock | Paper | Scissors |
| --- | --- | --- | --- |
| Rock | Draw | Lose | Win |
| Paper | Win | Draw | Lose |
| Scissors | Lose | Win | Draw |

## Project files

| File | Purpose |
| --- | --- |
| `game.py` | ASCII artwork, lists, random choice and shared game rules |
| `main.py` | Standard Python terminal game |
| `app.py` | Interactive Streamlit web interface |
| `requirements.txt` | External dependency for the web app |
| `Makefile` | Optional install and run shortcuts |
| `README.md` | Project documentation |

Add your original Day 4 Colab notebook to this folder as well.

## Run locally

From the Day 4 folder, run the console version with:

```bash
python main.py
```

For the web version:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use `python3` if needed. If Make is installed, shortcuts are `make install`, `make run` and `make console`.

## Deploy to Streamlit Community Cloud

1. Upload the contents of the extracted `day-04` folder into your existing repository's `day-04` folder.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/), create a new app and select the repository and branch.
3. Set the main file path to `day-04/app.py`.
4. Deploy and add the resulting URL below.

**Live application:** Add your deployment URL here.

No image upload or assets folder is needed: the ASCII artwork is built into the Python code.

## Learning reflection

My initial implementation confused bitwise `&` and logical `and`, and evaluated game rules even after invalid input. I corrected the conditions and nested the game rules in the valid-input block. The independent revised practical assessment was 46/50 (92%); the knowledge assessment remains pending.

The deployment version introduces reusable functions and imports. It retains the original three losing conditions and draws one random computer move per round.

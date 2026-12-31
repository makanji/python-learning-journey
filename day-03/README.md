Day 3 — Treasure Island
An original text-based adventure built for my Python learning journey. The player makes three decisions to find a hidden treasure, and wrong choices end the adventure. The app includes original AI-generated adventure artwork.
Concepts practiced
User input and string normalization with `strip()` and `lower()`.
Conditional statements: `if`, `elif`, and `else`.
Nested decisions and input validation.
Flowchart-to-code translation.
Separating Python rules from console and browser interfaces.
Introduction to functions, imports, and Streamlit session state (preview of later lessons).
Game flow
```mermaid
flowchart TD
    Start([Start]) --> Route{Choose route}
    Route -->|Forest| Crossing{Cross ravine}
    Route -->|Beach| Lost([Game over])
    Crossing -->|Bridge| Chest{Choose chest}
    Crossing -->|Climb| Lost
    Chest -->|Gold| Win([You win])
    Chest -->|Silver or Bronze| Lost
```
Invalid typed choices cause the console to ask again. The web app offers predefined choices and requires a selection.
Files
File	Role
`game.py`	Shared game rules; standard Python only
`main.py`	Console interface
`app.py`	Streamlit web interface
`assets/island.png`	Original title illustration
`requirements.txt`	Web app dependency
`Makefile`	Optional terminal shortcuts
`README.md`	Documentation
Add your own Day 3 notebook to the same folder to preserve your independent exercise and original solution.
Run locally
From the Day 3 folder:
```bash
python main.py
```
No external package is needed for console play.
For the web version:
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Use `python3` if that is your system's command. If Make is installed, you can alternatively use `make install`, `make run`, and `make console`.
Deploy to Streamlit Community Cloud
Extract the project and upload the entire `day-03` folder, including its `assets` subfolder, to your existing GitHub repository.
Open Streamlit Community Cloud.
Create a new application and select your existing repository and branch.
Set the main file path to `day-03/app.py`.
Deploy and add the public application URL below.
Live application: Add the URL after deployment.
Learning assessment
The independent pre-project assessment was 46/50, and the original flowchart implementation received 43/50. Combined: 89/100. This reference solution adds invalid-input handling and separates interface code from game rules.
Verification
The shared rules support every valid path and reject invalid choices. The console retries invalid input. The Streamlit UI stores progress across interactions using session state. The live web application should be tested after deployment.

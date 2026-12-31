"""Streamlit interface — all decisions are evaluated in game.py."""
from pathlib import Path
import streamlit as st
from game import evaluate_choice

st.set_page_config(page_title="Treasure Island", page_icon="🏝️")
st.title("Treasure Island")
st.image(str(Path(__file__).parent / "assets" / "island.png"), use_container_width=True)
st.write("Choose your path through the island and find the hidden treasure.")

# Streamlit reruns the script when a player interacts with a widget.
# Session state remembers the current decision across those reruns.
if "stage" not in st.session_state:
    st.session_state.stage = "route"
    st.session_state.message = ""

stage = st.session_state.stage

if stage == "won":
    st.success(st.session_state.message + " You win!")
    st.balloons()
elif stage == "lost":
    st.error(st.session_state.message + " Game over.")
else:
    if st.session_state.message:
        st.info(st.session_state.message)

    if stage == "route":
        st.progress(0, text="Decision 1 of 3")
        question = "Which route will you take?"
        options = ["Forest", "Beach"]
    elif stage == "crossing":
        st.progress(33, text="Decision 2 of 3")
        question = "A ravine blocks your path. How will you cross?"
        options = ["Bridge", "Climb"]
    else:
        st.progress(67, text="Decision 3 of 3")
        question = "Which chest will you open?"
        options = ["Gold", "Silver", "Bronze"]

    choice = st.radio(question, options, index=None, key=f"choice_{stage}")

    if st.button("Continue", type="primary"):
        if choice is None:
            st.warning("Please select an option first.")
        else:
            st.session_state.stage, st.session_state.message = evaluate_choice(stage, choice)
            st.rerun()

if st.button("Restart adventure"):
    for key in ["stage", "message", "choice_route", "choice_crossing", "choice_chest"]:
        st.session_state.pop(key, None)
    st.rerun()

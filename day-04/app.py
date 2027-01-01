"""Streamlit interface for the Day 4 game."""
import streamlit as st
from game import game_images, game_names, get_computer_choice, get_result

st.set_page_config(page_title="Rock, Paper, Scissors", page_icon="✊")
st.title("Rock, Paper, Scissors")
st.caption("Choose your move and challenge the computer.")

move = st.radio("Your move", game_names, horizontal=True)

if st.button("Play round", type="primary"):
    user_choice = game_names.index(move)
    computer_choice = get_computer_choice()
    result = get_result(user_choice, computer_choice)

    player, computer = st.columns(2)
    with player:
        st.subheader("You")
        st.write(game_names[user_choice])
        st.code(game_images[user_choice].strip("\n"), language="text")
    with computer:
        st.subheader("Computer")
        st.write(game_names[computer_choice])
        st.code(game_images[computer_choice].strip("\n"), language="text")

    if result == "You win!":
        st.success(result)
        st.balloons()
    elif result == "You lose!":
        st.error(result)
    else:
        st.info(result)

st.divider()
st.caption("Rock beats Scissors · Paper beats Rock · Scissors beats Paper")

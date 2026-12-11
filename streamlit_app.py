import streamlit as st

from board_setup import check_placement

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"

st.set_page_config(page_title="FEN setup check", page_icon="♟")
st.title("FEN piece-placement check")
st.write(
    "Paste the first field of a FEN string (the piece placement) and see whether "
    "the setup is plausible: 8 ranks, 8 squares per rank, one king per side, "
    "sane piece counts and no pawns on the first or eighth rank."
)

placement = st.text_input("Piece placement", START)
problems = check_placement(placement.strip().split(" ")[0])
if problems:
    st.error("Problems found")
    for p in problems:
        st.write("- " + p)
else:
    st.success("This setup looks plausible.")

st.markdown(
    "I built ChessMoveCalc: once the placement is right, you can "
    "[see this position on a board](https://chessmovecalc.com/?fen=rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR%20w%20KQkq%20-%200%201) "
    "with a full FEN."
)
st.caption("Checks piece placement only, not castling rights or whether the position is reachable.")

import streamlit as st
import random
import time

st.set_page_config(
    page_title="Tic-Tac-Toe Pro",
    page_icon="🎮",
    layout="centered"
)

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: white;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: #B0B0B0;
    margin-bottom: 30px;
    font-size: 18px;
}

.stButton > button {
    height: 95px;
    width: 95px;
    font-size: 38px;
    font-weight: bold;
    border-radius: 18px;
    border: none;
    background-color: #1E293B;
    color: white;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #334155;
    transform: scale(1.05);
}

.score-box {
    display: flex;
    justify-content: space-around;
    padding: 18px;
    border-radius: 18px;
    background-color: #111827;
    color: white;
    margin-bottom: 25px;
    font-size: 18px;
}

.status-box {
    padding: 15px;
    border-radius: 14px;
    background-color: #1E293B;
    color: white;
    text-align: center;
    font-size: 20px;
    margin-top: 20px;
}

.mode-box {
    padding: 10px;
    border-radius: 12px;
    background-color: #111827;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

if "board" not in st.session_state:
    st.session_state.board = [""] * 9

if "current_player" not in st.session_state:
    st.session_state.current_player = "X"

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "winner" not in st.session_state:
    st.session_state.winner = None

if "player_x_score" not in st.session_state:
    st.session_state.player_x_score = 0

if "player_o_score" not in st.session_state:
    st.session_state.player_o_score = 0

if "draw_score" not in st.session_state:
    st.session_state.draw_score = 0

if "game_mode" not in st.session_state:
    st.session_state.game_mode = "Player vs Computer"

def check_winner(board, player):

    winning_patterns = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for pattern in winning_patterns:
        if all(board[i] == player for i in pattern):
            return True

    return False


def check_draw(board):
    return "" not in board


def reset_board():
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.game_over = False
    st.session_state.winner = None


def computer_move():

    available_moves = [
        i for i, value in enumerate(st.session_state.board)
        if value == ""
    ]

    if available_moves:

        move = random.choice(available_moves)

        st.session_state.board[move] = "O"

        if check_winner(st.session_state.board, "O"):
            st.session_state.game_over = True
            st.session_state.winner = "Computer"
            st.session_state.player_o_score += 1

        elif check_draw(st.session_state.board):
            st.session_state.game_over = True
            st.session_state.winner = "Draw"
            st.session_state.draw_score += 1


def player_move(index):

    if (
        st.session_state.board[index] == ""
        and not st.session_state.game_over
    ):

        current = st.session_state.current_player
        st.session_state.board[index] = current

        if check_winner(st.session_state.board, current):

            st.session_state.game_over = True

            if st.session_state.game_mode == "Player vs Computer":

                if current == "X":
                    st.session_state.winner = "Player"
                else:
                    st.session_state.winner = "Computer"

            else:
                st.session_state.winner = f"Player {current}"

            if current == "X":
                st.session_state.player_x_score += 1
            else:
                st.session_state.player_o_score += 1

            return

        elif check_draw(st.session_state.board):

            st.session_state.game_over = True
            st.session_state.winner = "Draw"
            st.session_state.draw_score += 1
            return

        if st.session_state.game_mode == "Player vs Computer":

            st.session_state.current_player = "O"

            time.sleep(0.4)
            computer_move()

            st.session_state.current_player = "X"

        else:

            if current == "X":
                st.session_state.current_player = "O"
            else:
                st.session_state.current_player = "X"

st.markdown(
    '<div class="title">🎮 Tic-Tac-Toe Pro</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Professional Streamlit Game UI</div>',
    unsafe_allow_html=True
)

mode = st.radio(
    "Select Game Mode",
    ["Player vs Computer", "Player vs Player"],
    horizontal=True
)

if mode != st.session_state.game_mode:
    st.session_state.game_mode = mode
    reset_board()

if st.session_state.game_mode == "Player vs Computer":

    score_html = f"""
    <div class="score-box">
        <div>👤 Player: <b>{st.session_state.player_x_score}</b></div>
        <div>🤖 Computer: <b>{st.session_state.player_o_score}</b></div>
        <div>🤝 Draws: <b>{st.session_state.draw_score}</b></div>
    </div>
    """

else:

    score_html = f"""
    <div class="score-box">
        <div>❌ Player X: <b>{st.session_state.player_x_score}</b></div>
        <div>⭕ Player O: <b>{st.session_state.player_o_score}</b></div>
        <div>🤝 Draws: <b>{st.session_state.draw_score}</b></div>
    </div>
    """

st.markdown(score_html, unsafe_allow_html=True)

for row in range(3):

    cols = st.columns(3)

    for col in range(3):

        index = row * 3 + col

        with cols[col]:

            st.button(
                st.session_state.board[index],
                key=index,
                on_click=player_move,
                args=(index,)
            )

if st.session_state.game_over:

    if st.session_state.winner == "Draw":
        message = "🤝 It's a Draw!"

    else:
        message = f"🏆 {st.session_state.winner} Wins!"

else:

    if st.session_state.game_mode == "Player vs Computer":
        message = "Your Turn (X)"

    else:
        message = f"Current Turn: {st.session_state.current_player}"

st.markdown(
    f'<div class="status-box">{message}</div>',
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    if st.button("🔄 New Match"):
        reset_board()
        st.rerun()

with col2:

    if st.button("🗑 Reset Score"):
        st.session_state.player_x_score = 0
        st.session_state.player_o_score = 0
        st.session_state.draw_score = 0
        reset_board()
        st.rerun()
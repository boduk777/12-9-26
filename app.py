import streamlit as st
import chess
import chess.svg
import random
import base64

st.set_page_config(page_title="Шах с хитър бот", layout="centered")
st.title("♟️ Шах срещу бот (с режим за нелегални ходове)")

# Инициализиране на състоянието на играта
if "board" not in st.session_state:
    st.session_state.board = chess.Board()
if "bot_message" not in st.session_state:
    st.session_state.bot_message = "Твой ред е! Ти си с белите фигури."
if "cheat_count" not in st.session_state:
    st.session_state.cheat_count = 0

# Функция за визуализиране на дъската като SVG изображение
def render_board(board):
    svg = chess.svg.board(board=board, size=420)
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    html = f'<div style="text-align: center;"><img src="data:image/svg+xml;base64,{b64}"/></div>'
    st.markdown(html, unsafe_allow_html=True)

# Функция за нелегален ход на бота
def make_illegal_move(board):
    black_squares = [
        sq for sq, piece in board.piece_map().items()
        if piece.color == chess.BLACK and piece.piece_type != chess.KING
    ]
    if not black_squares:
        return False

    # Избираме произволна черна фигура (без царя) и празно или заето от белите поле
    from_sq = random.choice(black_squares)
    possible_targets = [
        sq for sq in chess.SQUARES
        if sq != from_sq and (
            board.piece_at(sq) is None or
            (board.piece_at(sq).color == chess.WHITE and board.piece_at(sq).piece_type != chess.KING)
        )
    ]

    if not possible_targets:
        return False

    to_sq = random.choice(possible_targets)
    piece = board.remove_piece_at(from_sq)
    
    # Понякога ботът директно промотира фигурата в царица!
    if piece.piece_type == chess.PAWN and random.random() < 0.4:
        piece = chess.Piece(chess.QUEEN, chess.BLACK)
        cheat_desc = f"Ботът телепортира пешка от {chess.square_name(from_sq)} на {chess.square_name(to_sq)} и я превърна в Царица!"
    else:
        cheat_desc = f"Ботът направи нелегален ход: премести {piece.symbol().upper()} от {chess.square_name(from_sq)} директно на {chess.square_name(to_sq)}!"

    board.set_piece_at(to_sq, piece)
    # Сменяме реда обратно на белите
    board.turn = chess.WHITE
    st.session_state.cheat_count += 1
    st.session_state.bot_message = f"🚨 ИЗМАМА! {cheat_desc}"
    return True

# Функция за ход на бота
def bot_turn(allow_illegal):
    board = st.session_state.board
    if board.is_game_over():
        return

    # 40% шанс ботът да направи нелегален ход, ако бутонът е включен
    if allow_illegal and random.random() < 0.40:
        if make_illegal_move(board):
            return

    # Нормален легален ход
    legal_moves = list(board.legal_moves)
    if legal_moves:
        # Предпочита взимане на фигура, ако има такава възможност
        captures = [m for m in legal_moves if board.is_capture(m)]
        move = random.choice(captures) if captures else random.choice(legal_moves)
        move_san = board.san(move)
        board.push(move)
        st.session_state.bot_message = f"🤖 Ботът изигра легален ход: **{move_san}**"

# Контролен панел над дъската
col_top1, col_top2 = st.columns([2, 1])
with col_top1:
    allow_illegal = st.toggle("😈 Разреши на бота нелегални ходове", value=True)
with col_top2:
    if st.button("🔄 Нова игра"):
        st.session_state.board = chess.Board()
        st.session_state.bot_message = "Нова игра! Ти си с белите фигури."
        st.session_state.cheat_count = 0
        st.rerun()

# Показване на съобщението от бота и броя измами
if "ИЗМАМА" in st.session_state.bot_message:
    st.error(st.session_state.bot_message)
else:
    st.info(st.session_state.bot_message)

if st.session_state.cheat_count > 0:
    st.caption(f"Брой нелегални ходове от бота досега: **{st.session_state.cheat_count}**")

# Визуализация на дъската
render_board(st.session_state.board)
st.markdown("---")

# Проверка за край на играта
board = st.session_state.board
if board.is_checkmate():
    winner = "Черните (Ботът)" if board.turn == chess.WHITE else "Белите (Ти)"
    st.success(f"🏆 Шах и мат! Победител: **{winner}**!")
elif board.is_stalemate() or board.is_insufficient_material():
    st.warning("🤝 Реми!")
else:
    # Форма за въвеждане на ход от играча
    st.subheader("Твоят ход (Бели)")
    legal_moves_list = [board.san(m) for m in board.legal_moves]
    
    col_move1, col_move2 = st.columns([2, 1])
    with col_move1:
        selected_move = st.selectbox(
            "Избери легален ход:",
            legal_moves_list,
            help="Можеш да избереш ход от списъка в стандартна шахматна нотация (напр. e4, Nf3)."
        )
    with col_move2:
        st.write("")
        st.write("")
        if st.button("▶️ Изиграй хода", use_container_width=True):
            move = board.parse_san(selected_move)
            board.push(move)
            
            # Ако играта не е свършила, веднага идва ред на бота
            if not board.is_game_over():
                bot_turn(allow_illegal)
            st.rerun()

# fen-board-setup-check

A tiny, dependency-free Python check for the piece-placement field of a FEN string. It catches the mistakes people make when typing a position in by hand: wrong rank count, ranks that do not add up to 8 squares, missing or duplicate kings, too many pieces of one type, and pawns on the first or eighth rank.

I built ChessMoveCalc; if you are setting a physical or digital board up from scratch, its guide on how to [set up a chessboard correctly](https://chessmovecalc.com/blog/chess-board-setup/) explains the layout that the start-position FEN below encodes.

## Usage

```python
from board_setup import check_placement

check_placement("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR")   # []
check_placement("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBKR")   # ['need exactly one K']
```

An empty list means the setup is plausible. This is a sanity check on the placement field, not a full legality test (it does not check castling rights, checks, or reachability).

## Tests

```
python -m unittest discover -s tests
```

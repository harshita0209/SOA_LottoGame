# Lotto Game

## Description
This is a command-line Lotto game developed in Python.

The computer generates a random number between 1 and 6 in each round. The player must guess the correct number to continue. The game consists of a maximum of 6 rounds. Prize money increases after each successful guess. If the player guesses incorrectly, the game ends and displays the total prize money won. The player can then choose to restart the game from Round 1.

## Files
- `lotto.py` – Contains the main game logic.
- `prizes.py` – Calculates prize money and bonus.
- `validation.py` – Validates user input.
- `__init__.py` – Package initialization.

## How to Run

Run the main Python file:

```bash
python main.py
```

## Testing Note

For testing purposes, the randomly generated number can be displayed by uncommenting the following line in the generate_number() function of `lotto.py` :

```python
# print("System generated number - ",sys_number)
```
This line should remain commented out during normal gameplay.
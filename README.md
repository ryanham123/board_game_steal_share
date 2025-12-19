# Steal or Share

A competitive-social party game where players cooperate in mini-games to generate point pots, then make simultaneous Steal/Share decisions in a prisoner's dilemma mechanic.

## Features

- **3-6 Players**: Supports groups of 3 to 6 players
- **Multiple Mini-Games**: Three different cooperative mini-games
- **Strategic Decision-Making**: Steal/Share mechanic creates tension and strategy
- **Fair Participation**: Balanced round selection ensures all players participate
- **Real-time Scoring**: Live leaderboard updates after each round

## Requirements

- Python 3.7 or higher
- Tkinter (usually included with Python)

## Installation

No installation required! Just ensure you have Python 3.7+ installed.

## How to Run

```bash
python main.py
```

## How to Play

1. **Setup**: Enter 3-6 player names and select the number of rounds (6-15 recommended)
2. **Round Start**: Click "Start Round" to begin
3. **Mini-Game**: Two selected players work together to complete a cooperative mini-game
4. **Pot Generation**: Performance in the mini-game determines the pot size (10-30 points)
5. **Decision Phase**: Both players simultaneously choose to Steal or Share
6. **Results**: 
   - **Share + Share**: Pot split evenly (50/50)
   - **Steal + Share**: Stealer takes 100% of pot, Sharer gets 0
   - **Steal + Steal**: Both get 0 (pot is lost)
7. **Next Round**: Click "Next Round" to continue
8. **Winner**: Player with the most points after all rounds wins!

## Mini-Games

### Shared Puzzle
Players must communicate to solve a puzzle together. Each player has different information that must be combined to find the solution.

### Synchronized Sequence
Players must press their buttons simultaneously when a sequence appears. Coordination and timing are key!

### Cooperative Catch
Players control baskets to catch falling objects. Regular objects can be caught individually, but special objects (★) require both players to catch together.

## Game Rules

- **Round Selection**: First round is random. Subsequent rounds guarantee participation for players who didn't play in the previous round.
- **Pot Calculation**: Base pot of 10 points, scaled by performance (up to 30 points maximum)
- **No Communication**: During the decision phase, players cannot communicate
- **Binding Choices**: Once revealed, choices cannot be changed

## Strategy Tips

- **Build Trust**: Consistent Sharing builds trust but makes you vulnerable
- **Read Opponents**: Track who has Shared or Stolen in previous rounds
- **Risk Assessment**: Larger pots create more temptation to Steal
- **Reputation Matters**: Your past choices affect how others play with you

## Troubleshooting

If you encounter any issues:
- Ensure Python 3.7+ is installed
- Check that Tkinter is available (usually included with Python)
- On Linux, you may need to install: `sudo apt-get install python3-tk`

## License

This is a demo implementation for educational purposes.



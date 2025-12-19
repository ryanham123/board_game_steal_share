# Game Design Document: Steal or Share

## Version History
- **Version 1.0** - Initial Design Document
- **Date:** 2024
- **Version 1.1** - Strategic Improvements Update
- **Date:** 2024
  - Added comprehensive improvements section focusing on Strategy > Skill > Luck balance
  - Enhanced strategic depth, reduced luck dependency, balanced skill impact

---

## 1. Game Overview

### 1.1 Genre
**Competitive-Social Party Game** with cooperative elements and strategic decision-making.

### 1.2 Setting
A modern party game environment that can be played in-person or digitally. The setting is abstract and focuses on the social dynamics between players rather than a specific narrative world.

### 1.3 Tone
- **Lighthearted yet tense**: The game maintains a fun, accessible atmosphere while creating genuine moments of suspense and betrayal.
- **Social-first**: Designed to generate conversation, laughter, and memorable moments between friends.
- **Fast-paced**: Quick rounds keep energy high and prevent downtime.

### 1.4 High-Level Goal
Create a multiplayer experience that combines:
- **Cooperative gameplay** (mini-games require teamwork)
- **Strategic decision-making** (Steal/Share choices)
- **Social psychology** (trust, betrayal, risk assessment)
- **Balanced participation** (all players get equal playtime)

### 1.5 Target Audience
- **Primary**: Groups of 3-6 friends (ages 16+) looking for engaging party games
- **Secondary**: Game night enthusiasts, social gamers, psychology game fans
- **Playtime**: 20-40 minutes per session

---

## 2. Core Mechanics

### 2.1 Mini-Game System
**Purpose**: Generate a shared point pot through cooperative performance.

**Function**:
- Two randomly selected players work together to complete a short challenge (30-90 seconds)
- Performance is measured on a scale (e.g., 0-100% completion, time-based, or score-based)
- The pot size is directly proportional to their performance
- Mini-games are designed to be **genuinely cooperative**—both players must contribute meaningfully

**Pot Calculation Formula**:
```
Base Pot = 10 points
Performance Multiplier = (Mini-game Score / Maximum Possible Score)
Final Pot = Base Pot × (1 + Performance Multiplier × 2)

Example: 75% performance = 10 × (1 + 0.75 × 2) = 25 points
```

### 2.2 Steal/Share Mechanic
**Purpose**: Create a prisoner's dilemma that tests trust and strategy.

**Function**:
- After the mini-game, both participants make a **simultaneous, hidden choice**
- Players have 10-15 seconds to decide (prevents overthinking)
- Choices are revealed simultaneously
- Outcomes:
  - **Share + Share**: Pot is split evenly (50/50)
  - **Steal + Share**: Stealer takes 100% of pot, Sharer gets 0
  - **Share + Steal**: Stealer takes 100% of pot, Sharer gets 0
  - **Steal + Steal**: Both players get 0 (pot is lost)

**Key Design Principles**:
- No communication allowed during decision phase
- Choices are binding once revealed
- No take-backs or negotiations

### 2.3 Scoring System
**Purpose**: Track player progress and determine the winner.

**Function**:
- Points are accumulated throughout the game
- Points can only be earned through successful Steal/Share outcomes
- No points are lost (except through failed Steal/Steal outcomes)
- Points are displayed publicly after each round

### 2.4 Round Selection System
**Purpose**: Ensure fair participation and prevent player exclusion.

**Function**:
- **First Round**: Two random players are selected
- **Subsequent Rounds**: The non-participating player from the previous round is **guaranteed** to participate
- The second participant is randomly selected from the remaining players
- This ensures every player participates in at least 50% of rounds (with 3 players) or a balanced distribution (with 4+ players)

**Example with 4 Players (A, B, C, D)**:
- Round 1: A & B play → C & D spectate
- Round 2: C (guaranteed) & A (random) play → B & D spectate
- Round 3: D (guaranteed) & B (random) play → A & C spectate
- Round 4: A (guaranteed) & C (random) play → B & D spectate

---

## 3. Gameplay Loop

### 3.1 Pre-Game Setup
1. **Player Count Confirmation**: 3-6 players join the game
2. **Round Count Selection**: Players choose total rounds (recommended: 6-10 rounds for 3-4 players, 8-12 for 5-6 players)
3. **Mini-Game Pool Selection**: Optional—players can choose which mini-games are available
4. **Initial Score Display**: All players start at 0 points

### 3.2 Round Sequence

#### Phase 1: Player Selection (5 seconds)
- System displays which two players are selected for this round
- Visual/audio cue indicates the start of the round
- Spectators are clearly identified

#### Phase 2: Mini-Game (30-90 seconds)
- Selected players are presented with the cooperative challenge
- Both players must actively participate (no passive play)
- Real-time feedback shows progress toward pot size
- Spectators can watch and react (but cannot interfere)

#### Phase 3: Pot Reveal (5 seconds)
- Final pot size is displayed prominently
- Both participants see the same pot value
- Tension builds as players prepare for the decision

#### Phase 4: Decision Phase (10-15 seconds)
- Both participants are prompted: **"Steal or Share?"**
- Each player makes their choice in private
- Timer counts down to create urgency
- No communication between players allowed

#### Phase 5: Reveal and Resolution (10 seconds)
- Choices are revealed simultaneously with dramatic flair
- Outcome is calculated and displayed
- Points are awarded (or lost)
- Emotional reactions are encouraged

#### Phase 6: Score Update (5 seconds)
- Updated leaderboard is displayed
- Current standings are shown
- Transition to next round begins

### 3.3 Between Rounds
- **Brief Pause** (5-10 seconds): Allows for reactions, discussion, or strategy
- **Next Round Indicator**: Shows who will play next
- **Progress Indicator**: Shows "Round X of Y"

### 3.4 Spectator Experience
- **Watch the Mini-Game**: Spectators can observe and react
- **Predict Outcomes**: Optional meta-game where spectators can predict Steal/Share choices
- **Social Pressure**: Spectators can influence the atmosphere (encouraging trust or betrayal)
- **Preparation**: Spectators know they'll be in the next round, allowing them to strategize

---

## 4. Player Roles and Turn System

### 4.1 Player Selection Algorithm

**Fairness Logic**:
```
For each round:
  1. If this is Round 1: Select 2 random players
  2. Else:
     a. Guarantee participation for the non-participant from previous round
     b. Randomly select second participant from remaining players
     c. Ensure no player participates in 3+ consecutive rounds (if possible)
```

**Balancing Rules**:
- **3 Players**: Each player participates in ~67% of rounds
- **4 Players**: Each player participates in ~50% of rounds
- **5 Players**: Each player participates in ~40% of rounds
- **6 Players**: Each player participates in ~33% of rounds

**Consecutive Round Prevention**:
- If a player has participated in 2 consecutive rounds, they have lower priority for the next round (unless they're the guaranteed participant)

### 4.2 Active Player Responsibilities
- **Participate fully** in the mini-game
- **Make a timely decision** during the Steal/Share phase
- **Accept outcomes** gracefully (no renegotiation)

### 4.3 Spectator Actions
- **Observe and React**: Watch the mini-game and decision phase
- **Social Influence**: Use verbal/non-verbal cues to influence decisions (within game rules)
- **Meta-Game Predictions**: Optionally predict outcomes for fun (no points)
- **Prepare for Next Round**: Know they'll be playing soon

### 4.4 Turn System Summary
- **No traditional turns**: All actions happen simultaneously or in structured phases
- **Round-based**: Game progresses through discrete rounds
- **Guaranteed participation**: Every player knows they'll play regularly
- **No player elimination**: All players remain engaged throughout

---

## 5. Scoring and Progression

### 5.1 Point Earning Mechanics

**Primary Method**: Steal/Share Outcomes
- **Share + Share**: Each player earns (Pot / 2) points
- **Steal + Share**: Stealer earns (Pot) points, Sharer earns 0
- **Steal + Steal**: Both players earn 0 (pot is lost)

**Point Calculation Examples**:
- Pot = 20 points, Both Share → Each gets 10 points
- Pot = 30 points, A Steals, B Shares → A gets 30, B gets 0
- Pot = 25 points, Both Steal → Both get 0

### 5.2 Pot Distribution Rules

**Pot Generation**:
- Base pot starts at 10 points
- Performance multiplier scales from 0x to 2x
- Maximum pot size: 30 points (at 100% performance)
- Minimum pot size: 10 points (at 0% performance)

**Pot Modifiers** (Optional Advanced Rules):
- **Streak Bonus**: If players Share together 2+ times in a row, +5 bonus points to pot
- **Underdog Bonus**: If a player is significantly behind in points, +3 bonus to pot when they participate
- **Perfect Performance**: If mini-game is completed perfectly (100%), +10 bonus points

### 5.3 Progression Tracking

**Throughout Session**:
- **Leaderboard**: Always visible, updates after each round
- **Round History**: Players can see previous Steal/Share choices (optional)
- **Statistics**: Track Share rate, Steal rate, total points earned per player
- **Achievement Indicators**: Visual badges for milestones (e.g., "Trustworthy" for high Share rate)

**Point Display**:
- **Real-time**: Updated immediately after each round
- **Public**: All players see all scores
- **Persistent**: Scores accumulate throughout the game

### 5.4 No Point Spending
- Points are **only earned**, never spent
- No point-based purchases or upgrades
- Points serve purely as a victory condition metric

---

## 6. Example Mini-Games

**Design Note**: The mini-games below are examples. For optimal Strategy > Skill > Luck balance, prioritize **strategy-focused mini-games** (see Section 10.2) that emphasize decision-making and information management over reflexes, coordination, or execution skill. The current examples lean more toward skill-based challenges and should be supplemented or replaced with strategy-focused alternatives.

### 6.1 Mini-Game 1: "Synchronized Sequence"
**Theme**: Rhythm and Coordination  
**Difficulty**: Medium  
**Duration**: 60 seconds

**Mechanics**:
- Both players see a sequence of 4 colored buttons
- They must press their corresponding buttons **simultaneously** (within 0.2 seconds)
- Each successful synchronization adds to the score
- Sequences get faster and longer as time progresses
- **Cooperation Required**: Both players must be in sync—one player can't carry the other

**Scoring**:
- Perfect sync (0.1s window): 3 points per sequence
- Good sync (0.2s window): 2 points per sequence
- Poor sync (0.3s+): 1 point per sequence
- Maximum possible: 45 points → Pot = 28 points

---

### 6.2 Mini-Game 2: "Shared Puzzle"
**Theme**: Problem-Solving  
**Difficulty**: Easy-Medium  
**Duration**: 45 seconds

**Mechanics**:
- A simple puzzle is split between two players
- Player A sees the left half, Player B sees the right half
- They must communicate (verbally) to solve the puzzle together
- Example: Connect-the-dots, pattern matching, or simple math problem
- **Cooperation Required**: Both players' information is necessary

**Scoring**:
- Complete solution: 100% → Pot = 30 points
- Partial solution (75%): Pot = 25 points
- Partial solution (50%): Pot = 20 points
- Less than 50%: Pot = 10 points

---

### 6.3 Mini-Game 3: "Tug of Trust"
**Theme**: Balance and Timing  
**Difficulty**: Hard  
**Duration**: 90 seconds

**Mechanics**:
- A virtual scale must be kept balanced
- Player A controls left side, Player B controls right side
- They must coordinate to keep the scale balanced while objects are added/removed
- Imbalance causes the scale to tip, losing progress
- **Cooperation Required**: Both players must react to each other's actions

**Scoring**:
- Perfect balance maintained: 100% → Pot = 30 points
- Minor fluctuations: 80% → Pot = 26 points
- Moderate imbalance: 60% → Pot = 22 points
- Frequent tipping: 40% → Pot = 18 points
- Constant failure: 20% → Pot = 14 points

---

### 6.4 Mini-Game 4: "Memory Relay"
**Theme**: Memory and Communication  
**Difficulty**: Medium-Hard  
**Duration**: 75 seconds

**Mechanics**:
- A sequence of symbols appears briefly (3 seconds)
- Player A must remember and describe it to Player B
- Player B must recreate the sequence based on Player A's description
- Multiple rounds with increasing complexity
- **Cooperation Required**: Clear communication and accurate memory

**Scoring**:
- Perfect recreation: 3 points per round
- Minor error: 2 points per round
- Major error: 1 point per round
- Complete failure: 0 points per round
- Maximum: 5 rounds → 15 points → Pot = 25 points

---

### 6.5 Mini-Game 5: "Cooperative Catch"
**Theme**: Reflex and Coordination  
**Difficulty**: Easy  
**Duration**: 45 seconds

**Mechanics**:
- Objects fall from the top of the screen
- Player A controls a left basket, Player B controls a right basket
- They must catch objects in their respective baskets
- Some objects require both players to catch simultaneously (marked with special indicator)
- **Cooperation Required**: Coordination for special objects

**Scoring**:
- Regular objects: 1 point each
- Special objects (both catch): 5 points each
- Maximum possible: 30 points → Pot = 28 points

---

## 7. Strategic and Psychological Dynamics

### 7.1 The Trust-Betrayal Spectrum

**Pure Cooperation Strategy**:
- **Always Share**: Builds trust, ensures consistent small gains
- **Risk**: Vulnerable to exploitation by Stealers
- **Best For**: Players who value long-term relationships and consistent scoring

**Pure Self-Interest Strategy**:
- **Always Steal**: Maximizes individual gain when paired with Sharers
- **Risk**: If both Steal, both lose everything; reputation damage
- **Best For**: Aggressive players willing to risk everything

**Adaptive Strategy**:
- **Conditional Sharing**: Share with trusted players, Steal from others
- **Risk**: Requires memory and social awareness
- **Best For**: Strategic players who can read others

**Tit-for-Tat Strategy**:
- **Mirror opponent's previous choice**: Share if they Shared, Steal if they Stole
- **Risk**: Can lead to mutual destruction cycles
- **Best For**: Players seeking fairness and reciprocity

### 7.2 Psychological Pressure Points

**During Mini-Game**:
- **Performance Anxiety**: Poor performance reduces pot, making Steal more tempting
- **Blame Dynamics**: If one player underperforms, the other may feel justified Stealing
- **Success Pressure**: High performance creates a larger pot, increasing temptation to Steal

**During Decision Phase**:
- **Time Pressure**: 10-15 second limit prevents overthinking, forces gut decisions
- **Uncertainty**: Not knowing opponent's choice creates genuine tension
- **Social Pressure**: Spectators may influence decisions through reactions
- **Reputation Concerns**: Past choices affect future trust

**After Reveal**:
- **Emotional Reactions**: Betrayal creates memorable moments
- **Revenge Motivation**: Betrayed players may seek retribution in future rounds
- **Trust Building**: Successful cooperation strengthens alliances

### 7.3 Risk-Reward Calculations

**Mathematical Perspective**:
- **Expected Value of Sharing**: (Pot / 2) × P(opponent Shares) + 0 × P(opponent Steals)
- **Expected Value of Stealing**: Pot × P(opponent Shares) + 0 × P(opponent Steals)
- **Nash Equilibrium**: In a one-shot game, Stealing is dominant if pot is large enough

**Psychological Factors Override Math**:
- **Trust**: Players may Share even when Stealing is mathematically optimal
- **Reputation**: Long-term consequences matter more than single-round gains
- **Emotional State**: Frustration, gratitude, or revenge can override logic
- **Social Bonds**: Friendships outside the game influence decisions

### 7.4 Bluffing and Deception

**Bluffing Strategies**:
- **False Trust**: Act friendly during mini-game, then Steal
- **False Aggression**: Act competitive, then Share (surprise trust)
- **Inconsistent Play**: Randomize choices to be unpredictable

**Reading Opponents**:
- **Body Language**: Physical tells (if playing in-person)
- **Past Behavior**: Track previous choices to predict patterns
- **Performance Correlation**: Does poor mini-game performance correlate with Stealing?
- **Social Cues**: Verbal hints, eye contact, reactions

### 7.5 Meta-Game Dynamics

**Alliance Formation**:
- Players may form implicit alliances (always Share with each other)
- Spectators can influence active players through social pressure
- Long-term strategies emerge across multiple rounds

**Reputation System** (Implicit):
- Players remember who Stole from them
- Trust networks form organically
- Betrayal has consequences beyond single rounds

**Psychological Warfare**:
- Players may intentionally underperform to reduce pot (making Steal less valuable)
- Reverse psychology: Encourage opponent to Share, then Steal
- Emotional manipulation: Guilt, flattery, or intimidation

---

## 8. Endgame and Tie-Breaking

### 8.1 Endgame Conditions

**Primary Condition**: Fixed Round Count
- Game ends after the predetermined number of rounds (selected at start)
- All players have had equal opportunity to participate
- Final scores are calculated and displayed

**Alternative Condition**: Point Threshold (Optional)
- Game ends when any player reaches a target score (e.g., 100 points)
- Ensures games don't drag on indefinitely
- Must be agreed upon at game start

### 8.2 Tie-Breaking Scenarios

**Two-Way Tie**:
1. **Head-to-Head Record**: Compare direct Steal/Share outcomes between tied players
   - If Player A Stole from Player B more than B Stole from A, A wins
   - If equal, proceed to next tiebreaker
2. **Total Pot Contribution**: Sum of all pots generated when tied players participated
   - Player who contributed to larger total pots wins
3. **Share Rate**: Player with higher Share percentage wins (rewarding trust)
4. **Sudden Death Round**: If still tied, one final round between tied players

**Three-Way Tie (or More)**:
1. **Head-to-Head Records**: Compare all pairwise records
2. **Total Pot Contribution**: Same as two-way tie
3. **Share Rate**: Same as two-way tie
4. **Sudden Death Tournament**: Round-robin mini-tournament among tied players

### 8.3 Sudden Death Mechanics

**Activation**:
- Triggered only in tie-breaking scenarios
- All tied players participate in one final round
- Same mini-game and Steal/Share mechanics apply

**Special Rules**:
- **Pot Size**: Fixed at 20 points (moderate stakes)
- **No Spectators**: All tied players are active
- **Winner Takes All**: Highest scorer after sudden death wins
- **If Still Tied**: Repeat sudden death until winner emerges

### 8.4 Bonus Rounds (Optional Variant)

**Activation Conditions**:
- Triggered if game ends with a very close score (e.g., within 5 points)
- Optional rule that can be enabled at game start

**Bonus Round Mechanics**:
- All players participate simultaneously
- Special "Free-for-All" mini-game where all players cooperate
- Large pot (e.g., 50 points) is generated
- **Unique Steal/Share**: Each player chooses Steal or Share independently
- **Distribution**:
  - If all Share: Pot split evenly
  - If mix of Steal/Share: Stealers split pot, Sharers get 0
  - If all Steal: Pot is lost, game ends with original scores

### 8.5 Victory Conditions Summary

**Standard Victory**:
- Highest point total after all rounds
- Clear winner if no ties

**Tie Victory**:
- Resolved through tie-breaking system
- Sudden death if necessary

**Moral Victory** (Unofficial):
- Players may celebrate other achievements:
  - "Most Trustworthy" (highest Share rate)
  - "Master Manipulator" (most successful Steals)
  - "Team Player" (contributed to largest total pots)

---

## 9. Additional Design Considerations

### 9.1 Accessibility
- **Visual**: Colorblind-friendly color schemes, clear UI
- **Audio**: Sound cues for important events, optional subtitles
- **Motor**: Mini-games don't require fine motor skills
- **Cognitive**: Simple rules, clear feedback

### 9.2 Scalability
- **3 Players**: Intimate, high-stakes (each player in 67% of rounds)
- **4 Players**: Balanced, recommended sweet spot
- **5-6 Players**: More social, lower individual participation but more variety

### 9.3 Replayability
- **Random Mini-Game Selection**: Different games each session
- **Player Dynamics**: Social interactions create unique experiences
- **Strategic Depth**: Multiple viable strategies
- **Optional Variants**: House rules, modifiers, custom settings

### 9.4 Technology Requirements
- **Platform**: Digital (mobile, PC, console) or physical (with app/website support)
- **Network**: Local multiplayer or online matchmaking
- **UI/UX**: Clear, responsive, minimal latency

---

## 10. Design Improvements: Strategy > Skill > Luck

This section outlines key improvements to enhance strategic depth, balance skill impact, and reduce luck dependency while maintaining fun and engagement.

### 10.1 Reducing Luck Factor

#### 10.1.1 Strategic Player Selection (Replace Random Selection)
**Problem**: Random player selection removes strategic agency and creates luck-based advantages.

**Solution**: Implement a **Bidding/Selection System**:
- **First Round**: Players bid "trust tokens" (starting with 3 each) to select their partner
  - Highest bidder chooses their partner from remaining players
  - Bid tokens are spent (not returned)
  - Creates strategic resource management
- **Subsequent Rounds**: Non-participant from previous round is guaranteed, but can **invite** a specific partner
  - If invited player accepts, they play together
  - If invited player declines, random selection from remaining players
  - Adds strategic relationship management

**Benefits**:
- Players strategically choose who to trust/play with
- Reduces randomness while maintaining fairness
- Creates interesting resource management decisions

#### 10.1.2 Standardized Pot Sizes
**Problem**: Pot variance (10-30 points) based on skill creates luck in mini-game selection and performance.

**Solution**: **Fixed Pot Sizes with Strategic Modifiers**:
- Base pot is **always 20 points** (removes variance)
- Mini-game performance determines **bonus modifiers** that players can strategically apply:
  - 0-50% performance: No bonus
  - 51-75% performance: +5 point bonus (can be applied to current pot or saved)
  - 76-100% performance: +10 point bonus (can be applied to current pot or saved)
- Players can **bank bonuses** for future rounds (strategic decision)
- Maximum 2 bonuses can be banked at once

**Benefits**:
- Removes luck from pot size variance
- Adds strategic depth (when to use bonuses)
- Still rewards mini-game performance but in a strategic way

#### 10.1.3 Mini-Game Selection Strategy
**Problem**: Random mini-game selection adds luck (some games favor certain players).

**Solution**: **Draft System for Mini-Games**:
- Before each round, both participants see 3 random mini-games
- Players take turns banning one game (starting with player with fewer points)
- The remaining game is played
- Adds strategic choice: ban games that favor your opponent

**Benefits**:
- Reduces luck in mini-game selection
- Adds strategic decision-making
- Creates interesting mind games

### 10.2 Balancing Skill Impact Through Game Design

#### 10.2.1 Mini-Game Design Philosophy
**Problem**: Current mini-games heavily favor skill (reflexes, coordination, timing) over strategy, making skill > strategy.

**Solution**: **Prioritize Strategy-Focused Mini-Games** - Address skill variability by choosing games that emphasize strategic decision-making rather than physical/mental skill differences.

**Design Principles for Strategy-Focused Mini-Games**:
1. **Decision-Based, Not Execution-Based**: Games should test "what to do" not "how well you can do it"
2. **Information Asymmetry**: Players have different information and must strategically share/withhold
3. **Resource Management**: Players make choices about how to allocate limited resources
4. **Communication Challenges**: Strategic communication rather than perfect execution
5. **Cooperative Dilemmas**: Games that create interesting trade-offs between cooperation and self-interest

**Avoid These Skill-Heavy Elements**:
- ❌ Reflex-based actions (quick button presses, catching objects)
- ❌ Precision timing (synchronization windows, rhythm games)
- ❌ Fine motor control (precise movements, coordination)
- ❌ Memory challenges (pure memorization without strategic choice)
- ❌ Speed-based challenges (who can react faster)

**Prefer These Strategy-Heavy Elements**:
- ✅ Information sharing decisions (what to reveal, what to hide)
- ✅ Resource allocation choices (how to divide, when to invest)
- ✅ Negotiation and communication (strategic messaging)
- ✅ Risk assessment (when to take risks, when to play safe)
- ✅ Pattern recognition with strategic application (not just recognition)

#### 10.2.2 Examples of Strategy-Focused Mini-Games

**"Information Exchange"**:
- Each player has partial information needed to solve a puzzle
- Players must decide how much information to share (strategic choice)
- Can share truthfully, partially, or deceptively
- Success depends on strategic information management, not skill
- **Cooperation Required**: Both need complete information, but sharing is risky

**"Resource Negotiation"**:
- Players are given limited resources (tokens, cards, etc.)
- They must negotiate how to combine resources to achieve goals
- Each player decides what to contribute (strategic allocation)
- Success depends on negotiation and trust, not execution skill
- **Cooperation Required**: Goals require combined resources

**"Strategic Communication"**:
- Players must coordinate actions but can only communicate through limited channels
- Each player decides what information to communicate (strategic messaging)
- Success depends on effective strategic communication, not perfect execution
- **Cooperation Required**: Coordination requires both players' input

**"Trust Investment"**:
- Players must decide how much to "invest" in cooperation (0-100%)
- Investment determines pot size, but higher investment = higher risk
- Success depends on strategic risk assessment, not skill
- **Cooperation Required**: Combined investment determines outcome

**"Blind Coordination"**:
- Players must make choices without seeing each other's actions
- They can choose to coordinate or act independently
- Success depends on strategic prediction and trust, not reflexes
- **Cooperation Required**: Coordination requires mutual trust

#### 10.2.3 Mini-Game Selection Guidelines

**For Strategy > Skill > Luck Balance**:
- **Primary Pool (70% of games)**: Strategy-focused games (examples above)
- **Secondary Pool (20% of games)**: Light skill games with strategic elements
  - Games where skill matters but strategic choices matter more
  - Example: "Shared Puzzle" where communication strategy > puzzle-solving skill
- **Tertiary Pool (10% of games)**: Pure skill games (for variety only)
  - Only include if they're fun and don't significantly impact outcomes
  - Consider making these "bonus rounds" with fixed pot sizes

**Mini-Game Evaluation Checklist**:
- [ ] Does this game test strategic thinking more than execution skill?
- [ ] Can players of different skill levels compete fairly?
- [ ] Does cooperation require strategic decisions, not just coordination?
- [ ] Are there interesting trade-offs and dilemmas?
- [ ] Does the game create interesting dynamics for the Steal/Share decision?

**Benefits**:
- Directly addresses skill variability through game design
- No need to handicap players (more elegant solution)
- Increases strategic depth naturally
- More accessible to players with different skill levels
- Creates more interesting and varied gameplay

### 10.3 Enhancing Strategic Depth

#### 10.3.1 Information and Reputation System
**Problem**: Limited information makes strategic decisions difficult.

**Solution**: **Public Reputation Dashboard**:
- Display after each round:
  - **Share Rate**: % of times each player has Shared
  - **Steal Success Rate**: % of successful Steals (when opponent Shared)
  - **Trust Network**: Who has Shared with whom (visual graph)
  - **Last 3 Choices**: Recent Steal/Share history for each player
- Players can make informed strategic decisions
- Creates meta-game of reputation management

**Benefits**:
- Enables deeper strategic planning
- Makes reputation a strategic resource
- Adds interesting social dynamics

#### 10.3.2 Strategic Resources: Trust Tokens
**Problem**: Only one strategic decision per round (Steal/Share).

**Solution**: **Trust Token System**:
- Each player starts with 3 Trust Tokens
- Tokens can be spent for strategic advantages:
  - **1 Token**: See opponent's choice 2 seconds before reveal (peek)
  - **2 Tokens**: Force opponent to wait 5 extra seconds (pressure)
  - **3 Tokens**: If both players Share, get 60% of pot instead of 50% (bonus)
- Tokens can be earned:
  - +1 Token for every 3 consecutive Shares with same player
  - +1 Token when you Share and opponent Steals (compensation)

**Benefits**:
- Adds multiple strategic decisions per round
- Creates resource management depth
- Rewards long-term strategic thinking

#### 10.3.3 Alliance and Betrayal Mechanics
**Problem**: Limited strategic depth in relationship management.

**Solution**: **Formal Alliance System**:
- Players can propose **Alliances** (public or secret):
  - Public Alliance: Both players commit to always Share with each other
  - Secret Alliance: Only the two players know (others see "Alliance Formed" but not with whom)
- Alliance Benefits:
  - +2 bonus points when both Share (incentive to maintain)
- Alliance Breaking:
  - If one player Steals, alliance is broken
  - Breaking player loses 1 Trust Token
  - Betrayed player gains 1 Trust Token
- Maximum 1 alliance per player at a time

**Benefits**:
- Adds long-term strategic planning
- Creates interesting betrayal dynamics
- Makes relationships a strategic resource

#### 10.3.4 Catch-Up Mechanics
**Problem**: Players who fall behind have limited ways to catch up strategically.

**Solution**: **Underdog Bonuses**:
- If a player is >15 points behind the leader:
  - They get +1 Trust Token
  - When they participate, pot gets +5 point bonus
  - They can see opponent's reputation stats for free
- Prevents runaway leaders
- Gives trailing players strategic tools

**Benefits**:
- Keeps game competitive
- Rewards strategic play from behind
- Prevents skill/luck from creating insurmountable leads

### 10.4 Improving Fun and Engagement

#### 10.4.1 Enhanced Spectator Experience
**Problem**: Spectators may get bored watching.

**Solution**: **Active Spectator Participation**:
- **Prediction Game**: Spectators predict Steal/Share choices
  - Correct predictions earn "Spectator Points"
  - Spectator with most points gets +1 Trust Token when they next play
- **Influence Tokens**: Spectators get 1 influence token per round
  - Can spend to add +2 seconds to decision timer (pressure)
  - Can spend to show a "hint" (e.g., "Player A has high Share rate")
- **Voting**: Spectators vote on which mini-game should be played (if multiple options)

**Benefits**:
- Keeps all players engaged
- Adds social interaction
- Creates interesting meta-game

#### 10.4.2 Round Variety and Surprises
**Problem**: Repetitive structure may become stale.

**Solution**: **Special Round Types** (10-15% chance):
- **Double Pot Round**: Pot is worth 2x normal (40 points)
- **Blind Round**: Players don't see pot size until after decision
- **Reverse Round**: Steal/Share outcomes are reversed (Share = Steal, Steal = Share)
- **All-Play Round**: All players participate in mini-game, then each chooses Steal/Share independently
- **Auction Round**: Players bid Trust Tokens for right to choose partner

**Benefits**:
- Adds variety and excitement
- Keeps players on their toes
- Creates memorable moments

#### 10.4.3 Strategic Communication Windows
**Problem**: No communication reduces strategic depth.

**Solution**: **Limited Communication Phases**:
- Before decision phase: 30-second "Negotiation Window"
  - Players can make promises, threats, or deals
  - All communication is public (recorded and displayed)
  - No binding agreements, but reputation matters
- After reveal: 15-second "Reaction Window"
  - Players can discuss outcomes
  - Creates social dynamics and future strategy

**Benefits**:
- Adds strategic depth through negotiation
- Creates interesting social dynamics
- Makes reputation and promises matter

### 10.5 Balance Improvements

#### 10.5.1 Point Distribution Refinement
**Current**: Steal + Share = Stealer gets 100%, Sharer gets 0%
**Problem**: Too punishing for Sharer, makes Stealing too powerful.

**Solution**: **Graduated Steal Penalty**:
- **Steal + Share**: Stealer gets 75%, Sharer gets 25% (compensation)
- **Share + Share**: Each gets 50% (unchanged)
- **Steal + Steal**: Both get 0% (unchanged)
- Makes Stealing less dominant, Sharing less risky

**Benefits**:
- Better risk/reward balance
- Makes Sharing more viable
- Reduces "always Steal" optimal strategy

#### 10.5.2 Participation Balance
**Problem**: Some players may participate more than others due to randomness.

**Solution**: **Participation Tracking**:
- System tracks participation count for each player
- If difference > 2, system prioritizes less-participated players
- Guarantees minimum participation: (Total Rounds / Player Count) - 1
- Maximum participation: (Total Rounds / Player Count) + 1

**Benefits**:
- Ensures fair participation
- Prevents luck from favoring some players
- Maintains strategic balance

### 10.6 Implementation Priority

**High Priority** (Core improvements):
1. **Strategy-focused mini-game design** - Replace skill-heavy games with strategy-focused alternatives
2. Standardized pot sizes with strategic bonuses
3. Information/Reputation dashboard
4. Strategic player selection (bidding/invitation system)
5. Graduated Steal penalty (75/25 split)

**Medium Priority** (Enhancement):
6. Trust Token system
7. Alliance mechanics
8. Enhanced spectator experience
9. Catch-up mechanics
10. Mini-game draft system (to further reduce luck in game selection)

**Low Priority** (Variants/Optional):
11. Special round types
12. Communication windows

### 10.7 Testing Considerations

When implementing these improvements, test for:
- **Strategy > Skill > Luck**: Measure decision impact vs. skill impact vs. luck impact
- **Balance**: Ensure no dominant strategies emerge
- **Fun Factor**: Player engagement and enjoyment metrics
- **Game Length**: Ensure improvements don't slow down gameplay
- **Accessibility**: Ensure new mechanics don't exclude players

---

## 11. Conclusion

**Steal or Share** is designed to create memorable social experiences by combining:
- **Cooperative challenges** that build temporary alliances
- **Strategic decisions** that test trust and risk assessment
- **Psychological dynamics** that generate genuine emotional moments
- **Fair participation** that keeps all players engaged

The game succeeds when players are laughing, strategizing, and forming (or breaking) trust with each other. It's not just about winning—it's about the stories that emerge from each round of cooperation and betrayal.

---

**Document End**


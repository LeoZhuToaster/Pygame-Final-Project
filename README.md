[Bamboo Runners]

2D survival game with different enemies, animated transitions, and increasing difficulty 

![screenshot](assets/preview.png)

## Description

Bamboo Runners is a 2D Pygame survival game where the player controls a character to avoid enemies and stay alive as long as possible. The gameplay focuses on movement, timing, and features increasingly difficult enemy spawn patterns. The game includes animated transitions between states and visual effects that change as the player progresses. Its main challenge comes from the fast-paced movement while adapting to different enemy behaviour.

## How to Run

1. Make sure you have **Python 3.13** installed.
2. Install the dependencies:
  `pip install pygame-ce`.*
3. Run the game:
   python main.py

## Controls

| Input | Action |
|-------|--------|
| A / <- | [for moving left] |
| D / -> | [for moving right] |
| Spacebar | [jump and restarting] |
| Esc | [return to menu] |

## Features 

- Player-controlled character with left/right movement and jumping mechanics
- Enemy spawning system with variable spawn probability and increasing difficulty
- Multiple game states (menu, gameplay, restart system)
- Animated transition system between phases 

## Dependencies

- Python 3.13
- pygame-ce

## Assets

Character & Enemy Sprite Sets
Each folder contains animation frames for different enemy types:
- `bat_fly` - bat enemy animation sprites - source: [https://www.reddit.com/r/animation/comments/11gra0k/a_flying_animation_for_a_little_bat_enemy/]
- `birdwalk` - bird enemy walking animation - source: [https://www.powerhoof.com/monster-walk-anims/]
- `blob` - blob enemy animation - source: [https://www.pinterest.com/pin/slime-character-walk-animation--14425661313429021/]
- `catwalk` - cat enemy animation - source: [https://stock.adobe.com/images/cat-walk-cycle-animation-8-bit-pixel-art-cartoon-animate-frame-by-frame-sprite-sheet-for-video-game-vector-illustration-isolated-on-white-background/570480258]
- `dogwalk` - dog enemy animation - source: [https://stock.adobe.com/images/dog-walk-cycle-animation-8-bit-pixel-art-cartoon-animate-frame-by-frame-sprite-sheet-for-video-game-vector-illustration-isolated-on-white-background/574172261]
- `dwarf` - dwarf enemy animation - source: [https://www.youtube.com/watch?v=7T6yOk5n-zk]
- `firefly` - firefly animation - source: [https://www.artstation.com/artwork/o2PG6k]
- `golem_walk` - golem enemy animation - source: [https://monopixelart.itch.io/golems-pack]
- `magefloat` - mage floating animation - source: [https://www.reddit.com/r/PixelArt/comments/16rhkzn/flying/]
- `monster` - monster enemy animation - source: [https://www.reddit.com/r/PixelArt/comments/1j8vi28/four_leg_monster/]
- `redbat` - red bat enemy animation - source: [https://www.newgrounds.com/art/view/urutaudevstudios/character-flying-animation-pixel-art]
- `slime_ani` - slime animation - source: [https://rvros.itch.io/pixel-art-animated-slime]
- `panda_walk` - player character animation - source: [https://www.youtube.com/watch?v=mnnLVZeKd2E]
- `images` - random assortment of all images/assets used

Animation frames - source: [https://claude.ai]
Each folder contains all the animation frames for each different animation
- `endgame_ani` - animation transition to the endgame phase
- `midgame_ani` - animation transition to the midgame phase
- `death_ani` - animation transition to the dying in the earlygame phase
- `endgame_death` - animation transition to the dying in the endgame phase
- `middeath_ani` - animation transition to the dying in the midgame phase
- `victory_ani` - animation transition to the victorygame phase
- `victorydeath_ani` - animation transition to the dying in the victorygame phase

## Starting Point
- Started from 09_pygame_snow for the particle affects throughtout the whole game 

## AI Usage Disclosure
[Full explanation in depth of each AI line are included in the code]
The following AI tools were used in this project:
- Gemini 1.5 Pro
- Claude Sonnet 4

Claude Sonnet 4
Used for:
- generating visual assets for transition screens 

Gemini 1.5 Pro
Used for:
- debugging specific logic errors in enemy reset functions
- suggesting improvements for animation system
- assisting in resolving different game bugs

# Files and line references:
- main.py lines 210–212: enemy reset logic 
- main.py lines 354–390: animation class implementation

The animation class is instantiated 6 times to represent multiple in-game transition effects with shared behavior but different parameters.

Instances:
- lines 394–419
- lines 423–451
- lines 455–484
- lines 488–516
- lines 520–548
- lines 552–580

- main.py lines 602–603: restart logic for enemy + player reset

- main.py line 892: spawn probability system
This logic was used multiple times between the lines 898-1039

- main.py lines 1078–1079: background music looping system
This logic was used multiple times between the lines 1072-1566

- main.py: lines 1104-1113 created a diamond shape 
This logic was used multiple times between the lines 1104-1688

- main.py line 1300: ensure enemies spawn on the floor

- main.py lines 1314–1328: screen flash transition effect
This logic was used multiple times between 1314-1585

## Possible Future Improvements

- [more stages]
- [more enemies better animaton]

## Author

[Leo Zhu]

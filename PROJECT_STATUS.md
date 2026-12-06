# Phoenix Destitute status

## Current milestone

The first newborn scene is playable: choose **Reach for the light** in the crib scene. The choice is saved to the active life and appears in Life Events. It can only be made once and stays recorded when the character is loaded again.

The user applied migration `0029_one_crib_choice` locally on 2026-12-06; Django started at `127.0.0.1:8000` with no system check issues. In-game persistence across reload still awaits confirmation.

## Decisions

- Reuse the existing `LifeEvent` history to persist this first story choice.
- Keep the slice to one newborn choice; no training, aging, or wider progression is included.
- `legacy_game/` remains the preserved original game.

## Next steps

- Play-test the crib choice and Life Events flow in the React/Django development setup.
- Agree on the next small post-birth scene before extending progression.

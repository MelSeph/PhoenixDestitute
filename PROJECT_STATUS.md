# Phoenix Destitute status

## Current milestone

The **Reach for the light** crib choice and **Observe the changing light** discovery are complete and play-tested. Both are saved to the active life and shown in Life Events.

Migrations `0029_one_crib_choice` and `0030_light_observation` are applied locally. The user confirmed the observation milestone is complete.

## Decisions

- Reuse the existing `LifeEvent` history to persist this first story choice.
- Keep the new slice to one environmental observation; caregivers, households, and skill progression remain future work. The observation and existing crib choice are separate records.
- `legacy_game/` remains the preserved original game.

## Next steps

- Design how actual caregivers, household members, and environmental observations are generated before expanding learning.
- Choose the next small playable milestone.

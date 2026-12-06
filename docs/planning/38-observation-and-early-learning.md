# Observation and early learning — 2026-12-06

The user described learning through the character's surroundings. A caregiver or household may include one or both parents, adoptive caregivers, religious orders, servants, other fantasy peoples, monsters, or animals; parents may be absent or dead, and the character may have any number of siblings. Caregiver resources and skills shape what can be observed. The wider environment also teaches: insects, changing light, speech, crafts, professions, and magic can all lead to understanding. Observation may reveal advanced subjects before the character can practice them, and magic need not be innate to be learned.

The next test build adds one bounded environmental observation to the newborn crib: **Observe the changing light**. It records a single discovery in the existing life-event history and remains visible after reload. It does not generate or assume a caregiver, occupants, household, skill progression, or magical talent. Those are later design and implementation work; future observations should derive from the character's actual household and environment.

The earlier **Reach for the light** action remains separate and unchanged. The observation record has its own per-life uniqueness constraint so a retry cannot duplicate this first discovery.

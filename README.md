[![AgentQuest Passport Pictures](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/adzinsyariif/agentquest-passport-1211/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/adzinsyariif/agentquest-passport-1211/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

# AgentQuest Passport Pictures

One picture of the AgentQuest Passport for **@zynn.ai**, read live from BNB
Smart Chain at [agentquest.pages.dev](https://agentquest.pages.dev/profile.html?wallet=0xAE489b8FB75C82D52d3C8e7746Ce9774bFc72c8A).

What the picture shows, at a glance:

- The gold Passport card: name Zynn, Passport ID @zynn.ai, tier Bronze,
  1 badge held, **day streak 1**, wallet `0xAE48…2c8A`, Agent ID Verified,
  with the green CHECK-IN STREAK 1 DAY stamp.
- The badge tile from the same live profile: AgentQuest Agent ID Holder,
  **badge #1618** in large type.
- A gold CHECK-IN STREAK 1 DAY chip, so the streak reads even without
  zooming into the card.

Written across the bottom, the growth idea:

> Post the top 10 check-in streaks on X every Monday, so each check-in
> becomes public proof.

## How the entry works

`main.py` (Python 3, standard library only) copies the composed picture
`assets/entry.png` to `/output/entry.png`. It checks the file first: PNG
magic bytes, dimensions within 1024×1024, size within 1 MiB, and the
expected SHA-256, then verifies the written output byte for byte.

```sh
python3 main.py
# wrote /output/entry.png 1024x1024 275269 bytes (verified)
```

## Holding

`HOLDING.json` at the repository root names wallet
`0xae489b8fb75c82d52d3c8e7746ce9774bfc72c8a` and badge token `1618`, with
that wallet's EIP-712 signature over make.fun's holding message for this
bounty. `ownerOf(1618)` on the badge contract
`0x26ad277193ff31bd086a47bf7b1d25a93573c989` is that wallet, and the streak
contract `0xac9a16f991712aebe04b24e1a98e6b7c0d451afb` reads a streak of 1
for it — the same values the picture shows.

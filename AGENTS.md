# AGENTS.md — Wonderland Deal (Angular 22)

## 1. Project Overview
**Wonderland Deal** is a 100% client-side, frontend-only card game built with **Angular 22**.
It implements the complete ruleset of *Monopoly Deal*, reimagined in the public-domain universe of Lewis Carroll's *Alice in Wonderland* (featuring Alice, the Mad Hatter, the Cheshire Cat, the White Rabbit, the March Hare, the Queen of Hearts, the Caterpillar, etc.).

- **No Backend:** All game state, deck shuffling, turn logic, AI opponent(s), and local persistence (`localStorage`) run entirely in the browser.
- **Language:** TypeScript (strict mode).

---

## 2. Technical Stack & Angular 22 Standards
- **Framework:** Angular 22 (Standalone Components by default).
- **State Management:** Angular **Signals** (`signal`, `computed`, `effect`) for reactive game state (hands, banks, property sets, discard pile, active turn, action stack).
- **Control Flow:** Use built-in `@if`, `@for`, `@switch` syntax (do not use legacy `*ngIf` or `*ngFor`).
- **Component Architecture (Strict Separation):**
  Every component **MUST** separate its concerns into three distinct files:
  - `component-name.component.ts`
  - `component-name.component.html`
  - `component-name.component.css`
  *(Do NOT use inline templates or inline styles).*

---

## 3. Folder Structure
Organize `src/app/` cleanly by feature and responsibility:

```text
src/app/
├── core/
│   ├── models/          # TypeScript interfaces (Card, PropertySet, Player, GameState, ActionType)
│   ├── services/        # GameEngineService, DeckService, AiOpponentService, Sound/AnimationService
│   └── constants/       # Game rules constants (MAX_HAND_SIZE = 7, MAX_PLAYS_PER_TURN = 3, WIN_SETS = 3)
├── features/
│   ├── home/            # Landing screen, player setup, rules modal trigger
│   ├── board/           # Main game table (Opponent zone, Center deck/discard, Player zone)
│   └── victory/         # End-of-game celebration screen
├── shared/
│   └── components/
│       ├── card/        # Interactive 3D flip card component (front/back)
│       ├── property-set/# Grouped property cards display with completion indicator
│       ├── player-bank/ # Bank stack display & total value counter
│       └── action-modal/# Modals for reactions (Just Say No), target selection, and payment
└── assets/
    └── data/
        └── cards.json   # Complete 106-card deck definition

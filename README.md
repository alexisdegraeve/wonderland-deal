# 🎩🃏 Wonderland Deal

🎩🃏 A whimsical card game inspired by Alice in Wonderland and Monopoly Deal mechanics. ✨

**Wonderland Deal** is a whimsical, 100% client-side card game inspired by Lewis Carroll's *Alice in Wonderland* and the fast-paced mechanics of *Monopoly Deal*. Built with **Angular 22**, it features an expressive storybook cartoon aesthetic, large interactive 3D-flipping cards, and a reactive game engine running entirely in the browser.

> 🤖 *Architected and developed with **OpenCode AI** using Angular Signals, standalone components, and strict TypeScript.*

## 🌍 Languages / Langues

The game is **fully bilingual (English / Français)** — the FR/EN toggle sits on the home screen, the board and the victory screen, and the choice is remembered between visits.

- Every UI label, rule, modal prompt, payment summary and game-log line is translated.
- All **106 cards** carry both names and descriptions (`name`/`description` = French, `nameEn`/`descriptionEn` = English in `src/assets/data/cards.json`).
- Switching language mid-game immediately translates cards in hand, on the table, in the bank, the discard pile and the journal.

## ✨ Features

- **Complete 106-Card Deck:** Full implementation of property sets, wildcards, rent cards, tea-cup/tart money cards, and Wonderland-themed action cards.
- **Iconic Wonderland Cast:** Play against the Queen of Hearts, the Mad Hatter, the Cheshire Cat, or the White Rabbit.
- **Interactive 3D Card Flip:** Click any card to smoothly rotate it in 3D space and inspect its ornate Wonderland crest back.
- **Official Rules Engine:** Enforces the 3-plays-per-turn limit, 7-card end-of-turn hand limit, "no change given" debt payments, property-based payments, housing bonuses, and *Cheshire Smile* ("Just Say No") counter-chains.
- **100% Frontend / Zero Backend:** Plays directly in the browser against an AI opponent with instant reactivity powered by Angular Signals, and a resumable saved game in `localStorage`.

## 🃏 Wonderland Card Highlights

| Classic Mechanic | Wonderland Deal Equivalent | Featured Character |
| :--- | :--- | :--- |
| **Deal Breaker** | *"Off with Their Head!"* | Queen of Hearts |
| **Just Say No** | *"Cheshire Smile"* | Cheshire Cat |
| **Forced Deal** | *"Hat Swap"* | Mad Hatter & March Hare |
| **Sly Deal** | *"Cheshire Cat's Snatch"* | Cheshire Cat |
| **Pass Go** | *"Draw 2 Cards"* | White Rabbit |
| **It's My Birthday** | *"An Unbirthday!"* | Dormouse |
| **Double The Rent** | *"Growing Potion"* | Alice |
| **House / Hotel** | *"Tea House" / "Hatter's Hotel"* | Mad Hatter |

## 🛠️ Tech Stack

- **Framework:** [Angular](https://angular.dev) (v22 — Standalone Components & Signals)
- **Language:** TypeScript (Strict Mode)
- **Styling:** Pure CSS3 (3D Transforms, Custom Properties, Responsive Layout)
- **Data:** Static JSON deck configuration (`src/assets/data/cards.json`)
- **AI Workflow:** OpenCode AI (`AGENTS.md` driven)

## 🚀 Getting Started

### Prerequisites

Ensure you have [Node.js](https://nodejs.org) and the [Angular CLI](https://github.com) installed on your system.

### Installation & Local Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/wonderland-deal.git
   cd wonderland-deal
   npm install
   ```
2. **Play in dev mode:**
   ```bash
   npx ng serve   # http://localhost:4200
   ```
3. **Production build:**
   ```bash
   npx ng build   # output in dist/wonderland-deal/browser (assets at the root, incl. assets/data/cards.json)
   ```

---

## 🏗️ Architecture (100% browser frontend)

The Angular application lives at the repository root (`src/` is the frontend) and follows `AGENTS.md`:

```text
src/
├── assets/data/cards.json          # Official deck: exactly 106 cards (FR + EN names/descriptions)
├── styles.css                      # Global felt-table theme, storybook styling
└── app/
    ├── app.component.*             # Root shell + <router-outlet>
    ├── app.routes.ts               # '' = home · 'board' = game board · 'victory'
    ├── core/
    │   ├── models/                 # card / player / game (strict types, no DOM)
    │   ├── constants/              # 7-card hand limit, 3 plays/turn, 3 sets to win, rent charts
    │   └── services/
    │       ├── deck.service.ts           # Loads cards.json (HttpClient), validates 106, shuffles
    │       ├── game-engine.service.ts    # Full engine (Signals): turns, "Cheshire Smile" chains, no-change payments
    │       ├── ai-opponent.service.ts    # Pure AI decisions (play planning, optimal payment, discarding)
    │       ├── language.service.ts       # FR/EN dictionary, persisted toggle, localized card/set names
    │       └── sound.service.ts          # Generated WebAudio bleeps (no audio assets)
    ├── features/
    │   ├── home/                   # Player name, opponent choice, rules, resume saved game
    │   ├── board/                  # Board: opponent, deck/discard/journal, player hand
    │   └── victory/                # Confetti victory screen
    └── shared/components/
        ├── card/                   # Large Lewis Carroll cartoon SVG card + 3D flip on click
        ├── property-set/           # Grouped set, completion crown, rent chart, house/hotel badges
        ├── player-bank/            # Bank stack & total value counter
        ├── lang-toggle/            # FR/EN language switcher
        └── action-modal/           # Target selection, "Smile" reactions, payment, discarding (> 7 cards)
```

Every component is split into `.component.ts` / `.component.html` / `.component.css`
(no inline templates or styles). Game state lives in Angular **Signals**; the engine orchestrates
asynchronous resolutions (target selection → reaction chain → payment) through promises resolved
by the modal, which powers both the human player and the AI.

### Deck composition (106 cards)

| Type | Count | Detail |
| :--- | :--- | :--- |
| Properties | 28 | 10 sets (2 to 4 cards each) |
| Wild properties | 11 | 1 rainbow, 4 railroad/utility, 2+2+2 pairs |
| Rents | 13 | 3 wild + 5 pairs × 2 |
| Actions | 34 | Draw 2 ×10, Snatch ×3, Hat Swap ×3, Off with Their Head ×2, Cheshire Smile ×3, Debt ×3, Unbirthday ×3, Potion ×2, House ×3, Hotel ×2 |
| Money | 20 | 1M ×10, 2M ×5, 3M ×3, 4M ×1, 5M ×1 |

### Implemented rules

- 3 plays per turn, draw 2 cards (except on the first turn), 7-card hand limit at end of turn.
- Official rent charts, House (+3M) / Hotel (+4M) bonuses, Potion doubling the turn's next rent.
- Payment: bank first, then properties; **no change given** (overpayment is lost).
- *Cheshire Smile* / "Just Say No" counter-chains until the cards run out.
- Snatching and swapping are forbidden on completed sets; "Off with Their Head!" seizes a complete set.
- AI opponent (4 selectable characters): completes its sets, plays houses/hotels, times its doubled rents, blocks nasty actions with its Smile.
- Auto-saved in `localStorage` at the start of your turn: the "Resume saved game" button reappears on the home screen.

## 🤖 Credits

Architected and developed with **OpenCode AI**, driven by `AGENTS.md` (technical rules) — the visual and
gameplay experience (large SVG storybook cards, 3D flips, bilingual interface) follows the tabletop
spirit of Lewis Carroll's *Alice's Adventures in Wonderland* (public domain).

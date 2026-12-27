### Fichier `UX.md` (Design épuré, style Cartoon Lewis Carroll & Flip 3D)

```markdown
# UX.md — Visual Identity & Interaction Design

## 1. Visual Direction & Theme
- **Aesthetic:** Clean, modern, minimalist layout paired with **expressive storybook cartoon illustrations** inspired by classic 2D hand-drawn animation (Disney-esque charm and expressiveness) applied strictly to Lewis Carroll's public-domain *Alice in Wonderland* universe.
- **Atmosphere:** Whimsical, warm, and uncluttered. Avoid visual noise on the board so the large, detailed cards remain the centerpiece.
- **Color Palette:**
  - **Table Background:** Soft parchment cream (`#FAF6F0`) or deep velvet emerald (`#1B3B2B`) with subtle, clean geometric framing.
  - **Card Surface:** Crisp ivory white (`#FFFFFF`) with bold, clean ink outlines (`#1E1E24`) and vibrant pastel/jewel accents matching each property color group.
  - **Typography:** Expressive serif/storybook display font for card titles (e.g., *Cinzel* or *Playfair Display*) paired with a clean, highly readable sans-serif for rules and numbers (e.g., *Plus Jakarta Sans* or *Inter*).

---

## 2. Iconic Characters Representation
Each card group features bespoke cartoon character art/avatars with expressive poses:
- **Queen of Hearts:** Dramatic, imperious expression with heart-shaped crown (Dark Blue properties & *Deal Breaker*).
- **Mad Hatter & March Hare:** Energetic, eccentric tea-party pose (Orange properties & *Forced Deal*).
- **Cheshire Cat:** Mischievous wide grin, floating stripes (Railroads & *Just Say No*).
- **White Rabbit:** Anxious, checking his pocket watch (Light Blue properties & *Pass Go*).
- **Alice:** Curious, expressive pose with potion bottle and cake (Utilities & *Double The Rent*).
- **The Caterpillar:** Relaxed on a giant mushroom (Pink properties).
- **Card Soldiers:** Comical playing-card guards painting roses red (Brown & Red properties).

---

## 3. Card Design & Sizing ("Large Cards")
Cards must be **generously sized** so illustrations, rent tables, and icons are effortlessly readable without squinting:
- **Dimensions:**
  - **In Hand / Preview:** `width: 200px; height: 290px` (aspect ratio ~`1 : 1.45`).
  - **On Board (Stacked Properties/Bank):** Slightly scaled (`width: 150px; height: 215px`) with smart vertical overlapping (`margin-top: -155px`) so color headers and monetary values remain visible at all times.
- **Card Anatomy (Front):**
  - Top-left & bottom-right **Coin Badge** showing the card's monetary value (`1M` to `10M`) inside a golden teacup/tart icon.
  - Top banner in bold property color (or ornate gold header for Action/Money cards).
  - Central **Cartoon Character Illustration** framed cleanly.
  - Bottom clean white box with crisp typography showing **Rent tiers** or **Action effect description**.

---

## 4. Signature Interaction: 3D Click-to-Flip Animation
Every card component (`app-card`) must support an interactive **3D flip animation** on click (or inspection trigger) to view the back of the card:
- **Back Design (Verso):** An ornate, symmetrical playing-card back featuring a golden keyhole, pocket watch motifs, swirling rose vines, and the *Wonderland Deal* crest on a deep royal burgundy/indigo background.
- **Animation Specs (CSS 3D Transforms):**
  - Container uses `perspective: 1000px`.
  - Inner wrapper uses `transform-style: preserve-3d` and `transition: transform 0.6s cubic-bezier(0.34, 1.56, 0.64, 1)` (subtle cartoon spring bounce).
  - Front and back faces use `backface-visibility: hidden`.
  - Clicking/tapping toggles `.is-flipped` (`transform: rotateY(180deg)`).
- **Contextual Behavior:**
  - In the player's hand or deck preview, clicking a card toggles between **Play/Inspect** and **Flip to Verso** (e.g., direct click flips the card, while a sleek hover action bar offers *"Play to Bank"*, *"Play as Property"*, or *"Use Action"*).

---

## 5. Board Layout & Micro-Interactions
- **Clean 3-Zone Table Layout:**
  1. **Top Zone (Opponent):** Opponent's face-down hand fan (showing card count), their Bank total, and their Property sets.
  2. **Center Zone (The Tea Table):** Draw pile (face-down 3D stack), Discard pile (face-up top card), Turn Indicator badge (`Your Turn — 2/3 Plays Left`), and contextual Action prompt banner.
  3. **Bottom Zone (Player):** Player's Bank, Player's Property sets, and the interactive fanned Hand at the bottom edge.
- **Hover & Play Feedback:**
  - Hovering over a card in hand smoothly elevates it (`translateY(-24px) scale(1.06)`) with a soft drop shadow.
  - Complete property sets glow with a subtle golden crown badge (`Complete Set 👑`).
  - Debt payment modal highlights valid cards in the player's Bank/Properties with a pulsing gold border so paying is intuitive with simple clicks.
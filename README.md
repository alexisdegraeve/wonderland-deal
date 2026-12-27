# 🎩🃏 Wonderland Deal

🎩🃏 A whimsical, card game inspired by Alice in Wonderland and Monopoly Deal mechanics. ✨

**Wonderland Deal** is a whimsical, 100% client-side card game inspired by Lewis Carroll's *Alice in Wonderland* and the fast-paced mechanics of *Monopoly Deal*. Built with **Angular 22**, it features an expressive storybook cartoon aesthetic, large interactive 3D-flipping cards, and a reactive game engine running entirely in the browser.

> 🤖 *Architected and developed with **OpenCode AI** using Angular Signals, standalone components, and strict TypeScript.*

---

## ✨ Features

- **Complete 106-Card Deck:** Full implementation of property sets, wildcards, rent cards, tea-cup/tart money cards, and Wonderland-themed action cards.
- **Iconic Wonderland Cast:** Play alongside the Queen of Hearts, the Mad Hatter, the March Hare, the Cheshire Cat, the White Rabbit, the Caterpillar, and Alice.
- **Interactive 3D Card Flip:** Click any card to smoothly rotate it in 3D space and inspect its ornate Wonderland crest back.
- **Official Rules Engine:** Enforces the 3-plays-per-turn limit, 7-card end-of-turn hand limit, "no change given" debt payments, property-based payments, and *Cheshire Smile* ("Just Say No") counter-chains.
- **100% Frontend / Zero Backend:** Plays directly in the browser against an AI opponent with instant reactivity powered by Angular Signals.

---

## 🃏 Wonderland Card Highlights

| Classic Mechanic | Wonderland Deal Equivalent | Featured Character |
| :--- | :--- | :--- |
| **Deal Breaker** | *"Qu'on lui coupe la tête !"* | Queen of Hearts |
| **Just Say No** | *"Sourire du Cheshire"* | Cheshire Cat |
| **Forced Deal** | *"Échange de Chapeaux"* | Mad Hatter & March Hare |
| **Pass Go** | *"Piochez 2 Cartes"* | White Rabbit |
| **It's My Birthday** | *"Un Non-Anniversaire !"* | Tea Party Guests |
| **Double The Rent** | *"Potion Grandissante"* | Alice |

---

## 🛠️ Tech Stack

- **Framework:** [Angular](https://angular.dev) (v22 — Standalone Components & Signals)
- **Language:** TypeScript (Strict Mode)
- **Styling:** Pure CSS3 (3D Transforms, Custom Properties, Responsive Layout)
- **Data:** Static JSON deck configuration (`src/assets/data/cards.json`)
- **AI Workflow:** OpenCode AI (`AGENTS.md` & `UX.md` driven)

---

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
   npx ng build   # sortie dans dist/wonderland-deal/browser (assets à la racine, dont assets/data/cards.json)
   ```

---

## 🏗️ Architecture (frontend 100 % navigateur)

L'application Angular est à la racine du dépôt (`src/` = le frontend) et suit `AGENTS.md` :

```text
src/
├── assets/data/cards.json          # Deck officiel : exactement 106 cartes
├── styles.css                      # Nappe globale, thème conte de fées
└── app/
    ├── app.component.*             # Coquille racine + <router-outlet>
    ├── app.routes.ts               # '' = accueil · 'board' = plateau · 'victory'
    ├── core/
    │   ├── models/                 # card / player / game (types stricts, aucun DOM)
    │   ├── constants/              # 7 cartes max, 3 actions/tour, 3 collections pour gagner, barèmes de loyers
    │   └── services/
    │       ├── deck.service.ts           # Charge cards.json (HttpClient), valide 106, mélange
    │       ├── game-engine.service.ts    # Moteur complet (Signals) : tours, chaînes « Sourire du Cheshire », paiement sans monnaie
    │       ├── ai-opponent.service.ts    # Décisions pures de l'IA (plan de jeu, paiement optimal, défausse)
    │       └── sound.service.ts          # Petits sons WebAudio générés (aucun asset audio)
    ├── features/
    │   ├── home/                   # Nom du joueur, choix d'adversaire, règles, reprise de partie
    │   ├── board/                  # Plateau : adversaire, paquet/défausse/journal, main du joueur
    │   └── victory/                # Écran de victoire confettis
    └── shared/components/
        ├── card/                   # Grande carte SVG cartoon Lewis Carroll + flip 3D au clic
        ├── property-set/           # Collection groupée, couronne, barème de loyer, maison/hôtel
        ├── player-bank/            # Banque et total en millions
        └── action-modal/           # Cibles, réactions « Sourire », paiement, défausse (> 7 cartes)
```

Chaque composant est séparé en `.component.ts` / `.component.html` / `.component.css`
(aucun template ni style inline). L'état du jeu vit dans des **Signals** Angular ;
le moteur orchestre les résolutions asynchrones (sélection de cible → chaîne de réactions →
paiement) via des promesses résolues par la modale, ce qui alimente à la fois l'humain et l'IA.

### Composition du paquet (106 cartes)

| Type | Nombre | Détail |
| :--- | :--- | :--- |
| Propriétés | 28 | 10 collections (2 à 4 cartes chacune) |
| Propriétés sauvages | 11 | 1 arc-en-ciel, 4 voies/ateliers, 2+2+2 paires |
| Loyers | 13 | 3 sauvages + 5 paires × 2 |
| Actions | 34 | Piochez ×10, Vol ×3, Échange ×3, « Coupe la tête » ×2, Sourire ×3, Dette ×3, Non-Anniversaire ×3, Potion ×2, Maison ×3, Hôtel ×2 |
| Argent | 20 | 1M ×10, 2M ×5, 3M ×3, 4M ×1, 5M ×1 |

### Règles implémentées

- 3 actions par tour, pioche de 2 (sauf le premier tour), main limitée à 7 en fin de tour.
- Loyer selon le barème officiel, bonus Maison (+3M) / Hôtel (+4M), Potion qui double le loyer du tour.
- Paiement : banque d'abord, puis propriétés ; **aucune monnaie rendue** (le surpaiement est perdu).
- Chaînes de « Sourire du Cheshire » / *Just Say No* en contre-réaction, jusqu'à épuisement des cartes.
- Vol et échange interdits sur les collections complètes ; saisie d'une collection complète par « Qu'on lui coupe la tête ! ».
- IA adversaire (4 personnages au choix) : complète ses collections, joue maisons/hôtels, loyers doublés au bon moment, contre les actions néfastes avec son Sourire.
- Sauvegarde automatique dans `localStorage` au début de ton tour : le bouton « Reprendre la partie » réapparaît sur l'accueil.

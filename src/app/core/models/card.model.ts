export type PropertyColor =
  | 'brown' | 'light-blue' | 'pink' | 'orange' | 'red' | 'yellow'
  | 'green' | 'dark-blue' | 'railroad' | 'utility';

export type CardType = 'property' | 'wild-property' | 'rent' | 'money' | 'action';

export type ActionKind =
  | 'pass-go' | 'sly-deal' | 'forced-deal' | 'deal-breaker' | 'just-say-no'
  | 'debt-collector' | 'birthday' | 'double-rent' | 'house' | 'hotel';

export type ArtKey =
  | 'alice' | 'rabbit' | 'cheshire' | 'grin' | 'hatter' | 'hare' | 'queen'
  | 'caterpillar' | 'dormouse' | 'tweedle' | 'gryphon' | 'cardsoldier'
  | 'tarts' | 'teacup' | 'table' | 'potion' | 'mushroom' | 'key' | 'door'
  | 'croquet' | 'pocketwatch' | 'hat' | 'crown' | 'train' | 'factory'
  | 'lake' | 'rose' | 'lantern' | 'sparkle';

/** Définition lue depuis assets/data/cards.json (une ligne = un exemplaire du deck). */
export interface CardDefinition {
  id: string;
  name: string;
  /** Variante anglaise (le champ `name` reste la version française). */
  nameEn?: string;
  descriptionEn?: string;
  type: CardType;
  value: number;
  art: ArtKey;
  /** Chemin optionnel vers une illustration (SVG/PNG/JPG) dans les assets. */
  image?: string;
  description: string;
  color?: PropertyColor;
  colors?: PropertyColor[];
  setSize?: number;
  rent?: number[];
  action?: ActionKind;
}

export interface CardDeckFile {
  version: number;
  name: string;
  total: number;
  cards: CardDefinition[];
}

/** Instance en jeu (copie d'une définition, identifiant unique par partie). */
export interface Card extends CardDefinition {
  uid: string;
  /** Couleur effectivement choisie pour une carte sauvage jouée. */
  assignedColor?: PropertyColor;
}

export function isJustSayNo(card: Card): boolean {
  return card.type === 'action' && card.action === 'just-say-no';
}

/** Couleur effective d'une carte propriété/sauvage déjà posée. */
export function effectiveColor(card: Card): PropertyColor | undefined {
  return card.type === 'property' ? card.color : card.assignedColor;
}

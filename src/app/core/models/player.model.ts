import { Card, PropertyColor } from './card.model';
import { PROPERTY_SETS } from '../constants/game.constants';

export interface PropertySetState {
  color: PropertyColor;
  cards: Card[];
  houseCard?: Card;
  hotelCard?: Card;
}

export interface Player {
  id: number;
  name: string;
  isAi: boolean;
  avatar: 'cheshire' | 'hatter' | 'queen' | 'rabbit';
  hand: Card[];
  bank: Card[];
  propertySets: PropertySetState[];
}

export function emptyPlayer(id: number, name: string, isAi: boolean, avatar: Player['avatar']): Player {
  return { id, name, isAi, avatar, hand: [], bank: [], propertySets: [] };
}

export function isSetComplete(set: PropertySetState): boolean {
  return set.cards.length >= PROPERTY_SETS[set.color].setSize;
}

export function completedSetsCount(player: Player): number {
  return player.propertySets.filter(isSetComplete).length;
}

export function playerTotalAssets(player: Player): number {
  const bank = player.bank.reduce((s, c) => s + c.value, 0);
  const props = player.propertySets.reduce((s, set) => s + set.cards.reduce((ss, c) => ss + c.value, 0), 0);
  return bank + props;
}

export function bankTotal(player: Player): number {
  return player.bank.reduce((s, c) => s + c.value, 0);
}

/** Cartes propriété/sauvage jouables comme cibles (hors collections complètes). */
export function stealableCards(player: Player): { card: Card; set: PropertySetState }[] {
  const out: { card: Card; set: PropertySetState }[] = [];
  for (const set of player.propertySets) {
    if (isSetComplete(set)) continue;
    for (const card of set.cards) out.push({ card, set });
  }
  return out;
}

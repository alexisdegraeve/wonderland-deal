import { Injectable } from '@angular/core';
import { Card, PropertyColor, effectiveColor, isJustSayNo } from '../models/card.model';
import { Player, isSetComplete, completedSetsCount, stealableCards, bankTotal } from '../models/player.model';
import { SelectionPayload, TargetedKind } from '../models/game.model';
import { PROPERTY_SETS } from '../constants/game.constants';

export interface AiPlan {
  cardUid: string;
  payload?: SelectionPayload;
}

export interface AiContext {
  doubleArmed: boolean;
  playsLeft: number;
  rentFor: (player: Player, color: PropertyColor) => number;
}

/**
 * Décisions de l'adversaire IA : fonctions pures (état lu, jamais muté).
 * Le moteur appelle ces méthodes puis applique le plan.
 */
@Injectable({ providedIn: 'root' })
export class AiOpponentService {
  /** L'IA bloque-t-elle avec « Sourire du Cheshire » ? */
  decideReaction(kind: TargetedKind, amount: number | null): boolean {
    if (kind === 'deal-breaker' || kind === 'sly-deal' || kind === 'forced-deal') return true;
    if (kind === 'debt-collector') return true;
    if (kind === 'birthday') return Math.random() < 0.55;
    if (kind === 'rent') {
      const a = amount ?? 0;
      if (a >= 3) return true;
      if (a === 2) return Math.random() < 0.4;
      return false;
    }
    return false;
  }

  /** Meilleure couleur d'accueil pour une carte sauvage. */
  chooseWildColor(player: Player, colors: PropertyColor[]): PropertyColor {
    let best = colors[0];
    let bestScore = -Infinity;
    for (const color of colors) {
      const set = player.propertySets.find((s) => s.color === color);
      const count = set?.cards.length ?? 0;
      const meta = PROPERTY_SETS[color];
      let score = count * 10 + meta.rent[Math.min(count, meta.rent.length - 1)];
      if (count + 1 >= meta.setSize) score += 100;
      if (score > bestScore) { bestScore = score; best = color; }
    }
    return best;
  }

  /**
   * Cartes à verser pour une dette, banque d'abord (règle officielle),
   * surpaiement minimal accepté : aucune monnaie n'est rendue.
   */
  choosePaymentCards(player: Player, amount: number): string[] {
    const bankCards = player.bank;
    if (bankTotal(player) >= amount) {
      return bestSubset(bankCards, amount);
    }
    const ids = bankCards.map((c) => c.uid);
    const remainder = amount - bankTotal(player);
    const propCards = player.propertySets.flatMap((s) => s.cards);
    return [...ids, ...bestSubset(propCards, remainder)];
  }

  /** Défausse l'IA de ses cartes les moins utiles (fin de tour, > 7 cartes). */
  chooseDiscardIds(player: Player, count: number): string[] {
    return [...player.hand]
      .sort((a, b) => this.keepScore(a, player) - this.keepScore(b, player))
      .slice(0, count)
      .map((c) => c.uid);
  }

  private keepScore(card: Card, player: Player): number {
    if (isJustSayNo(card)) {
      const jsnCount = player.hand.filter(isJustSayNo).length;
      return jsnCount > 1 ? 25 : 80;
    }
    if (card.type === 'action') {
      switch (card.action) {
        case 'deal-breaker': return 95;
        case 'house': case 'hotel': return completedSetsCount(player) > 0 ? 70 : 15;
        case 'double-rent': return player.propertySets.length > 0 ? 45 : 20;
        case 'sly-deal': return 55;
        case 'forced-deal': return 50;
        case 'pass-go': return 60;
        case 'debt-collector': case 'birthday': return 35;
        default: return 40;
      }
    }
    if (card.type === 'rent') return player.propertySets.length > 0 ? 50 : 20;
    if (card.type === 'property') {
      const set = player.propertySets.find((s) => s.color === card.color);
      return set ? 75 : 45 + card.value * 3;
    }
    if (card.type === 'wild-property') return 85;
    return 10 + card.value; // argent : on garde peu, sauf grosses coupures
  }

  /** Score d'une carte adverse volée : compléter un set d'abord, puis la valeur. */
  private stealScore(player: Player, card: Card): number {
    const color = effectiveColor(card);
    let score = card.value * 5;
    if (color) {
      const own = player.propertySets.find((s) => s.color === color);
      const ownCount = own?.cards.length ?? 0;
      if (ownCount + 1 >= PROPERTY_SETS[color].setSize) score += 120;
      else if (ownCount > 0) score += 20;
    }
    if (card.type === 'wild-property') score += 30;
    return score;
  }

  private bestRentColor(player: Player, card: Card, ctx: AiContext): PropertyColor | null {
    const owned = player.propertySets.map((s) => s.color);
    const eligible = (card.colors ?? []).length === 0
      ? owned
      : owned.filter((c) => (card.colors ?? []).includes(c));
    if (eligible.length === 0) return null;
    return eligible.sort((a, b) => ctx.rentFor(player, b) - ctx.rentFor(player, a))[0];
  }

  /** Plan de jeu de l'IA pour une action de son tour. */
  planPlay(player: Player, opponent: Player, ctx: AiContext): AiPlan | null {
    const hand = player.hand;
    const find = (fn: (c: Card) => boolean) => hand.find(fn);
    const plan = (card: Card, payload?: SelectionPayload): AiPlan => ({ cardUid: card.uid, payload });

    // 1. Loyer doublé : rentabiliser la potion immédiatement.
    const rentCard = (c: Card) => c.type === 'rent';
    if (ctx.doubleArmed) {
      const rc = find(rentCard);
      if (rc) { const color = this.bestRentColor(player, rc, ctx); if (color) return plan(rc, { color }); }
    }

    // 2. Sceller une collection adverse complète.
    const db = find((c) => c.action === 'deal-breaker');
    const oppComplete = opponent.propertySets.filter(isSetComplete);
    if (db && oppComplete.length > 0) {
      const target = [...oppComplete].sort(
        (a, b) => ctx.rentFor(opponent, b.color) - ctx.rentFor(opponent, a.color))[0];
      return plan(db, { color: target.color });
    }

    // 3. Piocher pour densifier la main.
    const passGo = find((c) => c.action === 'pass-go');
    if (passGo) return plan(passGo);

    // 4. Maison / hôtel sur une collection fructueuse.
    const house = find((c) => c.action === 'house');
    if (house) {
      const sets = player.propertySets.filter((s) => isSetComplete(s) && !s.houseCard);
      if (sets.length) return plan(house, { color: sets.sort((a, b) => ctx.rentFor(player, b.color) - ctx.rentFor(player, a.color))[0].color });
    }
    const hotel = find((c) => c.action === 'hotel');
    if (hotel) {
      const sets = player.propertySets.filter((s) => isSetComplete(s) && s.houseCard && !s.hotelCard);
      if (sets.length) return plan(hotel, { color: sets.sort((a, b) => ctx.rentFor(player, b.color) - ctx.rentFor(player, a.color))[0].color });
    }

    const stealable = stealableCards(opponent);

    // 5. Propriété/sauvage qui complète une collection.
    for (const card of hand) {
      if (card.type === 'property' && card.color) {
        const set = player.propertySets.find((s) => s.color === card.color);
        if (set && set.cards.length + 1 >= PROPERTY_SETS[card.color].setSize) return plan(card);
      }
      if (card.type === 'wild-property') {
        const color = this.chooseWildColor(player, card.colors ?? []);
        const set = player.propertySets.find((s) => s.color === color);
        if (set && set.cards.length + 1 >= PROPERTY_SETS[color].setSize) return plan(card, { color });
      }
    }

    // 6. Vol du Cheshire (attrape d'abord ce qui complète).
    const sly = find((c) => c.action === 'sly-deal');
    if (sly && stealable.length > 0) {
      const best = [...stealable].sort((a, b) => this.stealScore(player, b.card) - this.stealScore(player, a.card))[0];
      return plan(sly, { targetCardUid: best.card.uid });
    }

    // 7. Échange de chapeaux seulement si l'échange est favorable.
    const forced = find((c) => c.action === 'forced-deal');
    const ownStealable = stealableCards(player);
    if (forced && stealable.length > 0 && ownStealable.length > 0) {
      const best = [...stealable].sort((a, b) => this.stealScore(player, b.card) - this.stealScore(player, a.card))[0];
      const colour = effectiveColor(best.card);
      const completes = colour && (player.propertySets.find((s) => s.color === colour)?.cards.length ?? 0) + 1 >= PROPERTY_SETS[colour].setSize;
      const give = [...ownStealable].sort((a, b) => a.card.value - b.card.value)[0];
      if (completes || best.card.value > give.card.value + 1) {
        return plan(forced, { targetCardUid: best.card.uid, ownCardUid: give.card.uid });
      }
    }

    // 8. Poser des propriétés / sauvages.
    const prop = find((c) => c.type === 'property');
    if (prop) return plan(prop);
    const wild = find((c) => c.type === 'wild-property');
    if (wild) return plan(wild, { color: this.chooseWildColor(player, wild.colors ?? []) });

    // 9. Potion puis loyer (s'il reste au moins 2 actions).
    const dbl = find((c) => c.action === 'double-rent');
    const anyRent = find(rentCard);
    if (dbl && anyRent && ctx.playsLeft >= 2 && this.bestRentColor(player, anyRent, ctx)) return plan(dbl);

    // 10. Loyer le plus juteux.
    if (anyRent) {
      const color = this.bestRentColor(player, anyRent, ctx);
      if (color && ctx.rentFor(player, color) > 0) return plan(anyRent, { color });
    }

    // 11. Dette / non-anniversaire.
    const debt = find((c) => c.action === 'debt-collector');
    if (debt) return plan(debt);
    const bday = find((c) => c.action === 'birthday');
    if (bday) return plan(bday);

    // 12. Argent à la banque (on garde les actions pour plus tard).
    const money = find((c) => c.type === 'money');
    if (money) return plan(money);

    return null;
  }
}

/** Sous-ensemble de somme >= cible, surpaiement minimal, puis moins de cartes. */
function bestSubset(cards: Card[], target: number): string[] {
  if (target <= 0) return [];
  const total = cards.reduce((s, c) => s + c.value, 0);
  if (total < target) return cards.map((c) => c.uid);
  const cap = target + Math.max(...cards.map((c) => c.value), 0);
  interface Entry { ids: string[]; count: number }
  const dp = new Map<number, Entry>([[0, { ids: [], count: 0 }]]);
  for (const card of cards) {
    const snapshot = [...dp.entries()];
    for (const [sum, entry] of snapshot) {
      const newSum = Math.min(sum + card.value, cap);
      const candidate: Entry = { ids: [...entry.ids, card.uid], count: entry.count + 1 };
      const current = dp.get(newSum);
      if (!current || candidate.count < current.count) dp.set(newSum, candidate);
    }
  }
  let bestSum = Infinity;
  let best: Entry | null = null;
  for (const [sum, entry] of dp) {
    if (sum >= target && sum < bestSum) { bestSum = sum; best = entry; }
  }
  return best?.ids ?? cards.map((c) => c.uid);
}

import { computed, inject, Injectable, signal } from '@angular/core';
import { Card, PropertyColor, effectiveColor, isJustSayNo } from '../models/card.model';
import {
  Player, PropertySetState, emptyPlayer, isSetComplete, completedSetsCount,
  playerTotalAssets, stealableCards,
} from '../models/player.model';
import {
  DiscardRequest, GameSettings, GameSnapshot, PaymentRequest, ReactionRequest,
  SelectionPayload, SelectionRequest, TargetedKind,
} from '../models/game.model';
import {
  DECK_TOTAL, DRAW_PER_TURN, HOUSE_BONUS, HOTEL_BONUS, INITIAL_HAND_SIZE,
  MAX_HAND_SIZE, MAX_PLAYS_PER_TURN, PROPERTY_SETS, SAVE_KEY, WIN_SETS,
} from '../constants/game.constants';
import { DeckService } from './deck.service';
import { AiOpponentService } from './ai-opponent.service';
import { SoundService } from './sound.service';
import { LanguageService } from './language.service';

const delay = (ms: number) => new Promise<void>((r) => setTimeout(r, ms));
const other = (id: number) => 1 - id;

@Injectable({ providedIn: 'root' })
export class GameEngineService {
  private readonly deckService = inject(DeckService);
  private readonly ai = inject(AiOpponentService);
  readonly sound = inject(SoundService);
  readonly i18n = inject(LanguageService);

  // ---- État Signals ----
  readonly players = signal<Player[]>([]);
  readonly deck = signal<Card[]>([]);
  readonly discardPile = signal<Card[]>([]);
  readonly currentPlayerIndex = signal(0);
  readonly playsLeft = signal(MAX_PLAYS_PER_TURN);
  readonly doubleArmed = signal(false);
  readonly started = signal(false);
  readonly winnerId = signal<number | null>(null);
  readonly turnCount = signal(0);
  readonly logEntries = signal<string[]>([]);
  readonly settings = signal<GameSettings>({
    playerName: 'Alice', opponentName: 'Chat du Cheshire', opponentAvatar: 'cheshire',
  });
  readonly isAiThinking = signal(false);
  readonly selectionRequest = signal<SelectionRequest | null>(null);
  readonly reactionRequest = signal<ReactionRequest | null>(null);
  readonly paymentRequest = signal<PaymentRequest | null>(null);
  readonly discardRequest = signal<DiscardRequest | null>(null);

  readonly currentPlayer = computed(() => this.players()[this.currentPlayerIndex()]);
  readonly humanPlayer = computed(() => this.players()[0]);
  readonly aiPlayer = computed(() => this.players()[1]);
  readonly winner = computed(() => {
    const id = this.winnerId();
    return id === null ? undefined : this.players()[id];
  });
  readonly topDiscard = computed(() => this.discardPile()[this.discardPile().length - 1]);
  readonly isBusy = computed(
    () => this.isAiThinking() || !!this.selectionRequest() || !!this.reactionRequest()
      || !!this.paymentRequest() || !!this.discardRequest(),
  );

  private sessionId = 0;
  private aiRunning = false;
  private firstTurnPending = true;
  private selectionResolver: ((p: SelectionPayload | null) => void) | null = null;
  private reactionResolver: ((play: boolean) => void) | null = null;
  private paymentResolver: ((ids: string[]) => void) | null = null;
  private discardResolver: ((ids: string[]) => void) | null = null;

  getPlayer(id: number): Player | undefined {
    return this.players()[id];
  }

  hasSavedGame(): boolean {
    try {
      const raw = localStorage.getItem(SAVE_KEY);
      if (!raw) return false;
      const snap = JSON.parse(raw) as GameSnapshot;
      return snap.version === 1 && snap.players?.length === 2 && snap.currentPlayerIndex === 0;
    } catch {
      return false;
    }
  }

  /** Arrête toute interaction en cours (retour à l'accueil, nouvelle partie…). */
  stopInteractions(): void {
    this.sessionId += 1;
    this.selectionResolver?.(null);
    this.reactionResolver?.(false);
    this.paymentResolver?.([]);
    this.discardResolver?.([]);
    this.selectionResolver = this.reactionResolver = this.paymentResolver = this.discardResolver = null;
    this.selectionRequest.set(null);
    this.reactionRequest.set(null);
    this.paymentRequest.set(null);
    this.discardRequest.set(null);
    this.aiRunning = false;
    this.isAiThinking.set(false);
  }

  async startGame(settings: GameSettings, resume = false): Promise<void> {
    this.stopInteractions();
    const session = this.sessionId;
    this.settings.set(settings);
    this.winnerId.set(null);
    this.doubleArmed.set(false);
    this.logEntries.set([]);
    this.turnCount.set(0);
    this.playsLeft.set(MAX_PLAYS_PER_TURN);
    this.currentPlayerIndex.set(0);

    if (resume && this.loadSnapshot()) { this.save(); return; }

    const human = emptyPlayer(0, settings.playerName, false, 'rabbit');
    const foe = emptyPlayer(1, settings.opponentName, true, settings.opponentAvatar);
    await this.deckService.loadDefinitions();
    if (session !== this.sessionId) return;
    const deck2 = this.deckService.createShuffledDeck();
    for (let i = 0; i < INITIAL_HAND_SIZE; i++) {
      human.hand.push(deck2.pop()!);
      foe.hand.push(deck2.pop()!);
    }
    this.players.set([human, foe]);
    this.deck.set(deck2);
    this.discardPile.set([]);
    this.started.set(true);
    this.firstTurnPending = true;
    this.log(this.i18n.t('log.welcome', {
      player: settings.playerName, foe: settings.opponentName,
    }));
    await this.beginTurn(0, session);
    this.save();
  }

  // ---- Helpers d'état ----
  private log(msg: string): void {
    this.logEntries.update((e) => [...e.slice(-79), msg]);
  }

  private mutatePlayer(id: number, fn: (p: Player) => Player): void {
    this.players.update((ps) => ps.map((p) => (p.id === id ? fn(p) : p)));
  }

  private removeFromHand(playerId: number, uid: string): Card | undefined {
    const player = this.getPlayer(playerId);
    const card = player?.hand.find((c) => c.uid === uid);
    if (!card) return undefined;
    this.mutatePlayer(playerId, (p) => ({ ...p, hand: p.hand.filter((c) => c.uid !== uid) }));
    return card;
  }

  private discardCard(card: Card): void {
    this.discardPile.update((d) => [...d, card]);
  }

  private drawCards(playerId: number, n: number): Card[] {
    const remaining = [...this.deck()];
    const drawn: Card[] = [];
    for (let i = 0; i < n; i++) {
      if (remaining.length === 0) {
        const recycled = [...this.discardPile()];
        if (recycled.length === 0) break;
        for (let k = recycled.length - 1; k > 0; k--) {
          const j = Math.floor(Math.random() * (k + 1));
          [recycled[k], recycled[j]] = [recycled[j], recycled[k]];
        }
        remaining.push(...recycled);
        this.discardPile.set([]);
        this.log(this.i18n.t('log.reshuffle'));
      }
      drawn.push(remaining.pop()!);
    }
    this.deck.set(remaining);
    if (drawn.length > 0) {
      this.mutatePlayer(playerId, (p) => ({ ...p, hand: [...p.hand, ...drawn.map((c) => ({ ...c, assignedColor: undefined }))] }));
    }
    return drawn;
  }

  /** Loyer courant d'une collection (barème + maison/hôtel), 0 si absente ou vide. */
  rentFor(player: Player, color: PropertyColor): number {
    const set = player.propertySets.find((s) => s.color === color);
    if (!set || set.cards.length === 0) return 0;
    const meta = PROPERTY_SETS[color];
    const base = meta.rent[Math.min(set.cards.length, meta.rent.length) - 1];
    let total = base;
    if (set.cards.length >= meta.setSize) {
      if (set.houseCard) total += HOUSE_BONUS;
      if (set.houseCard && set.hotelCard) total += HOTEL_BONUS;
    }
    return total;
  }

  private addPropertyCard(playerId: number, card: Card): void {
    const color = effectiveColor(card);
    if (!color) return;
    this.mutatePlayer(playerId, (p) => {
      const sets = p.propertySets.map((s) =>
        s.color === color ? { ...s, cards: [...s.cards, card] } : s);
      if (!sets.some((s) => s.color === color)) sets.push({ color, cards: [card] });
      return { ...p, propertySets: sets };
    });
  }

  private removePropertyCard(playerId: number, uid: string): Card | undefined {
    const player = this.getPlayer(playerId);
    let found: Card | undefined;
    if (!player) return undefined;
    const sets = player.propertySets
      .map((s) => {
        const hit = s.cards.find((c) => c.uid === uid);
        if (hit) found = hit;
        return { ...s, cards: s.cards.filter((c) => c.uid !== uid) };
      })
      .filter((s) => s.cards.length > 0 || s.houseCard || s.hotelCard);
    if (!found) return undefined;
    this.mutatePlayer(playerId, (p) => ({ ...p, propertySets: sets }));
    return found;
  }

  private mergeSet(playerId: number, incoming: PropertySetState): void {
    this.mutatePlayer(playerId, (p) => {
      const sets = p.propertySets.map((s) => {
        if (s.color !== incoming.color) return s;
        return {
          ...s,
          cards: [...s.cards, ...incoming.cards],
          houseCard: s.houseCard ?? incoming.houseCard,
          hotelCard: s.hotelCard ?? incoming.hotelCard,
        };
      });
      if (!sets.some((s) => s.color === incoming.color)) sets.push(incoming);
      return { ...p, propertySets: sets };
    });
  }

  private consumePlay(): void {
    this.playsLeft.update((n) => Math.max(0, n - 1));
  }

  private checkWinner(): boolean {
    const w = this.players().find((p) => completedSetsCount(p) >= WIN_SETS);
    if (!w) return false;
    this.winnerId.set(w.id);
    this.sound.win();
    this.clearSave();
    this.log(this.i18n.t('log.victory', { name: w.name, sets: WIN_SETS }));
    return true;
  }

  // ---- Sauvegarde (début de tour humain, hors résolution en cours) ----
  private save(): void {
    if (!this.started() || this.winnerId() !== null || this.isBusy() || this.aiRunning) return;
    if (this.currentPlayerIndex() !== 0) return;
    const snap: GameSnapshot = {
      version: 1,
      players: JSON.parse(JSON.stringify(this.players())) as Player[],
      deck: JSON.parse(JSON.stringify(this.deck())) as Card[],
      discardPile: JSON.parse(JSON.stringify(this.discardPile())) as Card[],
      currentPlayerIndex: this.currentPlayerIndex(),
      playsLeft: this.playsLeft(),
      doubleArmed: this.doubleArmed(),
      firstTurnPending: this.firstTurnPending,
      turnCount: this.turnCount(),
      logEntries: this.logEntries(),
      settings: this.settings(),
    };
    try { localStorage.setItem(SAVE_KEY, JSON.stringify(snap)); } catch { /* stockage plein/refusé */ }
  }

  private clearSave(): void {
    try { localStorage.removeItem(SAVE_KEY); } catch { /* ignore */ }
  }

  private loadSnapshot(): boolean {
    try {
      const raw = localStorage.getItem(SAVE_KEY);
      if (!raw) return false;
      const snap = JSON.parse(raw) as GameSnapshot;
      if (snap.version !== 1 || snap.players?.length !== 2 || snap.currentPlayerIndex !== 0) return false;
      this.players.set(snap.players);
      this.deck.set(snap.deck);
      this.discardPile.set(snap.discardPile);
      this.currentPlayerIndex.set(0);
      this.playsLeft.set(snap.playsLeft);
      this.doubleArmed.set(snap.doubleArmed);
      this.firstTurnPending = snap.firstTurnPending;
      this.turnCount.set(snap.turnCount);
      this.logEntries.set(snap.logEntries ?? []);
      this.settings.set(snap.settings);
      this.started.set(true);
      this.log(this.i18n.t('log.resume'));
      return true;
    } catch {
      return false;
    }
  }

  // ---- Déroulement des tours ----
  private async beginTurn(playerIdx: number, session: number): Promise<void> {
    this.currentPlayerIndex.set(playerIdx);
    this.turnCount.update((n) => n + 1);
    if (playerIdx === 0 && this.firstTurnPending) {
      this.firstTurnPending = false;
    } else {
      const drawn = this.drawCards(playerIdx, DRAW_PER_TURN);
      const p = this.getPlayer(playerIdx);
      if (drawn.length > 0) {
        this.log(this.i18n.t('log.draw', { name: p?.name ?? '?', count: drawn.length }));
        if (playerIdx === 0) this.sound.draw();
      }
    }
    this.save();
    if (playerIdx === 1 && session === this.sessionId && !this.winnerId()) {
      void this.runAiTurn(session);
    }
  }

  private async finishTurn(actorId: number, session: number): Promise<void> {
    await this.resolveExcessDiscard(actorId, session);
    if (session !== this.sessionId || this.winnerId() !== null) return;
    this.doubleArmed.set(false);
    this.playsLeft.set(MAX_PLAYS_PER_TURN);
    await this.beginTurn(other(actorId), session);
  }

  private async resolveExcessDiscard(playerId: number, session: number): Promise<void> {
    for (;;) {
      const player = this.getPlayer(playerId);
      if (!player) return;
      const excess = player.hand.length - MAX_HAND_SIZE;
      if (excess <= 0) return;
      let ids: string[];
      if (player.isAi) {
        await delay(450);
        ids = this.ai.chooseDiscardIds(player, excess);
      } else {
        this.discardRequest.set({ playerId, count: excess });
        ids = await new Promise<string[]>((r) => { this.discardResolver = r; });
        this.discardRequest.set(null);
      }
      if (session !== this.sessionId) return;
      const current = this.getPlayer(playerId);
      if (!current || ids.length !== excess || ids.some((id) => !current.hand.some((c) => c.uid === id))) {
        if (current?.isAi) return;
        continue; // sélection invalide : on redemande
      }
      const removed = current.hand.filter((c) => ids.includes(c.uid));
      this.mutatePlayer(playerId, (p) => ({ ...p, hand: p.hand.filter((c) => !ids.includes(c.uid)) }));
      removed.forEach((c) => this.discardCard(c));
      this.log(this.i18n.t('log.discard', {
        name: current.name,
        cards: removed.map((c) => this.i18n.cardName(c)).join(', '),
        max: MAX_HAND_SIZE,
      }));
      return;
    }
  }

  /** Appelé par le bouton « Terminer le tour » du plateau. */
  endHumanTurn(): void {
    if (this.currentPlayerIndex() !== 0 || this.aiRunning || this.isBusy() || this.winnerId() !== null) return;
    const session = this.sessionId;
    void this.finishTurn(0, session);
  }

  resolveDiscard(ids: string[]): void {
    this.discardResolver?.(ids);
    this.discardResolver = null;
  }

  // ---- Résolutions interactives (modale d'action) ----
  resolveSelection(payload: SelectionPayload | null): void {
    this.selectionResolver?.(payload);
    this.selectionResolver = null;
  }

  answerReaction(play: boolean): void {
    this.reactionResolver?.(play);
    this.reactionResolver = null;
  }

  resolvePayment(ids: string[]): void {
    this.paymentResolver?.(ids);
    this.paymentResolver = null;
  }

  /** Une carte humaine est-elle jouable maintenant ? (affichage du bouton) */
  isPlayable(card: Card): boolean {
    if (this.winnerId() !== null || this.currentPlayerIndex() !== 0 || this.aiRunning) return false;
    if (this.isBusy() || this.playsLeft() <= 0 || !this.started()) return false;
    if (isJustSayNo(card)) return false;
    const me = this.humanPlayer();
    const foe = this.aiPlayer();
    if (!me || !foe) return false;
    if (card.action === 'double-rent') return !this.doubleArmed();
    if (card.action === 'house') return me.propertySets.some((s) => isSetComplete(s) && !s.houseCard);
    if (card.action === 'hotel') return me.propertySets.some((s) => isSetComplete(s) && s.houseCard && !s.hotelCard);
    if (card.action === 'deal-breaker') return foe.propertySets.some(isSetComplete);
    if (card.action === 'sly-deal') return stealableCards(foe).length > 0;
    if (card.action === 'forced-deal') return stealableCards(foe).length > 0 && stealableCards(me).length > 0;
    if (card.type === 'rent') {
      const colors = card.colors ?? [];
      return me.propertySets.some((s) => s.cards.length > 0 && (colors.length === 0 || colors.includes(s.color)));
    }
    return true;
  }

  playHumanCard(cardUid: string): void {
    if (this.currentPlayerIndex() !== 0 || this.aiRunning || this.isBusy()) return;
    void this.playCardInternal(0, cardUid);
  }

  // ---- Chaîne de réactions « Sourire du Cheshire » ----
  private async runReactionChain(
    session: number, actorId: number, targetId: number,
    kind: TargetedKind, sourceCardName: string, description: string, amount: number | null,
  ): Promise<boolean> {
    let blocked = false;
    let responder = targetId;
    for (let guard = 0; guard < 16; guard++) {
      const p = this.getPlayer(responder);
      if (!p) break;
      const jsn = p.hand.find(isJustSayNo);
      if (!jsn) break;
      let play: boolean;
      if (p.isAi) {
        await delay(850);
        if (session !== this.sessionId) return blocked;
        play = this.ai.decideReaction(kind, amount);
      } else {
        this.reactionRequest.set({ actorId, responderId: responder, kind, sourceCardName, description, amount });
        play = await new Promise<boolean>((r) => { this.reactionResolver = r; });
        this.reactionRequest.set(null);
      }
      if (session !== this.sessionId) return blocked;
      if (!play) break;
      this.removeFromHand(responder, jsn.uid);
      this.discardCard(jsn);
      blocked = !blocked;
      this.sound.block();
      this.log(this.i18n.t(blocked ? 'log.reactBlocked' : 'log.reactRestored', { name: p.name }));
      responder = other(responder);
    }
    return blocked;
  }

  // ---- Paiement sans monnaie rendue ----
  private async requestPayment(
    session: number, payerId: number, creditorId: number, amount: number, reason: string,
  ): Promise<void> {
    if (amount <= 0) return;
    const payer = this.getPlayer(payerId);
    const creditor = this.getPlayer(creditorId);
    if (!payer || !creditor) return;
    if (playerTotalAssets(payer) <= 0) {
      this.log(this.i18n.t('log.noAssets', { name: payer.name, amount }));
      return;
    }
    let ids: string[];
    if (payer.isAi) {
      await delay(650);
      if (session !== this.sessionId) return;
      ids = this.ai.choosePaymentCards(payer, amount);
    } else {
      this.paymentRequest.set({ payerId, creditorId, amount, reason });
      ids = await new Promise<string[]>((r) => { this.paymentResolver = r; });
      this.paymentRequest.set(null);
    }
    if (session !== this.sessionId) return;
    this.applyPayment(payerId, creditorId, ids, amount);
  }

  private applyPayment(payerId: number, creditorId: number, ids: string[], requested: number): void {
    const payer = this.getPlayer(payerId);
    const creditor = this.getPlayer(creditorId);
    if (!payer || !creditor) return;
    const idSet = new Set(ids);
    const paidCards: Card[] = [
      ...payer.bank.filter((c) => idSet.has(c.uid)),
      ...payer.propertySets.flatMap((s) => s.cards.filter((c) => idSet.has(c.uid))),
    ];
    if (paidCards.length === 0) return;
    this.mutatePlayer(payerId, (p) => ({
      ...p,
      bank: p.bank.filter((c) => !idSet.has(c.uid)),
      propertySets: p.propertySets
        .map((s) => ({ ...s, cards: s.cards.filter((c) => !idSet.has(c.uid)) }))
        .filter((s) => s.cards.length > 0 || s.houseCard || s.hotelCard),
    }));
    const credited = paidCards.map((c) => ({ ...c, assignedColor: undefined }));
    this.mutatePlayer(creditorId, (p) => ({ ...p, bank: [...p.bank, ...credited] }));
    const paid = paidCards.reduce((s, c) => s + c.value, 0);
    this.sound.coin();
    this.log(
      paid >= requested
        ? this.i18n.t('log.paidOver', { payer: payer.name, creditor: creditor.name, paid, amount: requested })
        : this.i18n.t('log.paidPartial', { payer: payer.name, paid, amount: requested }),
    );
    this.save();
  }

  // ---- Tour de l'IA ----
  private async runAiTurn(session: number): Promise<void> {
    if (this.aiRunning) return;
    this.aiRunning = true;
    this.isAiThinking.set(true);
    await delay(650);
    while (
      session === this.sessionId && this.currentPlayerIndex() === 1
      && !this.winnerId() && this.playsLeft() > 0
    ) {
      const me = this.getPlayer(1);
      const foe = this.getPlayer(0);
      if (!me || !foe) break;
      const plan = this.ai.planPlay(me, foe, {
        doubleArmed: this.doubleArmed(),
        playsLeft: this.playsLeft(),
        rentFor: (p, c) => this.rentFor(p, c),
      });
      if (!plan) break;
      await this.playCardInternal(1, plan.cardUid, plan.payload);
      await delay(600);
    }
    this.aiRunning = false;
    this.isAiThinking.set(false);
    if (session === this.sessionId && this.currentPlayerIndex() === 1 && !this.winnerId()) {
      await this.finishTurn(1, session);
    }
  }

  // ---- Lecture d'une carte (humain ou IA) ----
  private async playCardInternal(
    actorId: number, cardUid: string, preset?: SelectionPayload,
  ): Promise<boolean> {
    const session = this.sessionId;
    const stale = () => session !== this.sessionId;
    if (this.winnerId() !== null || this.playsLeft() <= 0) return false;
    if (this.currentPlayerIndex() !== actorId) return false;
    const actor = this.getPlayer(actorId);
    const target = this.getPlayer(other(actorId));
    if (!actor || !target) return false;
    const card = actor.hand.find((c) => c.uid === cardUid);
    if (!card) return false;
    const human = !actor.isAi;

    const select = async (
      kind: SelectionRequest['kind'], previewAmount: number | null, doubled = false,
    ): Promise<SelectionPayload | null> => {
      if (preset) return preset;
      if (!human) return {};
      this.selectionRequest.set({
        kind, actorId, targetId: target.id, sourceCard: card, previewAmount, doubled,
      });
      const res = await new Promise<SelectionPayload | null>((r) => { this.selectionResolver = r; });
      this.selectionRequest.set(null);
      return res;
    };

    const removeAndConsume = (): Card | undefined => {
      const removed = this.removeFromHand(actorId, cardUid);
      if (removed) this.consumePlay();
      return removed;
    };

    const targeted = async (
      kind: TargetedKind, description: string, amount: number | null,
      execute: () => Promise<void> | void,
    ): Promise<boolean> => {
      if (!removeAndConsume()) return false;
      this.sound.playCard();
      const blocked = await this.runReactionChain(session, actorId, target.id, kind, this.i18n.cardName(card), description, amount);
      if (stale()) return false;
      if (!blocked) await execute();
      if (stale()) return false;
      this.discardCard(card);
      this.checkWinner();
      this.save();
      return true;
    };

    // -- Réaction seulement
    if (isJustSayNo(card)) {
      this.log(this.i18n.t('log.jsnOnly'));
      return false;
    }

    // -- Potion Grandissante
    if (card.action === 'double-rent') {
      if (this.doubleArmed()) { this.log(this.i18n.t('log.doubleAlready')); return false; }
      if (!removeAndConsume()) return false;
      this.discardCard(card);
      this.doubleArmed.set(true);
      this.sound.playCard();
      this.log(this.i18n.t('log.doubleDrunk', { name: actor.name }));
      this.save();
      return true;
    }

    // -- Piochez 2 cartes
    if (card.action === 'pass-go') {
      if (!removeAndConsume()) return false;
      this.discardCard(card);
      this.drawCards(actorId, DRAW_PER_TURN);
      this.sound.playCard();
      this.log(this.i18n.t('log.passGo', { name: actor.name, card: this.i18n.cardName(card) }));
      this.save();
      return true;
    }

    // -- Argent
    if (card.type === 'money') {
      const removed = removeAndConsume();
      if (!removed) return false;
      this.mutatePlayer(actorId, (p) => ({ ...p, bank: [...p.bank, removed] }));
      this.sound.coin();
      this.log(this.i18n.t('log.money', { name: actor.name, card: this.i18n.cardName(removed), value: removed.value }));
      this.save();
      return true;
    }

    // -- Propriété classique
    if (card.type === 'property') {
      const removed = removeAndConsume();
      if (!removed) return false;
      this.addPropertyCard(actorId, removed);
      this.sound.playCard();
      this.log(this.i18n.t('log.property', {
        name: actor.name,
        card: this.i18n.cardName(removed),
        set: removed.color ? this.i18n.setLabel(removed.color) : '',
      }));
      this.checkWinner(); this.save();
      return true;
    }

    // -- Propriété sauvage : choix de la collection
    if (card.type === 'wild-property') {
      const payload = await select('wild', null);
      if (stale() || payload === null) return false;
      const color = payload.color
        ?? (actor.isAi ? this.ai.chooseWildColor(actor, card.colors ?? []) : undefined);
      if (!color) return false;
      const removed = removeAndConsume();
      if (!removed) return false;
      this.addPropertyCard(actorId, { ...removed, assignedColor: color });
      this.sound.playCard();
      this.log(this.i18n.t('log.wildPlaced', { name: actor.name, card: this.i18n.cardName(removed), set: this.i18n.setLabel(color) }));
      this.checkWinner(); this.save();
      return true;
    }

    // -- Maison / hôtel
    if (card.action === 'house' || card.action === 'hotel') {
      const isHouse = card.action === 'house';
      const eligible = actor.propertySets.filter((s) =>
        isSetComplete(s) && (isHouse ? !s.houseCard : !!s.houseCard && !s.hotelCard));
      if (eligible.length === 0) {
        this.log(this.i18n.t('log.cantPlace', { name: actor.name, card: this.i18n.cardName(card) }));
        return false;
      }
      let color = preset?.color;
      if (!color && human) {
        const payload = await select(isHouse ? 'house' : 'hotel', null);
        if (stale() || !payload?.color) return false;
        color = payload.color;
      }
      color ??= [...eligible].sort(
        (a, b) => this.rentFor(actor, b.color) - this.rentFor(actor, a.color))[0].color;
      const removed = removeAndConsume();
      if (!removed) return false;
      this.mutatePlayer(actorId, (p) => ({
        ...p,
        propertySets: p.propertySets.map((s) =>
          s.color === color ? { ...s, ...(isHouse ? { houseCard: removed } : { hotelCard: removed }) } : s),
      }));
      this.sound.playCard();
      this.log(this.i18n.t('log.buildingPlaced', { name: actor.name, card: this.i18n.cardName(removed), set: this.i18n.setLabel(color) }));
      this.save();
      return true;
    }

    // -- Loyer
    if (card.type === 'rent') {
      const owned = actor.propertySets.filter((s) => s.cards.length > 0);
      const rentColors = card.colors ?? [];
      const eligible = owned
        .filter((s) => rentColors.length === 0 || rentColors.includes(s.color))
        .map((s) => s.color);
      if (eligible.length === 0) {
        const removed = removeAndConsume();
        if (!removed) return false;
        this.discardCard(removed);
        this.log(this.i18n.t('log.rentZero', { name: actor.name }));
        this.save();
        return true;
      }
      const doubled = this.doubleArmed();
      let color = preset?.color;
      if (!color && human) {
        const payload = await select('rent', null, doubled);
        if (stale() || !payload?.color) return false;
        color = payload.color;
      }
      color ??= [...eligible].sort(
        (a, b) => this.rentFor(actor, b) - this.rentFor(actor, a))[0];
      const base = this.rentFor(actor, color);
      const amount = doubled ? base * 2 : base;
      if (doubled) this.doubleArmed.set(false);
      const label = this.i18n.setLabel(color);
      return targeted(
        'rent',
        this.i18n.t(doubled ? 'act.rentDoubled' : 'act.rent', { amount, set: label }),
        amount,
        async () => {
          this.log(this.i18n.t('log.rentClaim', { name: actor.name, amount, set: label }));
          await this.requestPayment(session, target.id, actorId, amount,
            this.i18n.t('pay.rentReason', { set: label }));
        },
      );
    }

    // -- Dette / Non-anniversaire
    if (card.action === 'debt-collector' || card.action === 'birthday') {
      const amount = card.action === 'debt-collector' ? 3 : 2;
      const kind: TargetedKind = card.action === 'debt-collector' ? 'debt-collector' : 'birthday';
      const cardLabel = this.i18n.cardName(card);
      return targeted(kind, this.i18n.t('act.due', { card: cardLabel, amount }), amount, async () => {
        this.log(this.i18n.t('log.demand', { name: actor.name, amount, card: cardLabel }));
        await this.requestPayment(session, target.id, actorId, amount, cardLabel);
      });
    }

    // -- Vol du Cheshire
    if (card.action === 'sly-deal') {
      const payload = await select('sly', null);
      if (stale() || !payload?.targetCardUid) return false;
      const targetUid = payload.targetCardUid;
      return targeted('sly-deal', this.i18n.t('act.sly'), null, () => {
        const stolen = this.removePropertyCard(target.id, targetUid);
        if (stolen) {
          this.addPropertyCard(actorId, stolen);
          this.log(this.i18n.t('log.steal', { name: actor.name, card: this.i18n.cardName(stolen), target: target.name }));
        }
      });
    }

    // -- Échange de Chapeaux
    if (card.action === 'forced-deal') {
      const payload = await select('forced', null);
      if (stale() || !payload?.targetCardUid || !payload.ownCardUid) return false;
      const { targetCardUid, ownCardUid } = payload;
      return targeted('forced-deal', this.i18n.t('act.forced'), null, () => {
        const theirs = this.removePropertyCard(target.id, targetCardUid);
        const mine = this.removePropertyCard(actorId, ownCardUid);
        if (theirs && mine) {
          this.addPropertyCard(actorId, theirs);
          this.addPropertyCard(target.id, mine);
          this.log(this.i18n.t('log.swap', {
            name: actor.name,
            mine: this.i18n.cardName(mine),
            theirs: this.i18n.cardName(theirs),
            target: target.name,
          }));
        }
      });
    }

    // -- Qu'on lui coupe la tête !
    if (card.action === 'deal-breaker') {
      let payload = preset ?? null;
      if (!payload && human) {
        payload = await select('deal-breaker', null);
        if (stale() || !payload?.color) return false;
      }
      const color = payload?.color;
      if (!color) {
        // IA sans cible désignée : meilleure collection complète adverse.
        const sets = target.propertySets.filter(isSetComplete);
        if (sets.length === 0) return false;
        return targeted('deal-breaker', this.i18n.t('act.deal', { set: this.i18n.setLabel(sets[0].color) }), null, () => this.seizeSet(actorId, target.id, sets[0].color));
      }
      return targeted('deal-breaker', this.i18n.t('act.deal', { set: this.i18n.setLabel(color) }), null, () =>
        this.seizeSet(actorId, target.id, color));
    }

    return false;
  }

  private seizeSet(actorId: number, targetId: number, color: PropertyColor): void {
    const target = this.getPlayer(targetId);
    const actor = this.getPlayer(actorId);
    if (!target || !actor) return;
    const set = target.propertySets.find((s) => s.color === color && isSetComplete(s));
    if (!set) return;
    this.mutatePlayer(targetId, (p) => ({
      ...p, propertySets: p.propertySets.filter((s) => s.color !== color),
    }));
    this.mergeSet(actorId, set);
    this.sound.playCard();
    this.log(this.i18n.t('log.seize', { name: actor.name, set: this.i18n.setLabel(color), target: target.name }));
  }
}

import { Component, computed, effect, inject, signal } from '@angular/core';
import { GameEngineService } from '../../../core/services/game-engine.service';
import { Card, PropertyColor, isJustSayNo } from '../../../core/models/card.model';
import { PROPERTY_SETS } from '../../../core/constants/game.constants';
import { bankTotal, isSetComplete, playerTotalAssets, stealableCards } from '../../../core/models/player.model';
import { CardComponent } from '../card/card.component';
import { LanguageService } from '../../../core/services/language.service';

interface PaymentCandidate {
  card: Card;
  zone: 'bank' | 'property';
  zoneLabel: string;
}

@Component({
  selector: 'app-action-modal',
  standalone: true,
  imports: [CardComponent],
  templateUrl: './action-modal.component.html',
  styleUrl: './action-modal.component.css',
})
export class ActionModalComponent {
  readonly engine = inject(GameEngineService);
  readonly i18n = inject(LanguageService);

  // ---- Sélection (vol, échange, casse, loyer, sauvage, maison/hôtel) ----
  readonly selectedColor = signal<PropertyColor | null>(null);
  readonly selectedTargetUid = signal<string | null>(null);
  readonly selectedOwnUid = signal<string | null>(null);
  readonly forcedStep = signal<'target' | 'own'>('target');

  // ---- Paiement & défausse ----
  readonly paymentSelected = signal<string[]>([]);
  readonly discardSelected = signal<string[]>([]);

  readonly me = computed(() => this.engine.humanPlayer());
  readonly foe = computed(() => this.engine.aiPlayer());

  constructor() {
    effect(() => {
      if (this.engine.selectionRequest()) {
        this.selectedColor.set(null);
        this.selectedTargetUid.set(null);
        this.selectedOwnUid.set(null);
        this.forcedStep.set('target');
      }
      if (this.engine.paymentRequest()) this.paymentSelected.set([]);
      if (this.engine.discardRequest()) this.discardSelected.set([]);
    });
  }

  meta(color: PropertyColor) {
    return PROPERTY_SETS[color];
  }

  // ---------- Options de sélection ----------
  readonly slyOptions = computed(() => {
    const foe = this.foe();
    return foe ? stealableCards(foe) : [];
  });

  readonly ownStealable = computed(() => {
    const me = this.me();
    return me ? stealableCards(me) : [];
  });

  readonly dealBreakerSets = computed(() => {
    const foe = this.foe();
    return foe ? foe.propertySets.filter(isSetComplete) : [];
  });

  readonly colorOptions = computed(() => {
    const req = this.engine.selectionRequest();
    const me = this.me();
    if (!req || !me) return [] as { color: PropertyColor; amount: number | null }[];
    let colors: PropertyColor[] = [];
    if (req.kind === 'wild') colors = req.sourceCard.colors ?? [];
    else if (req.kind === 'rent') {
      const allowed = req.sourceCard.colors ?? [];
      colors = me.propertySets
        .filter((s) => s.cards.length > 0 && (allowed.length === 0 || allowed.includes(s.color)))
        .map((s) => s.color);
    } else if (req.kind === 'deal-breaker') {
      colors = this.dealBreakerSets().map((s) => s.color);
    } else if (req.kind === 'house') {
      colors = me.propertySets.filter((s) => isSetComplete(s) && !s.houseCard).map((s) => s.color);
    } else if (req.kind === 'hotel') {
      colors = me.propertySets.filter((s) => isSetComplete(s) && s.houseCard && !s.hotelCard).map((s) => s.color);
    }
    return colors.map((color) => ({
      color,
      amount: req.kind === 'rent'
        ? this.engine.rentFor(me, color) * (req.doubled ? 2 : 1)
        : null,
    }));
  });

  setCount(color: PropertyColor): number {
    return this.me()?.propertySets.find((s) => s.color === color)?.cards.length ?? 0;
  }

  foeSetCount(color: PropertyColor): number {
    return this.foe()?.propertySets.find((s) => s.color === color)?.cards.length ?? 0;
  }

  pickColor(color: PropertyColor): void {
    this.selectedColor.set(color);
  }

  pickSly(uid: string): void {
    this.selectedTargetUid.set(uid);
  }

  confirmSelection(): void {
    const req = this.engine.selectionRequest();
    if (!req) return;
    switch (req.kind) {
      case 'sly':
        this.engine.resolveSelection({ targetCardUid: this.selectedTargetUid() ?? undefined });
        break;
      case 'forced':
        this.engine.resolveSelection({
          targetCardUid: this.selectedTargetUid() ?? undefined,
          ownCardUid: this.selectedOwnUid() ?? undefined,
        });
        break;
      default:
        this.engine.resolveSelection({ color: this.selectedColor() ?? undefined });
    }
  }

  cancelSelection(): void {
    this.engine.resolveSelection(null);
  }

  readonly selectionValid = computed(() => {
    const req = this.engine.selectionRequest();
    if (!req) return false;
    switch (req.kind) {
      case 'sly': return !!this.selectedTargetUid();
      case 'forced': return !!this.selectedTargetUid() && !!this.selectedOwnUid();
      default: return !!this.selectedColor();
    }
  });

  pickForcedTarget(uid: string): void {
    this.selectedTargetUid.set(uid);
    this.forcedStep.set('own');
  }

  // ---------- Réaction « Sourire du Cheshire » ----------
  readonly reactionJsn = computed(() => {
    const req = this.engine.reactionRequest();
    if (!req) return undefined;
    return this.engine.getPlayer(req.responderId)?.hand.find(isJustSayNo);
  });

  answerReaction(play: boolean): void {
    this.engine.answerReaction(play);
  }

  // ---------- Paiement ----------
  readonly paymentCandidates = computed<PaymentCandidate[]>(() => {
    const req = this.engine.paymentRequest();
    if (!req) return [];
    const payer = this.engine.getPlayer(req.payerId);
    if (!payer) return [];
    const bank: PaymentCandidate[] = payer.bank.map((card) => ({
      card, zone: 'bank', zoneLabel: this.i18n.lang() === 'en' ? 'Bank' : 'Banque',
    }));
    const props: PaymentCandidate[] = payer.propertySets.flatMap((s) =>
      s.cards.map((card) => ({
        card, zone: 'property' as const, zoneLabel: this.i18n.setLabel(s.color),
      })));
    return [...bank, ...props];
  });

  readonly paymentTotalAssets = computed(() => {
    const req = this.engine.paymentRequest();
    const payer = req ? this.engine.getPlayer(req.payerId) : undefined;
    return payer ? playerTotalAssets(payer) : 0;
  });

  readonly paymentBankTotal = computed(() => {
    const req = this.engine.paymentRequest();
    const payer = req ? this.engine.getPlayer(req.payerId) : undefined;
    return payer ? bankTotal(payer) : 0;
  });

  readonly paymentSelectedTotal = computed(() =>
    this.paymentCandidates()
      .filter((c) => this.paymentSelected().includes(c.card.uid))
      .reduce((s, c) => s + c.card.value, 0));

  readonly paymentValid = computed(() => {
    const req = this.engine.paymentRequest();
    if (!req) return false;
    if (this.paymentTotalAssets() < req.amount) {
      return this.paymentSelected().length === this.paymentCandidates().length;
    }
    return this.paymentSelectedTotal() >= req.amount;
  });

  /**
   * Règle « banque d'abord » : si la banque couvre la dette,
   * les propriétés ne peuvent pas servir au paiement.
   */
  propertyPaymentLocked(): boolean {
    const req = this.engine.paymentRequest();
    return !!req && this.paymentBankTotal() >= req.amount;
  }

  togglePayment(candidate: PaymentCandidate): void {
    if (candidate.zone === 'property' && this.propertyPaymentLocked()) return;
    const uid = candidate.card.uid;
    this.paymentSelected.update((ids) =>
      ids.includes(uid) ? ids.filter((x) => x !== uid) : [...ids, uid]);
  }

  confirmPayment(): void {
    if (this.paymentValid()) this.engine.resolvePayment([...this.paymentSelected()]);
  }

  // ---------- Défausse (limite de 7 cartes) ----------
  toggleDiscard(uid: string): void {
    this.discardSelected.update((ids) => {
      if (ids.includes(uid)) return ids.filter((x) => x !== uid);
      const max = this.engine.discardRequest()?.count ?? 0;
      return ids.length >= max ? ids : [...ids, uid];
    });
  }

  readonly discardValid = computed(() => {
    const req = this.engine.discardRequest();
    return !!req && this.discardSelected().length === req.count;
  });

  confirmDiscard(): void {
    if (this.discardValid()) this.engine.resolveDiscard([...this.discardSelected()]);
  }
}

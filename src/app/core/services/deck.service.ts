import { inject, Injectable, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { firstValueFrom } from 'rxjs';
import { Card, CardDeckFile, CardDefinition } from '../models/card.model';
import { DECK_TOTAL } from '../constants/game.constants';
import { LanguageService } from './language.service';

@Injectable({ providedIn: 'root' })
export class DeckService {
  private readonly http = inject(HttpClient);
  private readonly i18n = inject(LanguageService);
  private uidSeq = 0;

  readonly definitions = signal<CardDefinition[]>([]);
  readonly loading = signal(false);
  readonly loadError = signal<string | null>(null);

  async loadDefinitions(): Promise<CardDefinition[]> {
    if (this.definitions().length === DECK_TOTAL) return this.definitions();
    this.loading.set(true);
    this.loadError.set(null);
    try {
      const file = await firstValueFrom(
        this.http.get<CardDeckFile>('assets/data/cards.json'),
      );
      if (!file || file.cards.length !== DECK_TOTAL || file.total !== DECK_TOTAL) {
        throw new Error(
          this.i18n.t('deck.invalid', { count: file?.cards.length ?? 0, expected: DECK_TOTAL }),
        );
      }
      this.definitions.set(file.cards);
      return file.cards;
    } catch (e) {
      this.loadError.set(e instanceof Error ? e.message : this.i18n.t('deck.loadFailed'));
      throw e;
    } finally {
      this.loading.set(false);
    }
  }

  instanceFrom(def: CardDefinition): Card {
    this.uidSeq += 1;
    const uid =
      typeof crypto !== 'undefined' && 'randomUUID' in crypto
        ? crypto.randomUUID()
        : `inst-${this.uidSeq}`;
    return { ...def, uid };
  }

  /** Deck complet (106 instances), mélangé façon Chapelier. */
  createShuffledDeck(): Card[] {
    const deck = this.definitions().map((d) => this.instanceFrom(d));
    for (let i = deck.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [deck[i], deck[j]] = [deck[j], deck[i]];
    }
    return deck;
  }
}

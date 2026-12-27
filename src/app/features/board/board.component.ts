import { Component, computed, DestroyRef, effect, inject, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { GameEngineService } from '../../core/services/game-engine.service';
import { Card } from '../../core/models/card.model';
import { WIN_SETS } from '../../core/constants/game.constants';
import { completedSetsCount } from '../../core/models/player.model';
import { CardComponent } from '../../shared/components/card/card.component';
import { PropertySetComponent } from '../../shared/components/property-set/property-set.component';
import { PlayerBankComponent } from '../../shared/components/player-bank/player-bank.component';
import { ActionModalComponent } from '../../shared/components/action-modal/action-modal.component';
import { LangToggleComponent } from '../../shared/components/lang-toggle/lang-toggle.component';
import { LanguageService } from '../../core/services/language.service';

@Component({
  selector: 'app-board',
  standalone: true,
  imports: [CardComponent, PropertySetComponent, PlayerBankComponent, ActionModalComponent, LangToggleComponent],
  templateUrl: './board.component.html',
  styleUrl: './board.component.css',
})
export class BoardComponent implements OnInit {
  readonly engine = inject(GameEngineService);
  readonly i18n = inject(LanguageService);
  private readonly router = inject(Router);
  private readonly destroyRef = inject(DestroyRef);

  readonly me = computed(() => this.engine.humanPlayer());
  readonly foe = computed(() => this.engine.aiPlayer());
  readonly mySets = computed(() => {
    const p = this.me();
    return p ? completedSetsCount(p) : 0;
  });
  readonly foeSets = computed(() => {
    const p = this.foe();
    return p ? completedSetsCount(p) : 0;
  });
  readonly logTail = computed(() => this.engine.logEntries().slice(-40));
  readonly canEndTurn = computed(
    () => this.engine.currentPlayerIndex() === 0 && !this.engine.isBusy()
      && !this.engine.winnerId() && this.engine.started(),
  );

  private victoryTimer: ReturnType<typeof setTimeout> | null = null;

  constructor() {
    effect(() => {
      const winnerId = this.engine.winnerId();
      if (winnerId !== null && !this.victoryTimer) {
        this.victoryTimer = setTimeout(() => {
          void this.router.navigate(['/victory']);
        }, 1400);
      }
    });
    this.destroyRef.onDestroy(() => {
      if (this.victoryTimer) clearTimeout(this.victoryTimer);
      // En quittant le plateau, l'IA cesse de jouer en arrière-plan.
      this.engine.stopInteractions();
    });
  }

  ngOnInit(): void {
    if (!this.engine.started()) {
      void this.router.navigate(['/'], { replaceUrl: true });
    }
  }

  avatarEmoji(avatar: string): string {
    switch (avatar) {
      case 'hatter': return '🎩';
      case 'queen': return '👑';
      case 'rabbit': return '🐰';
      default: return '🐱';
    }
  }

  cups(done: number): number[] {
    return Array.from({ length: WIN_SETS }, (_, i) => i);
  }

  isCupFilled(done: number, i: number): boolean {
    return i < done;
  }

  onPlay(card: Card): void {
    this.engine.playHumanCard(card.uid);
    this.engine.sound.playCard();
  }

  onEndTurn(): void {
    this.engine.endHumanTurn();
  }

  async quitToHome(): Promise<void> {
    this.engine.stopInteractions();
    await this.router.navigate(['/']);
  }

  async restart(): Promise<void> {
    const settings = this.engine.settings();
    this.engine.stopInteractions();
    await this.engine.startGame(settings);
  }
}

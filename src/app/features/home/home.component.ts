import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { CardComponent } from '../../shared/components/card/card.component';
import { DeckService } from '../../core/services/deck.service';
import { GameEngineService } from '../../core/services/game-engine.service';
import { OPPONENT_PERSONAS } from '../../core/models/game.model';
import { Card } from '../../core/models/card.model';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [FormsModule, CardComponent],
  templateUrl: './home.component.html',
  styleUrl: './home.component.css',
})
export class HomeComponent implements OnInit {
  private readonly router = inject(Router);
  readonly engine = inject(GameEngineService);
  private readonly deckService = inject(DeckService);

  readonly playerName = signal('Alice');
  readonly personaIndex = signal(0);
  readonly showRules = signal(false);
  readonly starting = signal(false);
  readonly hasSave = signal(false);

  readonly personas = OPPONENT_PERSONAS;

  readonly previewCards = computed<Card[]>(() => {
    const defs = this.deckService.definitions();
    const wanted = ['double-rent-1', 'just-say-no-1', 'deal-breaker-1', 'pass-go-1'];
    return wanted
      .map((id) => defs.find((d) => d.id === id))
      .filter((d): d is NonNullable<typeof d> => !!d)
      .map((d) => this.deckService.instanceFrom(d));
  });

  ngOnInit(): void {
    this.hasSave.set(this.engine.hasSavedGame());
    void this.deckService.loadDefinitions().catch(() => undefined);
  }

  toggleRules(): void {
    this.showRules.update((v) => !v);
  }

  async start(resume = false): Promise<void> {
    if (this.starting()) return;
    this.starting.set(true);
    const persona = this.personas[this.personaIndex()];
    try {
      await this.engine.startGame(
        {
          playerName: this.playerName().trim() || 'Alice',
          opponentName: persona.name,
          opponentAvatar: persona.avatar,
        },
        resume,
      );
      await this.router.navigate(['/board']);
    } catch {
      this.hasSave.set(this.engine.hasSavedGame());
    } finally {
      this.starting.set(false);
    }
  }
}

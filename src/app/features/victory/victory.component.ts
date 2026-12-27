import { Component, computed, inject } from '@angular/core';
import { Router } from '@angular/router';
import { GameEngineService } from '../../core/services/game-engine.service';
import { LanguageService } from '../../core/services/language.service';
import { LangToggleComponent } from '../../shared/components/lang-toggle/lang-toggle.component';
import { PropertyColor } from '../../core/models/card.model';
import { completedSetsCount, isSetComplete } from '../../core/models/player.model';

@Component({
  selector: 'app-victory',
  standalone: true,
  imports: [LangToggleComponent],
  templateUrl: './victory.component.html',
  styleUrl: './victory.component.css',
})
export class VictoryComponent {
  private readonly router = inject(Router);
  readonly engine = inject(GameEngineService);
  readonly i18n = inject(LanguageService);

  readonly pieces = Array.from({ length: 28 }, (_, i) => i);

  readonly winner = computed(() => this.engine.winner());
  readonly loser = computed(() => {
    const w = this.winner();
    if (!w) return undefined;
    return this.engine.getPlayer(1 - w.id);
  });

  readonly winnerSetColors = computed<PropertyColor[]>(() => {
    const w = this.winner();
    return w ? w.propertySets.filter(isSetComplete).map((s) => s.color) : [];
  });

  readonly winnerCount = computed(() => {
    const w = this.winner();
    return w ? completedSetsCount(w) : 0;
  });

  readonly loserCount = computed(() => {
    const l = this.loser();
    return l ? completedSetsCount(l) : 0;
  });

  async replay(): Promise<void> {
    const settings = this.engine.settings();
    this.engine.stopInteractions();
    await this.engine.startGame(settings);
    await this.router.navigate(['/board']);
  }

  async home(): Promise<void> {
    this.engine.stopInteractions();
    await this.router.navigate(['/']);
  }
}

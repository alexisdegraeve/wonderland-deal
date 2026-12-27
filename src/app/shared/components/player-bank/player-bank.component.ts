import { Component, computed, inject, input } from '@angular/core';
import { Player, bankTotal } from '../../../core/models/player.model';
import { CardComponent } from '../card/card.component';
import { LanguageService } from '../../../core/services/language.service';

@Component({
  selector: 'app-player-bank',
  standalone: true,
  imports: [CardComponent],
  templateUrl: './player-bank.component.html',
  styleUrl: './player-bank.component.css',
})
export class PlayerBankComponent {
  readonly i18n = inject(LanguageService);
  readonly player = input.required<Player>();

  readonly total = computed(() => bankTotal(this.player()));
  readonly sortedBank = computed(() =>
    [...this.player().bank].sort((a, b) => b.value - a.value));
}

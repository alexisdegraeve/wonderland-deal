import { Component, computed, inject, input } from '@angular/core';
import { PropertySetState, isSetComplete } from '../../../core/models/player.model';
import { HOUSE_BONUS, HOTEL_BONUS, PROPERTY_SETS } from '../../../core/constants/game.constants';
import { CardComponent, CardSize } from '../card/card.component';
import { LanguageService } from '../../../core/services/language.service';

@Component({
  selector: 'app-property-set',
  standalone: true,
  imports: [CardComponent],
  templateUrl: './property-set.component.html',
  styleUrl: './property-set.component.css',
})
export class PropertySetComponent {
  readonly i18n = inject(LanguageService);
  readonly set = input.required<PropertySetState>();
  readonly size = input<CardSize>('small');

  readonly meta = computed(() => PROPERTY_SETS[this.set().color]);
  readonly complete = computed(() => isSetComplete(this.set()));

  readonly rentValue = computed(() => {
    const s = this.set();
    if (s.cards.length === 0) return 0;
    const m = this.meta();
    let v = m.rent[Math.min(s.cards.length, m.rent.length) - 1];
    if (this.complete()) {
      if (s.houseCard) v += HOUSE_BONUS;
      if (s.houseCard && s.hotelCard) v += HOTEL_BONUS;
    }
    return v;
  });

  readonly rentPips = computed(() => this.meta().rent.map((v, i) => ({ value: v, index: i })));
}

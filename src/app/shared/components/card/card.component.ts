import { Component, computed, inject, input, output, signal } from '@angular/core';
import { Card, PropertyColor } from '../../../core/models/card.model';
import { PROPERTY_SETS } from '../../../core/constants/game.constants';
import { LanguageService } from '../../../core/services/language.service';

export type CardSize = 'hand' | 'table' | 'small' | 'mini';

@Component({
  selector: 'app-card',
  standalone: true,
  templateUrl: './card.component.html',
  styleUrl: './card.component.css',
})
export class CardComponent {
  readonly i18n = inject(LanguageService);
  readonly card = input.required<Card>();
  readonly size = input<CardSize>('hand');
  readonly playable = input(false);
  readonly allowFlip = input(true);
  readonly selected = input(false);
  readonly disabled = input(false);
  /** Nombre de cartes déjà dans la collection (affichage des pastilles). */
  readonly setFilled = input<number>(0);

  readonly playRequest = output<Card>();
  readonly cardClick = output<Card>();

  readonly flipped = signal(false);
  readonly imgFailedSrc = signal<string | null>(null);

  /** Source de l'illustration: image explicite, sinon asset SVG par cl�� art. */
  readonly artSrc = computed(() => {
    const c = this.card();
    return c.image || `assets/art/${c.art}.svg`;
  });

  readonly imgError = computed(() => this.imgFailedSrc() === this.artSrc());

  readonly meta = computed(() => {
    const c = this.card();
    return c.color ? PROPERTY_SETS[c.color] : undefined;
  });

  readonly assignedMeta = computed(() => {
    const c = this.card();
    const color = c.type === 'wild-property' ? c.assignedColor : c.color;
    return color ? PROPERTY_SETS[color] : undefined;
  });

  readonly accent = computed(() => {
    const c = this.card();
    if (c.type === 'property' && c.color) return PROPERTY_SETS[c.color].color;
    if (c.type === 'wild-property' && c.assignedColor) return PROPERTY_SETS[c.assignedColor].color;
    switch (c.type) {
      case 'money': return '#caa232';
      case 'rent': return '#b8548f';
      case 'action': return c.action === 'just-say-no' ? '#7d5fb2' : '#3f7d9b';
      default: return '#8b5e8f';
    }
  });

  readonly typeLabel = computed(() => {
    switch (this.card().type) {
      case 'property': return this.i18n.t('type.property');
      case 'wild-property': return this.i18n.t('type.wild');
      case 'rent': return this.i18n.t('type.rent');
      case 'money': return this.i18n.t('type.money');
      case 'action': return this.i18n.t('type.action');
      default: return '';
    }
  });

  readonly setLabel = computed(() => {
    const c = this.card();
    // Lecture de la langue pour rendre le label réactif.
    void this.i18n.lang();
    if (c.type === 'property' && c.color) return this.i18n.setLabel(c.color);
    if (c.type === 'wild-property') {
      if (c.assignedColor) return this.i18n.setLabel(c.assignedColor);
      const colors = c.colors ?? [];
      return colors.length > 3
        ? this.i18n.t('set.all')
        : colors.map((x) => this.i18n.setLabel(x)).join(' / ');
    }
    if (c.type === 'rent') {
      const colors = c.colors ?? [];
      return colors.length === 0
        ? this.i18n.t('set.any')
        : colors.map((x) => this.i18n.setLabel(x)).join(' / ');
    }
    return '';
  });

  readonly setDots = computed(() => {
    const m = this.assignedMeta();
    return m ? Array.from({ length: m.setSize }, (_, i) => i) : [];
  });

  onBodyClick(): void {
    if (this.allowFlip()) this.flipped.update((v) => !v);
    this.cardClick.emit(this.card());
  }

  onArtError(): void {
    this.imgFailedSrc.set(this.artSrc());
  }

  onPlay(event: Event): void {
    event.stopPropagation();
    if (this.playable()) this.playRequest.emit(this.card());
  }

  colorLabel(color: PropertyColor): string {
    return this.i18n.setLabel(color);
  }
}

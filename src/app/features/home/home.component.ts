import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { CardComponent } from '../../shared/components/card/card.component';
import { LangToggleComponent } from '../../shared/components/lang-toggle/lang-toggle.component';
import { DeckService } from '../../core/services/deck.service';
import { GameEngineService } from '../../core/services/game-engine.service';
import { LanguageService } from '../../core/services/language.service';
import { OPPONENT_PERSONAS, OpponentPersona } from '../../core/models/game.model';
import { Card } from '../../core/models/card.model';

interface CastRow { classic: string; wonder: string; star: string }

const CAST_FR: CastRow[] = [
  { classic: 'Deal Breaker', wonder: '« Qu\'on lui coupe la tête ! »', star: 'La Reine de Cœur' },
  { classic: 'Just Say No', wonder: '« Sourire du Cheshire »', star: 'Le Chat du Cheshire' },
  { classic: 'Forced Deal', wonder: '« Échange de Chapeaux »', star: 'Chapelier & Lièvre' },
  { classic: 'Sly Deal', wonder: '« Vol du Chat du Cheshire »', star: 'Le Chat du Cheshire' },
  { classic: 'Pass Go', wonder: '« Piochez 2 Cartes »', star: 'Le Lapin Blanc' },
  { classic: "It's My Birthday", wonder: '« Un Non-Anniversaire ! »', star: 'Le Loir' },
  { classic: 'Double The Rent', wonder: '« Potion Grandissante »', star: 'Alice' },
  { classic: 'House / Hotel', wonder: '« Maison de Thé » / « Hôtel du Chapelier »', star: 'Le Chapelier Fou' },
];

const CAST_EN: CastRow[] = [
  { classic: 'Deal Breaker', wonder: '"Off with Their Head!"', star: 'Queen of Hearts' },
  { classic: 'Just Say No', wonder: '"Cheshire Smile"', star: 'Cheshire Cat' },
  { classic: 'Forced Deal', wonder: '"Hat Swap"', star: 'Hatter & Hare' },
  { classic: 'Sly Deal', wonder: '"Cheshire Cat\'s Snatch"', star: 'Cheshire Cat' },
  { classic: 'Pass Go', wonder: '"Draw 2 Cards"', star: 'White Rabbit' },
  { classic: "It's My Birthday", wonder: '"An Unbirthday!"', star: 'Dormouse' },
  { classic: 'Double The Rent', wonder: '"Growing Potion"', star: 'Alice' },
  { classic: 'House / Hotel', wonder: '"Tea House" / "Hatter\'s Hotel"', star: 'Mad Hatter' },
];

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [FormsModule, CardComponent, LangToggleComponent],
  templateUrl: './home.component.html',
  styleUrl: './home.component.css',
})
export class HomeComponent implements OnInit {
  private readonly router = inject(Router);
  readonly engine = inject(GameEngineService);
  readonly i18n = inject(LanguageService);
  private readonly deckService = inject(DeckService);

  readonly castRows = computed<CastRow[]>(() =>
    this.i18n.lang() === 'en' ? CAST_EN : CAST_FR);
  readonly ruleNumbers = [1, 2, 3, 4, 5, 6, 7];

  personaName(persona: OpponentPersona): string {
    return this.i18n.lang() === 'en' ? persona.nameEn : persona.name;
  }

  personaTrait(persona: OpponentPersona): string {
    return this.i18n.lang() === 'en' ? persona.traitEn : persona.trait;
  }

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
          opponentName: this.personaName(persona),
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

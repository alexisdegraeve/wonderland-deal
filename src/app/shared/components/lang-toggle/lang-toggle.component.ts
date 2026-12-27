import { Component, inject } from '@angular/core';
import { LanguageService } from '../../../core/services/language.service';

@Component({
  selector: 'app-lang-toggle',
  standalone: true,
  templateUrl: './lang-toggle.component.html',
  styleUrl: './lang-toggle.component.css',
})
export class LangToggleComponent {
  readonly i18n = inject(LanguageService);
}

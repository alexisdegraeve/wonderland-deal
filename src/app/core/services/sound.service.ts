import { Injectable, signal } from '@angular/core';

/** Petits sons générés en WebAudio (aucun asset audio). */
@Injectable({ providedIn: 'root' })
export class SoundService {
  readonly enabled = signal(true);
  private ctx: AudioContext | null = null;

  toggle(): void {
    this.enabled.update((v) => !v);
  }

  private tone(freq: number, dur = 0.12, type: OscillatorType = 'sine', gain = 0.05, when = 0): void {
    if (!this.enabled()) return;
    try {
      this.ctx ??= new AudioContext();
      const t = this.ctx.currentTime + when;
      const osc = this.ctx.createOscillator();
      const g = this.ctx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, t);
      g.gain.setValueAtTime(gain, t);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      osc.connect(g).connect(this.ctx.destination);
      osc.start(t);
      osc.stop(t + dur);
    } catch {
      /* audio indisponible : le jeu continue en silence */
    }
  }

  flip(): void { this.tone(520, 0.08, 'triangle', 0.04); }
  playCard(): void { this.tone(340, 0.09, 'triangle', 0.05); this.tone(510, 0.1, 'triangle', 0.04, 0.07); }
  coin(): void { this.tone(880, 0.09, 'square', 0.03); this.tone(1320, 0.14, 'square', 0.03, 0.08); }
  block(): void { this.tone(180, 0.22, 'sawtooth', 0.045); }
  draw(): void { this.tone(440, 0.07, 'triangle', 0.035); }
  win(): void { [523, 659, 784, 1046].forEach((f, i) => this.tone(f, 0.22, 'triangle', 0.05, i * 0.14)); }
}

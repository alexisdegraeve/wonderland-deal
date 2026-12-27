import { Card, PropertyColor } from './card.model';
import { Player } from './player.model';

export type TargetedKind =
  | 'sly-deal' | 'forced-deal' | 'deal-breaker' | 'rent'
  | 'debt-collector' | 'birthday';

export type SelectionKind =
  | 'sly' | 'forced' | 'deal-breaker' | 'rent' | 'wild' | 'house' | 'hotel';

export interface SelectionRequest {
  kind: SelectionKind;
  actorId: number;
  targetId: number;
  sourceCard: Card;
  /** Montant prévisible pour un loyer (avant « Sourire »), null sinon. */
  previewAmount: number | null;
  doubled: boolean;
}

export interface SelectionPayload {
  /** Carte adverse choisie (sly / forced). */
  targetCardUid?: string;
  /** Une de tes cartes (forced). */
  ownCardUid?: string;
  /** Couleur de set choisie (deal-breaker / rent / wild / house / hotel). */
  color?: PropertyColor;
}

export interface ReactionRequest {
  actorId: number;
  responderId: number;
  kind: TargetedKind;
  sourceCardName: string;
  description: string;
  amount: number | null;
}

export interface PaymentRequest {
  payerId: number;
  creditorId: number;
  amount: number;
  reason: string;
}

export interface DiscardRequest {
  playerId: number;
  count: number;
}

export interface GameSettings {
  playerName: string;
  opponentName: string;
  opponentAvatar: Player['avatar'];
}

export interface GameSnapshot {
  version: 1;
  players: Player[];
  deck: Card[];
  discardPile: Card[];
  currentPlayerIndex: number;
  playsLeft: number;
  doubleArmed: boolean;
  firstTurnPending: boolean;
  turnCount: number;
  logEntries: string[];
  settings: GameSettings;
}

export interface OpponentPersona {
  name: string;
  nameEn: string;
  avatar: Player['avatar'];
  trait: string;
  traitEn: string;
}

export const OPPONENT_PERSONAS: OpponentPersona[] = [
  { name: 'Chat du Cheshire', nameEn: 'Cheshire Cat', avatar: 'cheshire', trait: 'Sourit beaucoup. Annule souvent tes sales coups.', traitEn: 'Smiles a lot. Often cancels your nasty tricks.' },
  { name: 'Chapelier Fou', nameEn: 'Mad Hatter', avatar: 'hatter', trait: 'Agité, adore les échanges de chapeaux.', traitEn: 'Restless, loves swapping hats.' },
  { name: 'Reine de Cœur', nameEn: 'Queen of Hearts', avatar: 'queen', trait: 'Réclame des loyer élevés. Gare à ses décrets.', traitEn: 'Demands steep rents. Beware her decrees.' },
  { name: 'Lapin Blanc', nameEn: 'White Rabbit', avatar: 'rabbit', trait: 'Toujours pressé, pioche sans relâche.', traitEn: 'Always in a hurry, draws cards relentlessly.' },
];

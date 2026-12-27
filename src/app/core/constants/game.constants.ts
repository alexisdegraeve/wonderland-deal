import { PropertyColor } from '../models/card.model';

export const MAX_HAND_SIZE = 7;
export const MAX_PLAYS_PER_TURN = 3;
export const WIN_SETS = 3;
export const INITIAL_HAND_SIZE = 5;
export const DRAW_PER_TURN = 2;
export const DECK_TOTAL = 106;
export const SAVE_KEY = 'wonderland-deal-save-v1';
export const HOUSE_BONUS = 3;
export const HOTEL_BONUS = 4;

export interface PropertySetMeta {
  label: string;
  setSize: number;
  rent: number[];
  color: string;
  dark: string;
}

/** Barème officiel des loyers (Monopoly Deal), réhabillé en lieux de Wonderland. */
export const PROPERTY_SETS: Record<PropertyColor, PropertySetMeta> = {
  brown: { label: 'Prés du Lapin Blanc', setSize: 2, rent: [1, 2], color: '#8b5e8f', dark: '#5f3d63' },
  'light-blue': { label: 'Rives du Lac des Larmes', setSize: 3, rent: [1, 2, 3], color: '#7ec8e3', dark: '#3d7ea6' },
  pink: { label: 'Rosiers de la Reine', setSize: 3, rent: [1, 2, 4], color: '#f2a7c3', dark: '#c45b8a' },
  orange: { label: 'Table du Thé Fou', setSize: 3, rent: [1, 3, 5], color: '#f7a95c', dark: '#c96a1e' },
  red: { label: 'Cour de la Reine de Cœur', setSize: 3, rent: [2, 3, 6], color: '#e34a4a', dark: '#9e2323' },
  yellow: { label: 'Champs de Croquet', setSize: 3, rent: [2, 4, 6], color: '#f4cf5a', dark: '#b98f1d' },
  green: { label: 'Bois de la Chenille', setSize: 3, rent: [2, 4, 7], color: '#62b86b', dark: '#357a3d' },
  'dark-blue': { label: 'Tours du Château', setSize: 2, rent: [3, 8], color: '#3b5bbf', dark: '#22377d' },
  railroad: { label: 'Voies du Train Curieux', setSize: 4, rent: [1, 2, 3, 4], color: '#4a4a55', dark: '#222228' },
  utility: { label: 'Ateliers Curieux', setSize: 2, rent: [1, 2], color: '#5ec9bd', dark: '#2c7d74' },
};

export const PROPERTY_COLORS = Object.keys(PROPERTY_SETS) as PropertyColor[];

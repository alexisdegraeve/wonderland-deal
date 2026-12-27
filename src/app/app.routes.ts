import { Routes } from '@angular/router';
import { HomeComponent } from './features/home/home.component';
import { BoardComponent } from './features/board/board.component';
import { VictoryComponent } from './features/victory/victory.component';

export const routes: Routes = [
  { path: '', component: HomeComponent },
  { path: 'board', component: BoardComponent },
  { path: 'victory', component: VictoryComponent },
  { path: '**', redirectTo: '' },
];

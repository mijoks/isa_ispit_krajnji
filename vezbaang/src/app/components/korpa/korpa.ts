import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { KorpaService } from '../../services/korpa';

@Component({
  selector: 'app-korpa',
  standalone: true,
  imports: [CommonModule, RouterModule], 
  templateUrl: './korpa.html',
  styleUrls: ['./korpa.css']
})
export class KorpaComponent {
  public korpaService = inject(KorpaService);
  obavestenje: string = '';

  get stavke() {
    return this.korpaService.getStavke();
  }

  get ukupnaSuma(): number {
  const sirovaSuma = this.stavke.reduce((sum, s) => sum + ((s.buyPrice || 0) * s.quantityOrdered), 0);
    return Number(sirovaSuma.toFixed(2));
}

  naruciSve() {
    if (this.stavke.length === 0) return;

    this.korpaService.posaljiNarudzbinu().subscribe({
      next: (odgovor: any) => {
        this.obavestenje = `Uspesno! Kreirana je narudzbina broj: ${odgovor.orderNumber}`;
        this.korpaService.isprazniKorpu();
      },
      error: (greska: any) => {
        alert(greska.error?.detail || 'Doslo je do greske. Proverite da li ste ulogovani.');
      }
    });
  }
}
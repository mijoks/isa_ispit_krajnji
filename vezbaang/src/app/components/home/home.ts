import { Component, inject, ChangeDetectorRef } from '@angular/core';
import { Auth } from '../../services/auth'; 
import { Router, RouterModule } from '@angular/router';
import { CommonModule } from '@angular/common';
import { KorpaService } from '../../services/korpa'; 

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './home.html',
  styleUrls: ['./home.css']
})
export class Home {
  private auth = inject(Auth);
  private router = inject(Router);
  public cdr = inject(ChangeDetectorRef);
  public korpaService = inject(KorpaService);

  products: any[] = [];

  constructor() {}

  ngOnInit(){
    this.loadProducts();
  }

  loadProducts(){
    this.auth.getProducts().subscribe({
      next: (data) => {
        this.products = data;
        console.log('Proizvodi uspesno ucitani:', this.products);
        this.cdr.detectChanges();
      },
      error: (err) => {
        console.error('Greška pri ucitavanju proizvoda:', err);
      }
    });
  }

  onLogout() {
    this.auth.logout();
    this.router.navigate(['/login']);
  }
}
import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface OrderItemCreate {
  productCode: string;
  quantityOrdered: number;
  productName?: string;
  buyPrice?: number;
}

@Injectable({
  providedIn: 'root'
})
export class KorpaService {
  private stavkeUKorpi: OrderItemCreate[] = [];
  private apiUrl = 'http://localhost:8000/napravi-narudzbinu'; 

  constructor(private http: HttpClient) {}

  dodajUKorpu(proizvod: any) {
    const postojecaStavka = this.stavkeUKorpi.find(s => s.productCode === proizvod.productCode);
    
    if (postojecaStavka) {
      postojecaStavka.quantityOrdered += 1;
    } else {
      this.stavkeUKorpi.push({
        productCode: proizvod.productCode,
        productName: proizvod.productName,
        buyPrice: proizvod.buyPrice,
        quantityOrdered: 1
      });
    }
    console.log('Trenutno u korpi:', this.stavkeUKorpi);
  }

  getStavke() {
    return this.stavkeUKorpi;
  }

  izbaciIzKorpe(index: number) {
    this.stavkeUKorpi.splice(index, 1);
  }

  isprazniKorpu() {
    this.stavkeUKorpi = [];
  }

  posaljiNarudzbinu(): Observable<any> {
    const body = {
      customerNumber: 0, 
      items: this.stavkeUKorpi.map(s => ({
        productCode: s.productCode,
        quantityOrdered: s.quantityOrdered
      }))
    };

    const token = localStorage.getItem('access_token');
    const headers = new HttpHeaders({
      'Authorization': `Bearer ${token}`
    });

    return this.http.post(this.apiUrl, body, { headers });
  }
}
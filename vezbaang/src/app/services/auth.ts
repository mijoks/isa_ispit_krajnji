import { Injectable } from '@angular/core';
import { Observable, tap } from 'rxjs';
import { HttpClient, HttpHeaders, HttpParams } from '@angular/common/http';

@Injectable({
  providedIn: 'root',
})
export class Auth {

  private apiUrl = 'http://127.0.0.1:8000'; 

  constructor(private http: HttpClient) { }

  register(userData: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/register`, userData);
  }

  login(userData: any) {
  const bodyReq = new HttpParams()
    .set('username', userData.username)
    .set('password', userData.password);

  const header = new HttpHeaders({
    'Content-Type': 'application/x-www-form-urlencoded'
  });

  
  return this.http.post(`${this.apiUrl}/login`, bodyReq, { headers: header });
}


  isLoggedIn(): boolean {
    return !!localStorage.getItem('access_token');
  }


  logout(): void {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  }
  getProducts(): Observable<any[]> {
  return this.http.get<any[]>(`${this.apiUrl}/proizvodi`);
}
  

}
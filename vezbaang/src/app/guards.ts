import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { Auth } from './services/auth'; 

export const authGuard: CanActivateFn = (route, state) => {
  const authService = inject(Auth);
  const router = inject(Router);

  // Proveravamo da li u localStorage postoji access_token
  if (authService.isLoggedIn()) {
    return true; // Ulogovan je, pusti ga na home page
  } else {
    router.navigate(['/login']); // Nije ulogovan, vrati ga na login formu
    return false;
  }
};
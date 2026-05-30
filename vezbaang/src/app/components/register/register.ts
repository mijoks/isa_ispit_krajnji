import { Component, inject } from '@angular/core';
import { Router } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Auth } from '../../services/auth';

@Component({
  selector: 'app-register',
  imports: [CommonModule, FormsModule],
  templateUrl: './register.html',
  styleUrl: './register.css',
})
export class Register {
  private auth = inject(Auth);
  private router = inject(Router);

  registerData = {
    username: '',
    password: '',
    confirm_password: ''
  };
  errorMessage = '';
  successMessage = '';

  onRegister() {
    if (!this.registerData.username || !this.registerData.password) {
      this.errorMessage = 'Sva polja su obavezna!';
      return;
    }
    if (this.registerData.password !== this.registerData.confirm_password) {
      this.errorMessage = 'Lozinke se ne poklapaju!';
      return;
    }

    this.auth.register(this.registerData).subscribe({
      next: (res: any) => {
        this.successMessage = 'Uspesno ste se registrovali! Preusmeravanje na login...';
        this.errorMessage = '';
        setTimeout(() => {
          this.router.navigate(['/login']);
        }, 2000);
      },
      error: (err: any) => {
        this.successMessage = '';
        this.errorMessage = err.error?.detail || 'Greška prilikom registracije.';
      }
    });
  }
  goToLogin() {
    this.router.navigate(['/login']);
  }


}

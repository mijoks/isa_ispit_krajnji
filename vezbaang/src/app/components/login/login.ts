import { Component } from '@angular/core';
import { Auth } from '../../services/auth';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common'; 

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [FormsModule, CommonModule], 
  templateUrl: './login.html', 
  styleUrl: './login.css',    
})
export class Login {

  loginData = { username: '', password: '' };
  errorMessage: string = '';


  constructor(private auth: Auth, private router: Router) {}


  onLogin() {
    this.auth.login(this.loginData).subscribe({
      next: (res: any) => {
  console.log('Uspesan login! Tokeni sacuvani.');
  
  localStorage.setItem('access_token', res.access_token);
  localStorage.setItem('refresh_token', res.refresh_token);
  
  
  this.router.navigate(['/home']); 

},
      error: (err:any) => {
       
        this.errorMessage = err.error?.detail || 'Pogresni podaci ili server nije pokrenut.';
      }
    });
  }
  goToRegister() {
  this.router.navigate(['/register']);
}
}



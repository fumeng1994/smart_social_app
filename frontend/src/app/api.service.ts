import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private API_URL = 'http://127.0.0.1:5000';
  // private API_URL = 'https://803e8fca0247.ngrok-free.app';


  constructor(private http: HttpClient) { }

  scoreText(text: string): Observable<any> {
    const payload = { text: text };
    return this.http.post(`${this.API_URL}/score/text`, payload, {
      headers: { 'Content-Type': 'application/json' }
    });
  }

  scoreImageLegacy(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post(`${this.API_URL}/score/image`, formData);
  }


  scoreImage(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('image', file, file.name);
    return this.http.post(`${this.API_URL}/score/image`, formData);
  }


}
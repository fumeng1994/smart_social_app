import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private API_URL = 'http://127.0.0.1:5000';
  // private API_URL = 'https://221ade4b478e.ngrok-free.app';


  constructor(private http: HttpClient) { }

  predictCifar10(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post(`${this.API_URL}/predict/cifar10`, formData);
  }

  extract(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post(`${this.API_URL}/extract`, formData);
  }

  sentiment(text: string): Observable<any> {
    const payload = { text: text };  // create a JSON object
    return this.http.post(`${this.API_URL}/sentiment`, payload, {
      headers: { 'Content-Type': 'application/json' } // tell backend it's JSON
    });
  }

  predictFact(text: string): Observable<any> {
    const payload = { text: text };  // create a JSON object
    return this.http.post(`${this.API_URL}/predict/fact`, payload, {
      headers: { 'Content-Type': 'application/json' } // tell backend it's JSON
    });
  }

  phraseMatch(text: string): Observable<any> {
    const payload = { text: text };  // create a JSON object
    return this.http.post(`${this.API_URL}/phrase/match`, payload, {
      headers: { 'Content-Type': 'application/json' } // tell backend it's JSON
    });
  }

  scoreText(text: string): Observable<any> {
    const payload = { text: text };  // create a JSON object
    return this.http.post(`${this.API_URL}/score/text`, payload, {
      headers: { 'Content-Type': 'application/json' } // tell backend it's JSON
    });
  }


}
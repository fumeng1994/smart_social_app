import { Component } from '@angular/core';
import { ApiService } from './api.service';



// Define the score type
export interface SentimentScore {
  compound: number;
  neg: number;
  neu: number;
  pos: number;
}

// Define the full response type
export interface SentimentResponse {
  score: SentimentScore;
  lexicon_score: SentimentScore;
  // text: string;
  remark: string;
}

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.scss']
})
export class AppComponent {
  loading: boolean = false;
  prediction: any = null;
  extracted: any = null;
  sentiment: SentimentResponse | undefined;
  previewUrl: string | ArrayBuffer | null = null;
  file: File | null = null;
  facts: any = null;
  phraseMatch: any = null;
  scoreText: any = null;
  totalScore: any = null;
  error: any = null;


  activeTab: 'text' | 'image' = 'text';

  constructor(private api: ApiService) { }

  onFileSelected(event: any) {
    const file: File = event.target.files[0];
    if (file) {
      this.file = file
      const reader = new FileReader();
      reader.onload = e => this.previewUrl = reader.result;
      reader.readAsDataURL(file);
    }
  }

  userText: string = ''; // bind input value here

  analyse() {
    this.error = null;
    this.totalScore = null;
    this.facts = null;
    this.sentiment = undefined;
    this.phraseMatch = null;
    if (this.userText) {
      this.loading = true;
      this.api.scoreText(this.userText).subscribe({
        next: response => {
          this.onResponse(response);
        }, error: (error) => {
          this.onError(error);
        }
      });
    }

    if (this.file) {
      this.loading = true;
      this.api.scoreImage(this.file).subscribe({
        next: response => {
          this.onResponse(response);
        }, error: (error) => {
          this.onError(error);
        }
      });
    }
  }

  onResponse(response: any) {
    const { fact_check, sentiment_score, phrase_matching, total_score, text } = response;
    this.facts = fact_check;
    this.sentiment = sentiment_score;
    this.phraseMatch = phrase_matching;
    this.totalScore = total_score;
    this.extracted = text
    console.log(response)
    this.loading = false;
  }

  onError(error: any) {
    console.error(error);
    this.error = error;
    this.loading = false;
  }

}
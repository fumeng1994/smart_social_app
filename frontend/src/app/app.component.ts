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
    // console.log(this.userText);

    this.error = null;
    this.totalScore = null;
    this.facts = null;
    this.sentiment = undefined;
    this.phraseMatch = null;

    if (this.userText) {
      this.loading = true;
      this.api.scoreText(this.userText).subscribe({
        next: response => {
          const { fact_check, sentiment_score, phrase_matching, total_score } = response;
          this.facts = fact_check;
          this.sentiment = sentiment_score;
          this.phraseMatch = phrase_matching;
          this.totalScore = total_score;
          console.log(response)
          this.loading = false;
        }, error: (error) => {
          console.error(error);
          this.error = error;
          // if (error.status === 0) {
          //   this.error = error;
          //   console.log(this.errorMessage);
          // } else {
          //   // For all other errors (404, 500, etc.), use the server's message
          //   this.error = error.error?.message || error.message;
          //   console.log(this.errorMessage);
          // }
          this.loading = false;
        }
      });
    }
  }

}
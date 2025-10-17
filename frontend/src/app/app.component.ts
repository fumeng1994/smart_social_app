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
    console.log(this.userText);

    if (this.userText) {
      this.api.sentiment(this.userText).subscribe(response => {
        const { text, ...rest } = response;
        this.sentiment = rest;
        console.log(this.sentiment)
      });
      this.api.predictFact(this.userText).subscribe(response => {
        const { statement, ...rest } = response;
        this.facts = rest;
        console.log(this.facts)
      });
      this.loading = true;
      this.api.phraseMatch(this.userText).subscribe(response => {
        const { statement, ...rest } = response;
        this.phraseMatch = rest;
        console.log(this.phraseMatch)
        this.loading = false;
      });
    }
    if (this.file) {
      this.api.predictCifar10(this.file).subscribe(response => {
        this.prediction = response;
      });
      this.api.extract(this.file).subscribe(response => {
        this.extracted = response;
      });
    }
  }

}

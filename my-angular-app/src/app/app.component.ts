import { Component, OnInit } from '@angular/core';
import { DataService, DataItem } from './services/data-service-e849403a27';

@Component({
  selector: 'app-root',
  template: `
    <h1>Data from API</h1>
    <ul>
      <li *ngFor="let item of dataItems">
        <h2>{{ item.title }}</h2>
        <p>{{ item.body }}</p>
      </li>
    </ul>
  `,
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  dataItems: DataItem[] = [];

  constructor(private dataService: DataService) { }

  ngOnInit(): void {
    this.dataService.getData().subscribe(
      (data) => {
        this.dataItems = data.slice(0, 5); // Get first 5 items
      },
      (error) => {
        console.error('Error fetching data:', error);
      }
    );
  }
}
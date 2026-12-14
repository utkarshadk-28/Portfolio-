# CineRules — Rule-Based Movie Recommendation & Booking

CineRules is an educational movie recommender that uses explicit IF–THEN rules and forward chaining to rank movies from a small sample catalogue. It asks about age, mood, genre, language, group, preferred show time, budget, and duration.

## Features
- Filters movies using age-certificate and ticket-budget constraints.
- Scores and ranks eligible movies against user preferences.
- Explains recommendations by listing the rules that fired.
- Includes a rule-base view in the browser interface.
- Demonstrates show selection, seat validation, price calculation, and simulated booking confirmation.

## Project files
- `index.html` — self-contained browser interface (HTML, CSS, JavaScript).
- `movie_recommender.py` — Python command-line implementation.

## Run locally
### Browser version
Open `index.html` in a modern browser.

### Python version
Install Python 3, open a terminal in this folder, and run:

```bash
python movie_recommender.py
```

## Important scope note
This is a college-project prototype. Movie details, ratings, prices, and showtimes are sample data. Seat availability and bookings are simulated locally; there is no live cinema inventory, payment gateway, or real ticket purchase.

## AI concepts demonstrated
Knowledge representation, production rules, forward chaining, filtering, scoring, ranking, and explainable recommendations.

## Author
Utkarsha Doke

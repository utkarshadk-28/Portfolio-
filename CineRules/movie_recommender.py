"""CineRules - Rule-Based Movie Recommendation and Booking System.
Run with: python movie_recommender.py
"""
import random
from datetime import datetime

MOVIES = [
    {"id": 1, "title": "Laughter Express", "genres": ["Comedy"], "lang": "Hindi", "cert": "U", "dur": 132, "price": 180, "rating": 4.3, "shows": ["10:30", "13:15", "19:00"]},
    {"id": 2, "title": "Thunder Strike", "genres": ["Action", "Thriller"], "lang": "Hindi", "cert": "UA", "dur": 158, "price": 260, "rating": 4.1, "shows": ["12:00", "16:45", "21:30"]},
    {"id": 3, "title": "Monsoon Letters", "genres": ["Romance", "Drama"], "lang": "Marathi", "cert": "U", "dur": 124, "price": 150, "rating": 4.5, "shows": ["11:00", "15:30", "19:30"]},
    {"id": 4, "title": "Little Dino Adventure", "genres": ["Animation", "Comedy"], "lang": "English", "cert": "U", "dur": 98, "price": 200, "rating": 4.2, "shows": ["09:45", "12:30", "16:00"]},
    {"id": 5, "title": "Midnight Corridor", "genres": ["Horror", "Thriller"], "lang": "English", "cert": "A", "dur": 112, "price": 280, "rating": 3.9, "shows": ["18:30", "21:45", "23:30"]},
    {"id": 6, "title": "The Last Train Home", "genres": ["Drama"], "lang": "Hindi", "cert": "UA", "dur": 146, "price": 220, "rating": 4.6, "shows": ["13:00", "17:15", "20:45"]},
    {"id": 7, "title": "Pune Pulse", "genres": ["Comedy", "Drama"], "lang": "Marathi", "cert": "UA", "dur": 128, "price": 140, "rating": 4.0, "shows": ["10:00", "14:00", "18:00", "21:00"]},
    {"id": 8, "title": "Skyfire Squad", "genres": ["Action"], "lang": "English", "cert": "UA", "dur": 171, "price": 320, "rating": 4.4, "shows": ["11:30", "15:45", "20:00"]},
    {"id": 9, "title": "Two Cups of Chai", "genres": ["Romance", "Comedy"], "lang": "Hindi", "cert": "U", "dur": 118, "price": 190, "rating": 4.2, "shows": ["12:15", "16:30", "19:45"]},
    {"id": 10, "title": "Dark Harvest", "genres": ["Horror"], "lang": "Hindi", "cert": "A", "dur": 104, "price": 210, "rating": 3.7, "shows": ["19:15", "22:00", "23:45"]},
    {"id": 11, "title": "Whisker Wonders", "genres": ["Animation"], "lang": "English", "cert": "U", "dur": 90, "price": 170, "rating": 4.0, "shows": ["09:30", "11:45", "14:30"]},
    {"id": 12, "title": "Code Red Protocol", "genres": ["Thriller", "Action"], "lang": "English", "cert": "UA", "dur": 138, "price": 270, "rating": 4.3, "shows": ["13:30", "18:15", "22:15"]},
]
MOOD_GENRES = {"happy": ["Comedy", "Animation"], "sad": ["Drama", "Comedy"], "excited": ["Action", "Thriller"], "relaxed": ["Romance", "Comedy", "Animation"], "romantic": ["Romance"]}
TAKEN = {}

def slot_of(show):
    hour = int(show.split(":")[0])
    return "morning" if hour < 12 else "afternoon" if hour < 16 else "evening" if hour < 21 else "night"

def fmt(show):
    hour, minute = map(int, show.split(":"))
    return f"{hour % 12 or 12}:{minute:02d} {'AM' if hour < 12 else 'PM'}"

def ask_choice(prompt, options, default):
    while True:
        value = input(f"{prompt} {options} [default {default}]: ").strip().lower() or default
        if value in options:
            return value
        print("Please choose one of the listed options.")

def ask_int(prompt, default, low, high):
    while True:
        value = input(f"{prompt} [default {default}]: ").strip()
        if not value:
            return default
        if value.isdigit() and low <= int(value) <= high:
            return int(value)
        print(f"Enter a number between {low} and {high}.")

def get_user():
    print("\n--- Tell us about your plan ---")
    return {
        "age": ask_int("Your age", 21, 5, 100),
        "mood": ask_choice("Mood", list(MOOD_GENRES), "happy"),
        "genre": ask_choice("Favourite genre", ["any", "comedy", "action", "drama", "romance", "thriller", "animation", "horror"], "any"),
        "lang": ask_choice("Language", ["any", "hindi", "marathi", "english"], "any"),
        "group": ask_choice("Going with", ["friends", "family", "partner", "alone"], "friends"),
        "slot": ask_choice("Preferred time", ["any", "morning", "afternoon", "evening", "night"], "any"),
        "budget": ask_int("Maximum ticket price (Rs)", 250, 50, 1000),
        "dur": ask_int("Maximum movie length (minutes)", 150, 60, 240),
    }

def infer(user):
    allowed, blocked = [], []
    for movie in MOVIES:
        score, reasons, block_reason = 0, [], None
        def award(points, rule, reason):
            nonlocal score
            score += points
            reasons.append(f"{rule} ({points:+d}): {reason}")
        if user["age"] < 18 and movie["cert"] == "A":
            block_reason = "A-rated and user is under 18"
        elif movie["price"] > user["budget"]:
            block_reason = f"ticket Rs.{movie['price']} is above budget Rs.{user['budget']}"
        elif user["age"] < 12 and movie["cert"] == "UA":
            block_reason = "UA movie requires parental guidance under 12"
        if block_reason:
            blocked.append((movie, block_reason))
            continue
        if user["genre"] != "any" and user["genre"].title() in movie["genres"]:
            award(3, "R4", "matches favourite genre")
        if any(g in movie["genres"] for g in MOOD_GENRES[user["mood"]]):
            award(2, "R5", f"genre suits {user['mood']} mood")
        if user["lang"] != "any" and movie["lang"].lower() == user["lang"]:
            award(2, "R6", "preferred language")
        if user["group"] == "family" and movie["cert"] == "U":
            award(3, "R7", "U-rated family choice")
        if user["group"] == "family" and (movie["cert"] == "A" or "Horror" in movie["genres"]):
            award(-3, "R8", "not suitable for a family outing")
        if user["group"] == "partner" and "Romance" in movie["genres"]:
            award(3, "R9", "romantic choice for a couple")
        if user["group"] == "friends" and any(g in movie["genres"] for g in ["Comedy", "Action", "Thriller", "Horror"]):
            award(2, "R10", "good for a group of friends")
        if user["slot"] != "any":
            if any(slot_of(show) == user["slot"] for show in movie["shows"]):
                award(2, "R11", f"has a {user['slot']} show")
            else:
                award(-2, "R12", f"no {user['slot']} show")
        if movie["dur"] > user["dur"]:
            award(-2, "R13", "longer than preferred duration")
        if movie["rating"] >= 4.3:
            award(2, "R14", f"high rating ({movie['rating']}/5)")
        elif movie["rating"] >= 4.0:
            award(1, "R15", f"good rating ({movie['rating']}/5)")
        if user["group"] == "alone" and any(g in movie["genres"] for g in ["Thriller", "Drama"]):
            award(1, "R16", "works well for a solo watch")
        allowed.append((movie, score, reasons))
    allowed.sort(key=lambda item: (-item[1], -item[0]["rating"]))
    return allowed, blocked

def show_results(allowed, blocked):
    print("\n=========== TOP RECOMMENDATIONS ===========")
    top = allowed[:5]
    if not top:
        print("No movie matches. Try a higher budget or a different time slot.")
    for rank, (movie, score, reasons) in enumerate(top, 1):
        print(f"\n#{rank} {movie['title']} [score: {score}]")
        print(f"{', '.join(movie['genres'])} | {movie['lang']} | {movie['cert']} | {movie['dur']} min | Rs.{movie['price']} | rating {movie['rating']}")
        print("Shows: " + ", ".join(fmt(show) for show in movie["shows"]))
        print("Why:")
        for reason in reasons:
            print(" -", reason)
    if blocked:
        print("\n--- Filtered out by rules ---")
        for movie, reason in blocked:
            print(f"x {movie['title']}: {reason}")
    return top

def seat_label(index):
    return f"{chr(65 + index // 10)}{index % 10 + 1}"

def seat_index(label):
    label = label.strip().upper()
    if len(label) < 2 or not label[0].isalpha() or not label[1:].isdigit():
        return None
    row, col = ord(label[0]) - 65, int(label[1:]) - 1
    return row * 10 + col if 0 <= row < 6 and 0 <= col < 10 else None

def book(movie):
    print(f"\n=========== BOOKING: {movie['title']} ===========")
    for number, show in enumerate(movie["shows"], 1):
        print(f"{number}. {fmt(show)}")
    choice = ask_int("Choose show number", 1, 1, len(movie["shows"]))
    show = movie["shows"][choice - 1]
    key = (movie["id"], show)
    if key not in TAKEN:
        rng = random.Random(f"{movie['id']}{show}")
        TAKEN[key] = {seat for seat in range(60) if rng.random() < 0.28}
    taken = TAKEN[key]
    print("\n[ SCREEN ]")
    for row in range(6):
        print(" ".join(f"{'XX' if row * 10 + col in taken else seat_label(row * 10 + col):>3}" for col in range(10)))
    print("(XX = already booked)")
    while True:
        raw = input("Enter seats separated by commas (example: C4,C5): ")
        picks = [seat_index(value) for value in raw.split(",") if value.strip()]
        if not picks or None in picks:
            print("Invalid seat. Use A-F and 1-10.")
        elif len(set(picks)) != len(picks):
            print("You entered the same seat twice.")
        elif any(seat in taken for seat in picks):
            print("One of those seats is already booked.")
        else:
            break
    total = len(picks) * movie["price"]
    confirm = input(f"Total Rs.{total} for {len(picks)} seat(s). Confirm? (y/n) [y]: ").strip().lower()
    if confirm in ("", "y", "yes"):
        taken.update(picks)
        print("\nBOOKING CONFIRMED")
        print("Booking ID:", "CR" + datetime.now().strftime("%H%M%S"))
        print("Movie:", movie["title"])
        print("Show:", fmt(show))
        print("Seats:", ", ".join(seat_label(seat) for seat in sorted(picks)))
        print("Amount:", f"Rs.{total}")
    else:
        print("Booking cancelled.")

def main():
    print("=" * 46)
    print(" CineRules - Rule-Based Movie Recommender")
    print("=" * 46)
    while True:
        user = get_user()
        allowed, blocked = infer(user)
        top = show_results(allowed, blocked)
        while True:
            command = input("\nEnter movie rank to book (1-5), 'n' = new search, 'q' = quit: ").strip().lower()
            if command == "q":
                print("Thank you!")
                return
            if command == "n":
                break
            if command.isdigit() and 1 <= int(command) <= len(top):
                book(top[int(command) - 1][0])
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    main()

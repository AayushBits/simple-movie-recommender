#  Mini Movie Recommender

 Welcome to my repository. 

When deciding what to build for this course, I wanted to tackle a real problem: **decision fatigue**. We all spend way too much time scrolling through Netflix trying to find something to watch. 

While I could have used massive data science libraries like `pandas` or `scikit-learn` to solve this, I decided to take a different route. I wanted to see if I could build the core logic of a recommendation engine without liberary. 

This project is the result: a lightweight, functional "Collaborative Filtering" AI built entirely with basic Python data structures.

# How It Works 

This script uses a technique called **Collaborative Filtering**. It's basically digital matchmaking for movies. 

1. **The Setup:** The system has a mini-database (a Python dictionary) of users and the movies they love.
2. **The Match:** When you ask for a recommendation, the AI compares your watch history against everyone else's. It uses Python `set` intersections to calculate a "similarity score" and finds your exact movie twin.
3. **The Prediction:** Once it finds your match, it looks at what they've watched that *you haven't seen yet*, and recommends it to you. 

# Tech Stack
* Python (Just pure logic, sets, dictionaries, and loops).

# How to Run It

Because I didn't use any heavy frameworks, getting this running takes about five seconds.

1. Clone this repository .
2. Open your terminal or command prompt.
3. Run the script:
   ```bash
   python recommender.py

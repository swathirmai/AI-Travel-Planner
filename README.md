
# 🌍 AI Travel Planner

An AI-powered travel itinerary generator that creates personalized day-by-day travel plans based on user preferences like destination, budget, and interests.

---

## 🧠 Problem

Planning a trip can be time-consuming:
- Searching for places
- Organizing activities
- Matching budget and interests

This app automates the process using Generative AI.

---

## 💡 Solution

The AI Travel Planner:
- Takes user inputs (city, days, interests, budget)
- Uses an LLM to generate a structured itinerary
- Displays a clean, day-wise travel plan

---

## ⚙️ Tech Stack

- Python
- Streamlit (UI)
- OpenAI API (LLM)
- JSON (structured output)

---

## 🏗️ Project Structure

---travel-planner/
│
├── app.py # Streamlit UI
├── llm.py # LLM API logic
├── requirements.txt
└── .env

## 🔧 Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/your-username/travel-planner.git
cd travel-planner

2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Add API key

Create a .env file:

OPENAI_API_KEY=your_api_key_here

5. Run the app
streamlit run app.py
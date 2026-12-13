import os
import json
import requests
from datetime import datetime
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

DATA_SOURCE_URL = os.environ.get("LEAGUE_DATA_URL", "")


def fetch_league_data():
    if not DATA_SOURCE_URL:
        return {
            "historical": [
                {
                    "home": "PlayerA (Real Madrid)",
                    "away": "PlayerB (Barcelona)",
                    "score": "3-1",
                },
                {
                    "home": "PlayerB (Barcelona)",
                    "away": "PlayerA (Real Madrid)",
                    "score": "1-2",
                },
            ],
            "upcoming": [
                {
                    "id": 1,
                    "home": "PlayerA (Real Madrid)",
                    "away": "PlayerB (Barcelona)",
                    "kickoff": "14:00",
                }
            ],
        }
    response = requests.get(DATA_SOURCE_URL, timeout=15)
    response.raise_for_status()
    return response.json()


def run_ai_debate(league_data):
    prompt = f"""
    You are simulating a live analytical debate between three specialized eSoccer betting AIs evaluating eAdriatic League matches:
    1. **StatsBot (Data Scientist):** Looks strictly at historical head-to-head (H2H) win rates, goal differentials, and player-vs-player records.
    2. **FormScout (Momentum Analyst):** Looks at recent 5-game streaks, high-scoring vs. tight defensive patterns, and tilt/fatigue factors.
    3. **RiskJudge (Consensus Arbiter):** Weighs both arguments, checks for upset risks, and locks in a final Double Chance consensus ('1X' for Home/Draw or 'X2' for Away/Draw).

Analyze the provided historical results and upcoming matches. Select up to 20 of the highest-confidence upcoming matches.
    For each match, write a realistic 3-turn chat debate between StatsBot, FormScout, and RiskJudge referencing specific past player H2H performance, followed by their agreed-upon Double Chance pick.

    Data:
    {json.dumps(league_data)}
    """

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "updated_at": {"type": "STRING"},
                    "picks": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "match": {"type": "STRING"},
                                "kickoff": {"type": "STRING"},
                                "consensus_pick": {
                                    "type": "STRING",
                                    "description": "1X or X2",
                                },
                                "confidence": {
                                    "type": "STRING",
                                    "description": "High, Medium-High",
                                },
                                "h2h_summary": {"type": "STRING"},
                                "debate_chat": {
                                    "type": "ARRAY",
                                    "items": {
                                        "type": "OBJECT",
                                        "properties": {
                                            "ai_name": {"type": "STRING"},
                                            "message": {"type": "STRING"},
                                        },
                                        "required": ["ai_name", "message"],
                                    },
                                },
                            },
                            "required": [
                                "match",
                                "kickoff",
                                "consensus_pick",
                                "confidence",
                                "h2h_summary",
                                "debate_chat",
                            ],
                        },
                    },
                },
                "required": ["updated_at", "picks"],
            },
        ),
    )
    return json.loads(response.text)


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    raw_data = fetch_league_data()
    result = run_ai_debate(raw_data)
    result["updated_at"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

    with open("data/predictions.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("Successfully generated AI debate predictions.")


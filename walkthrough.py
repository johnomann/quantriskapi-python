import os
import sys
import requests

RAPIDAPI_URL = "https://quantriskapi.p.rapidapi.com/v1/analyze/returns"
RAPIDAPI_HOST = "quantriskapi.p.rapidapi.com"


def main() -> None:
    api_key = os.getenv("RAPIDAPI_KEY")
    if not api_key:
        print("Error: RAPIDAPI_KEY environment variable is not set.", file=sys.stderr)
        print("Set it first, e.g. in Command Prompt: set RAPIDAPI_KEY=your_key_here", file=sys.stderr)
        sys.exit(1)

    payload = {
        "returns": [
            0.012, -0.008, 0.015, -0.004, 0.009,
            -0.019, 0.011, 0.006, -0.007, 0.014,
            -0.003, 0.008, -0.011, 0.013, -0.005, 0.007,
        ],
        "monte_carlo_runs": 1000,
    }

    headers = {
        "Content-Type": "application/json",
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
    }

    response = requests.post(RAPIDAPI_URL, json=payload, headers=headers, timeout=60)
    response.raise_for_status()
    data = response.json()

    for section in ("observations", "performance", "ratios", "drawdown", "tail_risk"):
        if section in data:
            print(f"{section}: {data[section]}")


if __name__ == "__main__":
    main()

import os
import subprocess
import sys
import curses
import re
import requests
import json

def kagi(search_term):
    kagi_api_key = os.getenv("KAGI_API_KEY")

    if not kagi_api_key:
        print("Error: KAGI_API_KEY environment variable is not set.")
        return

    headers = {
        "Authorization": f"Bot {kagi_api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": search_term
    }

    url = "https://kagi.com/api/v0/fastgpt"

    try:
        response = requests.post(url, headers=headers, json=payload)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An error occurred: {err}")

def search(browser, search_term):
    return kagi(search_term)

def select_url(json_result, stdscr):
    try:
        pretty_json = json.dumps(json_result, indent=2)

        stdscr.clear()
        stdscr.addstr(pretty_json)
        stdscr.refresh()
        stdscr.getch()
    except Exception as e:
        stdscr.addstr(f"Error formatting JSON: {str(e)}")
        stdscr.refresh()
        stdscr.getch()

def main(stdscr):
    stdscr.clear()

    if len(sys.argv) != 4:
        stdscr.addstr("Usage: python main.py <search engine> <browser> <search term>\n")
        stdscr.refresh()
        stdscr.getch()
        return

    search_engine = sys.argv[1]
    browser = sys.argv[2]
    search_term = sys.argv[3]

    json_result = search(search_engine, search_term)

    url = select_url(json_result, stdscr)

    subprocess.run([browser, url])

if __name__ == "__main__":
    curses.wrapper(main)

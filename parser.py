from bs4 import BeautifulSoup
import os

def fetch_top_ps4_games():
    # Find the file in your current folder
    file_path = "sample_page.html"
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found in this folder!")
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    return parse_html(html)

def parse_html(html):
    soup = BeautifulSoup(html, "html.parser")
    games = []

    # This is the modern Metacritic card container
    game_containers = soup.select(".c-finderProductCard")

    for container in game_containers:
        # We look for the title and the score inside the card
        title_tag = container.select_one(".c-finderProductCard_title span:last-child")
        score_tag = container.select_one(".c-siteReviewScore span")

        if title_tag and score_tag:
            title = title_tag.text.strip()
            try:
                # Convert the score text to a number
                score = int(score_tag.text.strip())
                games.append({
                    "title": title,
                    "score": score
                })
            except ValueError:
                continue 

    return games

if __name__ == "__main__":
    print("Reading from local sample_page.html...")
    games = fetch_top_ps4_games()
    print(f"Total games parsed: {len(games)}")
    if games:
        print("First 5 games found:")
        for g in games[:5]:
            print(f"- {g['title']}: {g['score']}")
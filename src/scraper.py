import requests
from bs4 import BeautifulSoup


class ArticleScraper:
    def scrape(self, url):
        try:
            headers = {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/138.0.0.0 Safari/537.36"
                )
            }

            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            paragraphs = soup.find_all("p")

            article = " ".join(
                p.get_text(strip=True)
                for p in paragraphs
            )

            return article

        except Exception as e:
            print(f"Scraping error: {e}")
            return ""
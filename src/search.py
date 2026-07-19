from duckduckgo_search import DDGS


class SportsSearch:
    def __init__(self):
        self.ddgs = DDGS()

    def search_articles(self, topic, max_results=5):
        query = f"{topic} sports news"

        results = self.ddgs.text(
            query,
            max_results=max_results
        )

        articles = []

        for result in results:
            body = result.get("body", "")
            title = result.get("title", "")
            text = f"{title}\n{body}"

            articles.append(text)

        return articles
from src.search import SportsSearch
from src.database import VectorDatabase
from src.generator import QuizGenerator


class SportsQuizAgent:

    def __init__(self):
        self.search = SportsSearch()
        self.db = VectorDatabase()
        self.generator = QuizGenerator()

    def generate(self, sport):

        articles = self.search.search_articles(sport)

        self.db.add_documents(articles)

        context = self.db.search(sport)

        context = "\n\n".join(context)

        quiz = self.generator.generate_quiz(context, sport)

        return quiz
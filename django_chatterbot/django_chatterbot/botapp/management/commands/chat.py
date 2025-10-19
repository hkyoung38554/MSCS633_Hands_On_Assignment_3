from django.core.management.base import BaseCommand
from botapp.trainers import build_and_train_bot

class Command(BaseCommand):
    help = "Start an interactive terminal chatbot using ChatterBot."

    def add_arguments(self, parser):
        parser.add_argument("--db", default="sqlite:///botdb.sqlite3",
                            help="SQLAlchemy DB URI for ChatterBot storage.")

    def handle(self, *args, **options):
        db_uri = options["db"]
        self.stdout.write(self.style.SUCCESS("Initializing and training the bot..."))
        bot = build_and_train_bot(db_uri=db_uri)
        self.stdout.write(self.style.SUCCESS("Chatbot ready. Type 'exit' or 'quit' to stop.\n"))
        try:
            while True:
                user_input = input("you: ").strip()
                if user_input.lower() in {"exit", "quit"}:
                    print("bot: Goodbye! 👋")
                    break
                if not user_input:
                    continue
                response = bot.get_response(user_input)
                print(f"bot: {response}")
        except KeyboardInterrupt:
            print("\nbot: Goodbye! 👋")

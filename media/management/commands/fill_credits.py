from django.core.management import BaseCommand

from media.models import Anime, Movie, Series


class Command(BaseCommand):
    def handle(self, *args, **options):
        count = 0
        for model in [Movie, Series, Anime]:
            for item in model.objects.filter(is_fetched=False):
                try:
                    item.fill_credits()
                    count += 1
                except Exception as e:  # noqa: BLE001
                    self.stdout.write(f"error; {item.title}; {e}")
        self.stdout.write(f"processed; {count}")

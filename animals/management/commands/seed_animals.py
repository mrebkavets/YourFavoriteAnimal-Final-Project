import random

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from ...models import Animal, User, Vote

NAMES = ["Dog", "Cat", "Rabbit", "Horse", "Dolphin", "Penguin", "Elephant", "Lion",
         "Tiger", "Panda", "Giraffe", "Otter", "Owl", "Sea Turtle", "Fox", "Wolf",
         "Koala", "Sloth", "Octopus", "Shark"]


class Command(BaseCommand):
    help = "Adds 20 animals. Safe to run more than once."

    def add_arguments(self, parser):
        parser.add_argument("--fake-votes", action="store_true")

    def handle(self, *args, **options):
        for name in NAMES:
            animal, _ = Animal.objects.get_or_create(name=name)
            if animal.image:
                continue
            filename = name.lower().replace(" ", "-")  # "Sea Turtle" -> sea-turtle
            for ext in ["jpg", "jpeg", "png", "webp"]:
                path = settings.BASE_DIR / "seed_images" / f"{filename}.{ext}"
                if path.exists():
                    with path.open("rb") as f:
                        animal.image.save(path.name, File(f))
                    break

        if options["fake_votes"]:
            animals = list(Animal.objects.all())
            for number in range(1, 31):
                user, created = User.objects.get_or_create(
                    username=f"fake{number}", defaults={"email": f"fake{number}@example.com"})
                if created:
                    user.set_unusable_password()  # nobody can log in as a fake user
                    user.save()
                Vote.objects.get_or_create(user=user, defaults={"animal": random.choice(animals)})

        pictures = Animal.objects.exclude(image="").count()
        self.stdout.write(f"{Animal.objects.count()} animals, {pictures} with pictures, "
                          f"{Vote.objects.count()} votes.")

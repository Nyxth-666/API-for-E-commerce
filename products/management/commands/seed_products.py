from django.core.management.base import BaseCommand
from products.models import Category, Product

DATA = {
    "Manga Comics": [
        ("One Piece, Vol. 1", 9.99, 60, "Luffy sets out to find the legendary treasure and become Pirate King."),
        ("Naruto, Vol. 1", 9.99, 75, "A outcast young ninja dreams of becoming the village Hokage."),
        ("Dragon Ball, Vol. 1", 9.99, 50, "Goku meets Bulma and begins the hunt for the seven Dragon Balls."),
        ("Attack on Titan, Vol. 1", 10.99, 45, "Humanity hides behind giant walls from man-eating Titans."),
        ("Demon Slayer: Kimetsu no Yaiba, Vol. 1", 9.99, 80, "Tanjiro becomes a demon slayer to save his sister Nezuko."),
        ("My Hero Academia, Vol. 1", 9.99, 70, "A quirkless boy inherits power from the world's greatest hero."),
        ("Jujutsu Kaisen, Vol. 1", 9.99, 65, "Yuji swallows a cursed object and joins a school of sorcerers."),
        ("Death Note, Vol. 1", 9.99, 40, "A student finds a notebook that kills anyone whose name is written in it."),
        ("Fullmetal Alchemist, Vol. 1", 9.99, 35, "Two brothers use alchemy to try to undo a terrible mistake."),
        ("Chainsaw Man, Vol. 1", 9.99, 55, "Denji merges with his chainsaw devil pet and hunts devils."),
        ("Spy x Family, Vol. 1", 9.99, 90, "A spy, an assassin, and a telepath pose as a normal family."),
        ("Bleach, Vol. 1", 9.99, 40, "Ichigo becomes a Soul Reaper to protect the living from evil spirits."),
        ("Hunter x Hunter, Vol. 1", 9.99, 38, "Gon leaves home to become a Hunter and find his missing father."),
        ("One-Punch Man, Vol. 1", 9.99, 52, "A hero who beats every enemy with one punch is bored of winning."),
        ("Tokyo Ghoul, Vol. 1", 12.99, 30, "After a deadly attack, Kaneki is turned half-ghoul."),
        ("Fruits Basket, Vol. 1", 9.99, 42, "Tohru discovers a family that turns into zodiac animals."),
        ("Sailor Moon, Vol. 1", 10.99, 33, "Usagi becomes Sailor Moon, a magical guardian of love and justice."),
        ("Berserk, Vol. 1", 14.99, 25, "A lone swordsman wanders a dark fantasy world seeking revenge."),
        ("Vagabond, Vol. 1", 14.99, 22, "A fictional retelling of the life of the swordsman Miyamoto Musashi."),
        ("Slam Dunk, Vol. 1", 9.99, 48, "A delinquent joins a high school basketball team to impress a girl."),
        ("Haikyu!!, Vol. 1", 9.99, 58, "A short volleyball player chases his dream of playing at the top."),
        ("Blue Lock, Vol. 1", 10.99, 46, "300 strikers compete in a program to create Japan's best forward."),
        ("Dr. Stone, Vol. 1", 9.99, 44, "Science students rebuild civilization after humanity turns to stone."),
        ("Black Clover, Vol. 1", 9.99, 54, "Asta, born without magic, aims to become the Wizard King."),
        ("Vinland Saga, Vol. 1", 12.99, 28, "A young Viking warrior seeks revenge in an age of conflict."),
    ],
}

class Command(BaseCommand):
    help = "Replaces all products with 25 manga sample products"

    def handle(self, *args, **options):
        Product.objects.all().delete()
        Category.objects.exclude(name__in=DATA.keys()).delete()

        for category_name, items in DATA.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, price, stock, description in items:
                Product.objects.update_or_create(
                    name=name,
                    defaults={
                        "category": category,
                        "price": price,
                        "stock": stock,
                        "description": description,
                    },
                )

        self.stdout.write(self.style.SUCCESS(f"Done. {Product.objects.count()} products in database."))
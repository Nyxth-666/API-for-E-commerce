from django.core.management.base import BaseCommand
from products.models import Category, Product

DATA = {
    "Electronics": [
        ("Wireless Bluetooth Headphones", 59.99, 40, "Over-ear headphones with 30-hour battery life."),
        ("Smartphone 128GB", 349.00, 25, "6.5-inch display, dual camera, fast charging."),
        ("Portable Power Bank 20000mAh", 29.50, 80, "Dual USB output, fast charging support."),
        ("Mechanical Keyboard", 74.90, 35, "RGB backlit keyboard with blue switches."),
    ],
    "Clothing": [
        ("Classic White T-Shirt", 12.99, 120, "100% cotton crew neck t-shirt."),
        ("Slim Fit Denim Jeans", 39.99, 60, "Stretch denim, mid-rise, dark wash."),
        ("Hooded Sweatshirt", 34.50, 45, "Fleece-lined pullover hoodie."),
        ("Running Shorts", 19.99, 70, "Lightweight, breathable, with inner pocket."),
    ],
    "Home & Kitchen": [
        ("Stainless Steel Water Bottle", 18.00, 90, "Keeps drinks cold for 24 hours."),
        ("Non-Stick Frying Pan", 24.99, 50, "28 cm pan with heat-resistant handle."),
        ("Electric Kettle 1.7L", 27.75, 40, "Auto shut-off with fast boil."),
        ("Ceramic Dinner Set (16 pcs)", 64.00, 20, "Plates, bowls, and mugs for four."),
    ],
    "Books": [
        ("Python Crash Course", 31.95, 55, "A hands-on introduction to programming."),
        ("Clean Code", 36.50, 30, "A handbook of agile software craftsmanship."),
        ("The Pragmatic Programmer", 38.00, 28, "Your journey to mastery."),
        ("Atomic Habits", 16.99, 100, "Tiny changes, remarkable results."),
    ],
    "Sports": [
        ("Yoga Mat 6mm", 17.50, 75, "Non-slip, easy to clean, with carry strap."),
        ("Adjustable Dumbbell Set", 89.00, 15, "Adjustable from 2 to 20 kg."),
        ("Football Size 5", 22.99, 60, "Durable machine-stitched match ball."),
        ("Jump Rope", 9.99, 110, "Adjustable speed rope with foam handles."),
    ],
}


class Command(BaseCommand):
    help = "Adds 20 sample products"

    def handle(self, *args, **options):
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
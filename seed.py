"""Date de test: rulează cu `python -m app.seed`. Creează adminul, categorii și produse."""
from sqlalchemy import select

from .database import Base, SessionLocal, engine
from .models import Category, Product, User
from .security import hash_password

ADMIN_EMAIL = "admin@magazin.ro"
ADMIN_PASSWORD = "admin123"  # doar pentru demonstrație

PRODUCTS = {
    "Laptopuri": [
        ("Laptop UltraBook 14", "Laptop subțire pentru studenți.", "CPU 8 nuclee, 16 GB RAM, SSD 512 GB", 3499.99, 12, "TechSupply", "Curier"),
        ("Laptop Gaming 15", "Performanță pentru jocuri.", "CPU 8 nuclee, 32 GB RAM, GPU dedicat", 5999.00, 5, "TechSupply", "Curier"),
    ],
    "Telefoane": [
        ("Telefon X10", "Telefon cu ecran OLED.", "6.1 inch, 128 GB, 5G", 2199.00, 30, "MobileHub", "Curier / Ridicare personală"),
    ],
    "Accesorii": [
        ("Mouse wireless", "Mouse ergonomic.", "Bluetooth, 1600 DPI", 89.90, 100, "PeriphCo", "Curier"),
        ("Tastatură mecanică", "Taste cu switch-uri tactile.", "USB-C, layout ISO", 299.00, 40, "PeriphCo", "Curier"),
    ],
}


def run():
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        if not db.scalar(select(User).where(User.email == ADMIN_EMAIL)):
            db.add(User(name="Administrator", email=ADMIN_EMAIL,
                        password_hash=hash_password(ADMIN_PASSWORD), role="admin"))
        for cat_name, items in PRODUCTS.items():
            category = db.scalar(select(Category).where(Category.name == cat_name))
            if category is None:
                category = Category(name=cat_name)
                db.add(category)
                db.flush()
                for n, d, s, p, st, sup, dl in items:
                    db.add(Product(name=n, description=d, specifications=s, price=p, stock=st,
                                   supplier=sup, delivery_method=dl, category_id=category.id))
        db.commit()
    print(f"Gata. Admin: {ADMIN_EMAIL} / {ADMIN_PASSWORD}")


if __name__ == "__main__":
    run()

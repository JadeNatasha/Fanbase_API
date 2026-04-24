from sqlmodel import Session, select
from app.models.Users import User
from app.models.Actor import Actor
from app.models.Info import Info

def seed_neverbeast_data(db: Session):
    print("Seeding triggered...")

    if db.exec(select(User)).first():
        print("Data exists, skipping seed")
        return

    print("Inserting data...")

    # ------------------------
    # Characters
    # ------------------------
    characters = [
        User(name="Fawn", talent="Animal Fairy", voice_actor="Ginnifer Goodwin",
             description="Kind animal fairy who protects Gruff."),
        User(name="Gruff", talent="NeverBeast", voice_actor=None,
             description="Ancient creature that awakens every 1000 years."),
        User(name="Nyx", talent="Scout Fairy Leader", voice_actor="Rosario Dawson",
             description="Leader of scout fairies."),
        User(name="Tinker Bell", talent="Tinker Fairy", voice_actor="Mae Whitman",
             description="Fawn’s friend."),
        User(name="Silvermist", talent="Water Fairy", voice_actor="Lucy Liu",
             description="Go-with-the-flow personality."),
        User(name="Rosetta", talent="Garden Fairy", voice_actor="Megan Hilty",
             description="Loves beauty."),
        User(name="Iridessa", talent="Light Fairy", voice_actor="Raven-Symoné",
             description="Follows rules."),
        User(name="Vidia", talent="Fast Fairy", voice_actor="Pamela Adlon",
             description="Fast and confident."),
        User(name="Queen Clarion", talent="Ruler", voice_actor="Anjelica Huston",
             description="Queen of Pixie Hollow.")
    ]

    # ------------------------
    # Actors
    # ------------------------
    actors = [
        Actor(name="Ginnifer Goodwin", role_type="Main"),
        Actor(name="Rosario Dawson", role_type="Main"),
        Actor(name="Lucy Liu", role_type="Main"),
        Actor(name="Raven-Symoné", role_type="Main"),
        Actor(name="Megan Hilty", role_type="Main"),
        Actor(name="Pamela Adlon", role_type="Main"),
        Actor(name="Danai Gurira", role_type="Main"),
        Actor(name="Mel B", role_type="Main"),

        Actor(name="Mae Whitman", role_type="Minor"),
        Actor(name="Chloe Bennet", role_type="Minor"),
        Actor(name="Thomas Lennon", role_type="Minor"),
        Actor(name="Jeff Corwin", role_type="Minor"),
        Actor(name="Olivia Holt", role_type="Minor"),
        Actor(name="Grey Griffin", role_type="Minor"),
        Actor(name="Kari Wahlgren", role_type="Minor"),
        Actor(name="Anjelica Huston", role_type="Minor"),
    ]

    # ------------------------
    # Info Sections
    # ------------------------
    info = [
        Info(section="Characters", content="""
Fawn, Gruff (The NeverBeast), Nyx, Tinker Bell,
Silvermist, Rosetta, Iridessa, Vidia,
Queen Clarion, Scout Fairies
"""),

        Info(section="Synopsis", content="""
Fawn, Tinker Bell’s adventurous best friend, befriends a mysterious creature called Gruff.
When others see danger, she sees a friend and must choose between logic and heart.
""")
    ]

    db.add_all(characters)
    db.add_all(actors)
    db.add_all(info)
    db.commit()
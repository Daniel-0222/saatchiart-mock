"""Seed data script for the Saatchi Art mock application.

Generates realistic art data including artists, artworks, categories,
collections, and reviews.
"""

import random
from datetime import datetime, timedelta, timezone

from models import Artist, Artwork, Category, Collection, Review, User, collection_artworks, db


def slugify(text):
    """Convert text to URL-friendly slug."""
    import re

    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text


# ---------------------------------------------------------------------------
# Static reference data
# ---------------------------------------------------------------------------

CATEGORIES = [
    {"name": "Painting", "slug": "paintings", "description": "Original paintings in oil, acrylic, watercolor, and more."},
    {"name": "Photography", "slug": "photography", "description": "Fine art photography prints and limited editions."},
    {"name": "Sculpture", "slug": "sculpture", "description": "Three-dimensional artworks in bronze, marble, wood, and mixed media."},
    {"name": "Drawing", "slug": "drawings", "description": "Original drawings in pencil, charcoal, ink, and pastel."},
    {"name": "Printmaking", "slug": "prints", "description": "Screen prints, lithographs, etchings, and giclée prints."},
    {"name": "Collage", "slug": "collage", "description": "Mixed media collage and assemblage works."},
    {"name": "Digital", "slug": "digital", "description": "Digital art, generative art, and new media works."},
]

ARTISTS_DATA = [
    {"name": "Elena Vasquez", "location": "Barcelona, Spain", "bio": "Elena Vasquez is a contemporary painter whose vivid canvases explore the interplay between memory and place. Her work draws on the Mediterranean light of her homeland, transforming familiar landscapes into luminous abstractions. She studied at the Royal Academy of Fine Arts in Madrid and has exhibited internationally since 2008."},
    {"name": "James Thornton", "location": "Brooklyn, NY, USA", "bio": "James Thornton works at the intersection of street art and fine art, creating bold compositions that challenge urban narratives. His large-scale paintings combine gestural brushwork with graphic elements drawn from signage, graffiti, and pop culture."},
    {"name": "Yuki Tanaka", "location": "Tokyo, Japan", "bio": "Yuki Tanaka is a photographer and mixed media artist whose ethereal compositions capture the quiet poetry of everyday life. Her work has been featured in numerous galleries across Asia and Europe, and she is the recipient of the 2019 Tokyo Art Prize."},
    {"name": "Amara Okafor", "location": "Lagos, Nigeria", "bio": "Amara Okafor's sculptural practice explores themes of identity, diaspora, and cultural memory through reclaimed materials. Her installations have been exhibited at the Venice Biennale, Documenta, and museums across Africa and Europe."},
    {"name": "Lucas Eriksson", "location": "Stockholm, Sweden", "bio": "Lucas Eriksson is a minimalist painter known for his serene canvases that meditate on color, light, and space. His reductive approach distills visual experience to its essential elements. He holds an MFA from the Royal Institute of Art in Stockholm."},
    {"name": "Priya Mehta", "location": "Mumbai, India", "bio": "Priya Mehta creates vibrant figurative paintings that celebrate the energy and complexity of contemporary Indian life. Her work bridges traditional Indian painting techniques with a modern sensibility, exploring themes of femininity, mythology, and urban transformation."},
    {"name": "Marco Bellini", "location": "Milan, Italy", "bio": "Marco Bellini is a sculptor and installation artist working primarily in bronze and steel. His monumental forms explore the tension between organic and geometric shapes, drawing inspiration from Renaissance sculpture and contemporary architecture."},
    {"name": "Sophie Dubois", "location": "Paris, France", "bio": "Sophie Dubois is a printmaker and collage artist whose intricate works layer historical imagery with contemporary visual culture. Her practice investigates the construction of narrative through found images, text fragments, and delicate mark-making."},
    {"name": "Nikolai Petrov", "location": "Moscow, Russia", "bio": "Nikolai Petrov's large-scale abstract paintings are characterized by their raw energy and gestural intensity. Working primarily in oil and mixed media, he creates densely layered surfaces that evoke emotional and psychological landscapes."},
    {"name": "Chen Wei", "location": "Shanghai, China", "bio": "Chen Wei is a digital artist and photographer whose cinematic compositions explore the surreal qualities of urban spaces. His staged photographs transform ordinary interiors into dreamlike environments bathed in saturated color and dramatic light."},
    {"name": "Ava Williams", "location": "London, UK", "bio": "Ava Williams is a contemporary painter whose work investigates the boundaries between representation and abstraction. Her canvases feature fluid forms and rich color harmonies that evoke natural phenomena—weather, water, and geological formations."},
    {"name": "Diego Morales", "location": "Mexico City, Mexico", "bio": "Diego Morales creates large-scale murals and paintings that draw on the rich tradition of Mexican art while addressing contemporary social issues. His bold palette and figurative style have earned him recognition as one of the leading voices in Latin American contemporary art."},
    {"name": "Hannah Kruger", "location": "Berlin, Germany", "bio": "Hannah Kruger is a multidisciplinary artist working across photography, video, and installation. Her conceptual practice examines the politics of space, surveillance, and the ways technology mediates human experience."},
    {"name": "Ravi Shankar", "location": "New Delhi, India", "bio": "Ravi Shankar is a master printmaker whose intricate etchings and woodcuts depict the mythology and spiritual traditions of South Asia. His technically accomplished works are held in major museum collections around the world."},
    {"name": "Olivia Chen", "location": "San Francisco, CA, USA", "bio": "Olivia Chen's watercolor paintings capture the fleeting beauty of the natural world with luminous transparency and delicate precision. Her landscapes and botanical studies have been exhibited widely and are held in numerous private collections."},
    {"name": "Jean-Luc Martin", "location": "Lyon, France", "bio": "Jean-Luc Martin is an expressionist painter whose emotionally charged canvases explore the human condition. Working in oil on large-format canvas, his gestural compositions convey psychological intensity through color and form."},
    {"name": "Fatima Al-Rashid", "location": "Dubai, UAE", "bio": "Fatima Al-Rashid creates intricate calligraphic paintings that bridge Arabic artistic traditions with contemporary abstraction. Her gold-leaf and ink compositions have been exhibited at Art Dubai and galleries throughout the Middle East and Europe."},
    {"name": "Tom Sullivan", "location": "Melbourne, Australia", "bio": "Tom Sullivan is a landscape photographer whose sweeping panoramas of the Australian outback reveal the raw beauty and subtle drama of the natural world. His large-format prints are celebrated for their extraordinary detail and atmospheric depth."},
    {"name": "Kim Soo-Jin", "location": "Seoul, South Korea", "bio": "Kim Soo-Jin is a contemporary sculptor working in ceramics and mixed media. Her organic forms reference the natural world while exploring themes of impermanence and transformation, drawing on Korean ceramic traditions and minimalist aesthetics."},
    {"name": "Isabella Romano", "location": "Rome, Italy", "bio": "Isabella Romano is a collage artist and painter whose richly textured works combine vintage ephemera, paint, and found objects. Her nostalgic compositions explore memory, the passage of time, and the beauty of imperfection."},
    {"name": "Alex Park", "location": "Portland, OR, USA", "bio": "Alex Park works in digital illustration and generative art, creating mesmerizing visual systems that explore pattern, symmetry, and emergent complexity. Their code-based practice bridges art, mathematics, and technology."},
    {"name": "Lena Johansson", "location": "Copenhagen, Denmark", "bio": "Lena Johansson is a painter and textile artist whose contemplative works explore Scandinavian landscapes and the changing seasons. Her soft palette and meditative compositions evoke a profound sense of stillness and place."},
    {"name": "Carlos Herrera", "location": "Buenos Aires, Argentina", "bio": "Carlos Herrera's surrealist paintings blend dreamlike imagery with social commentary, creating fantastical scenes that challenge the viewer's perception of reality. His technically masterful works have been exhibited across South America and Europe."},
    {"name": "Aisha Bello", "location": "Accra, Ghana", "bio": "Aisha Bello is a textile and mixed media artist whose bold, colorful works celebrate West African visual culture while addressing themes of migration, belonging, and cultural hybridity. Her installations have been shown at major biennials internationally."},
    {"name": "Rafael Costa", "location": "Lisbon, Portugal", "bio": "Rafael Costa is a painter and printmaker whose atmospheric works capture the melancholy beauty of the Portuguese coastline. Trained at the Lisbon School of Fine Arts, his layered compositions combine traditional techniques with a contemporary sensibility."},
]

STYLES = [
    "Abstract", "Contemporary", "Figurative", "Minimalist", "Pop Art",
    "Street Art", "Impressionist", "Expressionist", "Surrealist", "Realist",
    "Photorealism", "Conceptual", "Art Deco", "Folk Art", "Modern",
]

SUBJECTS = [
    "Abstract", "Landscape", "Portrait", "Nature", "Urban",
    "Still Life", "Animals", "Fashion", "Architecture", "Seascape",
    "Botanical", "Geometric", "Body", "Spiritual", "Political",
]

MEDIUMS_BY_CATEGORY = {
    "Painting": ["Oil", "Acrylic", "Watercolor", "Gouache", "Tempera", "Encaustic", "Oil on Canvas", "Acrylic on Canvas", "Acrylic on Paper"],
    "Photography": ["Digital Photography", "Film Photography", "Archival Pigment Print", "C-Type Print", "Polaroid", "Cyanotype"],
    "Sculpture": ["Bronze", "Marble", "Steel", "Wood", "Ceramic", "Resin", "Glass", "Mixed Media Sculpture"],
    "Drawing": ["Pencil", "Charcoal", "Ink", "Pastel", "Graphite", "Conte Crayon", "Colored Pencil"],
    "Printmaking": ["Screen Print", "Lithograph", "Etching", "Woodcut", "Linocut", "Giclée Print", "Monotype"],
    "Collage": ["Paper Collage", "Mixed Media", "Assemblage", "Decoupage", "Photomontage"],
    "Digital": ["Digital Painting", "Generative Art", "3D Rendering", "Digital Illustration", "AI-Assisted Art", "Vector Art"],
}

# Artwork title fragments for generating realistic titles
TITLE_ADJECTIVES = [
    "Eternal", "Silent", "Golden", "Crimson", "Azure", "Verdant", "Twilight",
    "Luminous", "Distant", "Fragmented", "Hidden", "Radiant", "Whispering",
    "Floating", "Shifting", "Burning", "Frozen", "Ancient", "Emerging", "Vanishing",
    "Celestial", "Nocturnal", "Prismatic", "Untitled", "Vivid", "Serene", "Turbulent",
]

TITLE_NOUNS = [
    "Horizon", "Memory", "Garden", "Reflection", "Dream", "Passage",
    "Landscape", "Portrait", "Form", "Light", "Shadow", "Composition",
    "Study", "Meditation", "Variations", "Encounter", "Fragment", "Echo",
    "Threshold", "Intersection", "Vessel", "Structure", "Surface", "Resonance",
    "Harmony", "Tension", "Solitude", "Awakening", "Descent", "Ascent",
]

TITLE_TEMPLATES = [
    "{adj} {noun}",
    "{noun} #{num}",
    "{adj} {noun} #{num}",
    "{noun} in {color}",
    "{adj} {noun} ({season})",
    "Study of {noun}",
    "Untitled ({adj})",
    "{noun} Series: {roman}",
    "After the {noun}",
    "Composition in {color} and {color2}",
    "Landscape with {noun}",
    "Variations on {noun}",
    "The {adj} {noun}",
    "{noun} at {time}",
]

COLORS = ["Blue", "Red", "Gold", "White", "Black", "Green", "Violet", "Ochre", "Silver", "Indigo", "Amber", "Cerulean"]
SEASONS = ["Spring", "Summer", "Autumn", "Winter"]
TIMES = ["Dawn", "Dusk", "Midnight", "Noon", "Twilight"]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

DESCRIPTIONS = [
    "This piece explores the relationship between {subject_lower} and the human experience, using {medium_lower} to create a {style_lower} composition that invites contemplation.",
    "Inspired by the {subject_lower} of {location}, this {medium_lower} work captures a moment of stillness and beauty. The artist's {style_lower} approach transforms the familiar into something extraordinary.",
    "A striking {style_lower} work in {medium_lower}, this piece reflects the artist's ongoing investigation into {subject_lower}. Rich textures and nuanced color relationships create a compelling visual narrative.",
    "Created in {year}, this {medium_lower} piece is part of the artist's celebrated series exploring {subject_lower}. The {style_lower} composition demonstrates masterful control of the medium.",
    "This luminous {medium_lower} work combines elements of {subject_lower} with a distinctly {style_lower} sensibility. The interplay of color and form creates a powerful emotional resonance.",
    "Drawing on themes of {subject_lower}, this {medium_lower} piece exemplifies the artist's {style_lower} vision. Layered surfaces and subtle tonal shifts reveal new details upon each viewing.",
    "A captivating {style_lower} exploration of {subject_lower}, rendered in {medium_lower}. The work balances dynamic energy with meditative calm, reflecting the artist's mature creative vision.",
    "This {medium_lower} work is a meditation on {subject_lower}, created with the artist's characteristic {style_lower} approach. Delicate marks and bold gestures coexist in a harmonious composition.",
]

REVIEW_TEXTS = [
    "Absolutely stunning piece. The colors are even more vibrant in person.",
    "This artwork is the centerpiece of my living room. Beautifully crafted.",
    "Exceptional quality and the artist clearly has a unique vision.",
    "I've purchased several works from this artist and this is their best yet.",
    "The texture and depth are remarkable. Photos don't do it justice.",
    "A wonderful addition to my collection. Arrived well-packaged and on time.",
    "Bold and thought-provoking. This piece sparks conversation every time.",
    "Elegant and sophisticated. Perfect for my office space.",
    "The scale of this work is impressive. It transforms the entire room.",
    "Beautiful craftsmanship and attention to detail throughout.",
    "Love the interplay of light and shadow in this piece.",
    "A truly original work that defies easy categorization.",
    "The artist's technique is extraordinary. You can feel the energy.",
    "Arrived in perfect condition. The framing quality is excellent.",
    "This piece has a meditative quality that I find deeply calming.",
]

REVIEWER_NAMES = [
    "Sarah M.", "David K.", "Jennifer L.", "Michael R.", "Amanda T.",
    "Robert W.", "Lisa H.", "Christopher P.", "Maria G.", "Daniel F.",
    "Rachel S.", "Andrew B.", "Emma C.", "James N.", "Nicole D.",
    "Patrick O.", "Samantha J.", "William E.", "Laura V.", "Kevin Z.",
]

PLACEHOLDER_COLORS = [
    "E8D5B7", "B7C9E8", "D5E8B7", "E8B7B7", "C9B7E8",
    "B7E8D5", "E8E8B7", "B7B7E8", "E8C9B7", "D5B7E8",
    "B7E8E8", "E8B7D5", "C9E8B7", "B7D5E8", "E8D5D5",
]

COLLECTION_DATA = [
    {
        "title": "Abstract Explorations",
        "description": "A curated selection of abstract artworks that push the boundaries of form, color, and composition. From gestural painting to geometric precision, these works celebrate the power of non-representational art.",
    },
    {
        "title": "Emerging Artists to Watch",
        "description": "Discover the next generation of contemporary artists making waves in the art world. This collection features fresh voices and innovative approaches from talented emerging creators.",
    },
    {
        "title": "Urban Landscapes",
        "description": "The city as subject and inspiration. This collection brings together artworks that capture the energy, architecture, and human drama of urban environments around the world.",
    },
    {
        "title": "The Art of Stillness",
        "description": "Meditative and contemplative works that invite quiet reflection. These pieces create a sense of calm and presence, offering respite from the noise of daily life.",
    },
    {
        "title": "Bold & Colorful",
        "description": "Vibrant, high-energy artworks that make a statement. This collection celebrates bold color choices and dynamic compositions that demand attention.",
    },
    {
        "title": "Nature Reimagined",
        "description": "The natural world through an artistic lens. From photorealistic landscapes to abstract interpretations of organic forms, these works celebrate the beauty and complexity of nature.",
    },
    {
        "title": "Black & White",
        "description": "The power of monochrome. This collection showcases artworks that achieve extraordinary impact through the timeless contrast of black and white.",
    },
    {
        "title": "Affordable Originals Under $1,000",
        "description": "Original artworks at accessible price points. Start or grow your collection with these exceptional pieces from talented artists, all priced under $1,000.",
    },
]


def _generate_title():
    """Generate a realistic artwork title."""
    template = random.choice(TITLE_TEMPLATES)
    return template.format(
        adj=random.choice(TITLE_ADJECTIVES),
        noun=random.choice(TITLE_NOUNS),
        num=random.randint(1, 42),
        color=random.choice(COLORS),
        color2=random.choice(COLORS),
        season=random.choice(SEASONS),
        roman=random.choice(ROMAN),
        time=random.choice(TIMES),
    )


def _generate_description(medium, style, subject, year, location):
    """Generate a realistic artwork description."""
    template = random.choice(DESCRIPTIONS)
    return template.format(
        medium_lower=medium.lower(),
        style_lower=style.lower(),
        subject_lower=subject.lower(),
        year=year,
        location=location,
    )


def _generate_price(category_name, is_original):
    """Generate a realistic price based on category and originality."""
    if not is_original:
        return round(random.uniform(50, 500), 0)
    ranges = {
        "Painting": (800, 45000),
        "Photography": (300, 12000),
        "Sculpture": (1200, 50000),
        "Drawing": (400, 15000),
        "Printmaking": (200, 5000),
        "Collage": (500, 10000),
        "Digital": (300, 8000),
    }
    low, high = ranges.get(category_name, (500, 20000))
    price = random.uniform(low, high)
    # Round to nearest 50 for prices over 1000, nearest 10 otherwise
    if price > 1000:
        return round(price / 50) * 50
    return round(price / 10) * 10


def _generate_dimensions(category_name):
    """Generate realistic dimensions in cm based on category."""
    if category_name == "Sculpture":
        w = round(random.uniform(15, 80), 1)
        h = round(random.uniform(20, 150), 1)
        d = round(random.uniform(15, 60), 1)
        return w, h, d
    if category_name == "Photography":
        sizes = [(40, 60), (50, 70), (60, 90), (80, 120), (100, 150)]
        w, h = random.choice(sizes)
        if random.random() < 0.4:
            w, h = h, w
        return float(w), float(h), None
    # Paintings, Drawings, Prints, Collage, Digital
    w = round(random.uniform(20, 200), 1)
    h = round(random.uniform(20, 200), 1)
    return w, h, None


def _orientation(w, h):
    """Determine orientation from width and height."""
    if w and h:
        ratio = w / h
        if ratio > 1.1:
            return "landscape"
        elif ratio < 0.9:
            return "portrait"
    return "square"


def _placeholder_image(width, height, bg_color, text=""):
    """Generate a placeholder image URL."""
    return f"https://placehold.co/{width}x{height}/{bg_color}/333333?text={text.replace(' ', '+')[:30]}"


def seed_database():
    """Populate the database with seed data."""
    random.seed(42)  # Reproducible data

    # --- Categories ---
    categories = {}
    for cat_data in CATEGORIES:
        cat = Category(**cat_data)
        db.session.add(cat)
        categories[cat_data["name"]] = cat
    db.session.flush()

    # --- Artists ---
    artists = []
    for i, artist_data in enumerate(ARTISTS_DATA):
        joined = datetime.now(timezone.utc) - timedelta(days=random.randint(180, 2500))
        artist = Artist(
            name=artist_data["name"],
            slug=slugify(artist_data["name"]),
            bio=artist_data["bio"],
            location=artist_data["location"],
            profile_image=_placeholder_image(200, 200, "CCCCCC", artist_data["name"].split()[0]),
            joined_date=joined,
            total_sales=random.randint(0, 120),
            followers_count=random.randint(10, 5000),
        )
        db.session.add(artist)
        artists.append(artist)
    db.session.flush()

    # --- Artworks ---
    artworks = []
    # Assign primary categories to artists to keep it somewhat realistic
    # Weight Painting and Photography more heavily as they are the most common
    artist_categories = {}
    cat_names = list(categories.keys())
    cat_weights = [30, 20, 8, 12, 10, 10, 10]  # Painting, Photography, Sculpture, Drawing, Printmaking, Collage, Digital
    for artist in artists:
        primary = categories[random.choices(cat_names, weights=cat_weights, k=1)[0]]
        secondary = categories[random.choices(cat_names, weights=cat_weights, k=1)[0]]
        artist_categories[artist.id] = [primary, secondary]

    for idx in range(85):
        artist = random.choice(artists)
        cat = random.choice(artist_categories[artist.id])
        title = _generate_title()
        mediums = MEDIUMS_BY_CATEGORY.get(cat.name, ["Mixed Media"])
        medium = random.choice(mediums)
        style = random.choice(STYLES)
        subject = random.choice(SUBJECTS)
        year = random.randint(2015, 2025)
        w, h, d = _generate_dimensions(cat.name)
        is_original = random.random() < 0.75
        price = _generate_price(cat.name, is_original)
        color = random.choice(PLACEHOLDER_COLORS)
        orientation = _orientation(w, h)

        img_w, img_h = 600, 600
        if orientation == "landscape":
            img_w, img_h = 800, 600
        elif orientation == "portrait":
            img_w, img_h = 600, 800

        artwork = Artwork(
            title=title,
            slug=slugify(title) + f"-{idx + 1}",
            artist_id=artist.id,
            category_id=cat.id,
            price=price,
            medium=medium,
            style=style,
            subject=subject,
            width_cm=w,
            height_cm=h,
            depth_cm=d,
            orientation=orientation,
            year_created=year,
            description=_generate_description(medium, style, subject, year, artist.location),
            image_url=_placeholder_image(img_w, img_h, color, title.split()[0] if title.split() else "Art"),
            is_original=is_original,
            print_available=random.random() < 0.4,
            views_count=random.randint(50, 15000),
            favorites_count=random.randint(0, 800),
            status=random.choices(["available", "sold"], weights=[85, 15])[0],
            created_at=datetime.now(timezone.utc) - timedelta(days=random.randint(0, 365)),
        )
        db.session.add(artwork)
        artworks.append(artwork)
    db.session.flush()

    # --- Collections ---
    collections = []
    for col_data in COLLECTION_DATA:
        col = Collection(
            title=col_data["title"],
            slug=slugify(col_data["title"]),
            description=col_data["description"],
            cover_image=_placeholder_image(1200, 600, random.choice(PLACEHOLDER_COLORS), col_data["title"].split()[0]),
        )
        db.session.add(col)
        collections.append(col)
    db.session.flush()

    # Assign artworks to collections
    for col in collections:
        sample_size = random.randint(5, 12)
        selected = random.sample(artworks, min(sample_size, len(artworks)))
        for aw in selected:
            col.artworks.append(aw)
    db.session.flush()

    # --- Reviews ---
    reviewed = random.sample(artworks, min(35, len(artworks)))
    for aw in reviewed:
        num_reviews = random.randint(1, 4)
        for _ in range(num_reviews):
            review = Review(
                artwork_id=aw.id,
                user_name=random.choice(REVIEWER_NAMES),
                rating=random.choices([3, 4, 5], weights=[10, 30, 60])[0],
                text=random.choice(REVIEW_TEXTS),
                created_at=datetime.now(timezone.utc) - timedelta(days=random.randint(1, 365)),
            )
            db.session.add(review)

    db.session.commit()
    print(f"Seeded: {len(list(categories))} categories, {len(artists)} artists, "
          f"{len(artworks)} artworks, {len(collections)} collections")


if __name__ == "__main__":
    # Allow running standalone for debugging
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    from app import create_app
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_database()

"""SQLAlchemy models for the Saatchi Art mock application."""

from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Association table for Collection <-> Artwork many-to-many
collection_artworks = db.Table(
    "collection_artworks",
    db.Column("collection_id", db.Integer, db.ForeignKey("collection.id"), primary_key=True),
    db.Column("artwork_id", db.Integer, db.ForeignKey("artwork.id"), primary_key=True),
)


class Category(db.Model):
    """Art category (Painting, Photography, Sculpture, etc.)."""

    __tablename__ = "category"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    slug = db.Column(db.String(100), nullable=False, unique=True, index=True)
    description = db.Column(db.Text, nullable=True)

    artworks = db.relationship("Artwork", backref="category", lazy="dynamic")

    def __repr__(self):
        return f"<Category {self.name}>"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "slug": self.slug,
            "description": self.description,
            "artwork_count": self.artworks.count(),
        }


class Artist(db.Model):
    """Artist profile."""

    __tablename__ = "artist"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False, unique=True, index=True)
    bio = db.Column(db.Text, nullable=True)
    location = db.Column(db.String(200), nullable=True)
    profile_image = db.Column(db.String(500), nullable=True)
    joined_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    total_sales = db.Column(db.Integer, default=0)
    followers_count = db.Column(db.Integer, default=0)

    artworks = db.relationship("Artwork", backref="artist", lazy="dynamic")

    def __repr__(self):
        return f"<Artist {self.name}>"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "slug": self.slug,
            "bio": self.bio,
            "location": self.location,
            "profile_image": self.profile_image,
            "joined_date": self.joined_date.isoformat() if self.joined_date else None,
            "total_sales": self.total_sales,
            "followers_count": self.followers_count,
            "artwork_count": self.artworks.count(),
        }


class Artwork(db.Model):
    """Individual artwork listing."""

    __tablename__ = "artwork"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    slug = db.Column(db.String(300), nullable=False, index=True)
    artist_id = db.Column(db.Integer, db.ForeignKey("artist.id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), nullable=False)
    price = db.Column(db.Float, nullable=False)
    medium = db.Column(db.String(100), nullable=True)
    style = db.Column(db.String(100), nullable=True)
    subject = db.Column(db.String(100), nullable=True)
    width_cm = db.Column(db.Float, nullable=True)
    height_cm = db.Column(db.Float, nullable=True)
    depth_cm = db.Column(db.Float, nullable=True)
    orientation = db.Column(db.String(20), nullable=True)  # portrait, landscape, square
    year_created = db.Column(db.Integer, nullable=True)
    description = db.Column(db.Text, nullable=True)
    image_url = db.Column(db.String(500), nullable=True)
    is_original = db.Column(db.Boolean, default=True)
    print_available = db.Column(db.Boolean, default=False)
    views_count = db.Column(db.Integer, default=0)
    favorites_count = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="available")  # available, sold, reserved
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    reviews = db.relationship("Review", backref="artwork", lazy="dynamic")

    def __repr__(self):
        return f"<Artwork {self.title}>"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "slug": self.slug,
            "artist_id": self.artist_id,
            "artist_name": self.artist.name if self.artist else None,
            "category_id": self.category_id,
            "category_name": self.category.name if self.category else None,
            "price": self.price,
            "medium": self.medium,
            "style": self.style,
            "subject": self.subject,
            "width_cm": self.width_cm,
            "height_cm": self.height_cm,
            "depth_cm": self.depth_cm,
            "orientation": self.orientation,
            "year_created": self.year_created,
            "description": self.description,
            "image_url": self.image_url,
            "is_original": self.is_original,
            "print_available": self.print_available,
            "views_count": self.views_count,
            "favorites_count": self.favorites_count,
            "status": self.status,
        }


class User(db.Model):
    """User account."""

    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(200), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    first_name = db.Column(db.String(100), nullable=True)
    last_name = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"<User {self.email}>"

    @property
    def name(self):
        parts = [self.first_name or "", self.last_name or ""]
        return " ".join(p for p in parts if p) or self.email

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "name": self.name,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class CartItem(db.Model):
    """Shopping cart item."""

    __tablename__ = "cart_item"

    id = db.Column(db.Integer, primary_key=True)
    user_session = db.Column(db.String(100), nullable=False, index=True)
    artwork_id = db.Column(db.Integer, db.ForeignKey("artwork.id"), nullable=False)
    added_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    artwork = db.relationship("Artwork", backref="cart_items")

    def __repr__(self):
        return f"<CartItem user={self.user_session} artwork={self.artwork_id}>"

    def to_dict(self):
        return {
            "id": self.id,
            "user_session": self.user_session,
            "artwork_id": self.artwork_id,
            "artwork": self.artwork.to_dict() if self.artwork else None,
            "added_at": self.added_at.isoformat() if self.added_at else None,
        }


class Favorite(db.Model):
    """Favorited/wishlisted artwork."""

    __tablename__ = "favorite"

    id = db.Column(db.Integer, primary_key=True)
    user_session = db.Column(db.String(100), nullable=False, index=True)
    artwork_id = db.Column(db.Integer, db.ForeignKey("artwork.id"), nullable=False)
    added_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    artwork = db.relationship("Artwork", backref="favorites")

    def __repr__(self):
        return f"<Favorite user={self.user_session} artwork={self.artwork_id}>"

    def to_dict(self):
        return {
            "id": self.id,
            "user_session": self.user_session,
            "artwork_id": self.artwork_id,
            "artwork": self.artwork.to_dict() if self.artwork else None,
            "added_at": self.added_at.isoformat() if self.added_at else None,
        }


class Collection(db.Model):
    """Curated collection of artworks."""

    __tablename__ = "collection"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    slug = db.Column(db.String(300), nullable=False, unique=True, index=True)
    description = db.Column(db.Text, nullable=True)
    cover_image = db.Column(db.String(500), nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    artworks = db.relationship(
        "Artwork", secondary=collection_artworks, backref="collections", lazy="dynamic"
    )

    def __repr__(self):
        return f"<Collection {self.title}>"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "slug": self.slug,
            "description": self.description,
            "cover_image": self.cover_image,
            "artwork_count": self.artworks.count(),
        }


class Review(db.Model):
    """Review/rating for an artwork."""

    __tablename__ = "review"

    id = db.Column(db.Integer, primary_key=True)
    artwork_id = db.Column(db.Integer, db.ForeignKey("artwork.id"), nullable=False)
    user_name = db.Column(db.String(100), nullable=False)
    rating = db.Column(db.Integer, nullable=False)  # 1-5
    text = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"<Review artwork={self.artwork_id} rating={self.rating}>"

    def to_dict(self):
        return {
            "id": self.id,
            "artwork_id": self.artwork_id,
            "user_name": self.user_name,
            "rating": self.rating,
            "text": self.text,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

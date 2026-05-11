"""Main Flask application for Saatchi Art mock."""

import os
import random
import uuid

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from config import config_by_name
from models import (
    Artist,
    Artwork,
    CartItem,
    Category,
    Collection,
    Favorite,
    Review,
    User,
    db,
)
from seed_data import seed_database


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

GRADIENTS = [
    "linear-gradient(135deg, #e8c4a0 0%, #d4956b 50%, #a0674a 100%)",
    "linear-gradient(135deg, #87ceeb 0%, #4682b4 50%, #2c5f7c 100%)",
    "linear-gradient(135deg, #4a4a4a 0%, #7a7a7a 40%, #b0a090 100%)",
    "linear-gradient(135deg, #f5e6d3 0%, #e8d5c0 50%, #d4c4aa 100%)",
    "linear-gradient(135deg, #6b8e23 0%, #9acd32 50%, #c5e17a 100%)",
    "linear-gradient(135deg, #191970 0%, #000080 50%, #4169e1 100%)",
    "linear-gradient(135deg, #dc143c 0%, #ff6347 40%, #ffa07a 100%)",
    "linear-gradient(135deg, #deb887 0%, #c9a96e 50%, #b8956a 100%)",
    "linear-gradient(135deg, #8b008b 0%, #9932cc 50%, #da70d6 100%)",
    "linear-gradient(135deg, #e0e8f0 0%, #c0cdd8 50%, #8fa5b5 100%)",
    "linear-gradient(135deg, #cd5c5c 0%, #b22222 50%, #8b0000 100%)",
    "linear-gradient(135deg, #2e8b57 0%, #3cb371 40%, #66cdaa 100%)",
    "linear-gradient(135deg, #d4a574 0%, #c49464 50%, #a47844 100%)",
    "linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%)",
    "linear-gradient(135deg, #f7dc6f 0%, #f0b27a 50%, #e59866 100%)",
]

COLLECTION_GRADIENTS = [
    "linear-gradient(135deg, #e74c3c 0%, #f39c12 50%, #3498db 100%)",
    "linear-gradient(135deg, #ecf0f1 0%, #bdc3c7 50%, #95a5a6 100%)",
    "linear-gradient(135deg, #27ae60 0%, #2ecc71 30%, #87ceeb 70%, #3498db 100%)",
    "linear-gradient(135deg, #d4a574 0%, #c9956b 50%, #a07044 100%)",
    "linear-gradient(135deg, #2c3e50 0%, #7f8c8d 50%, #ecf0f1 100%)",
    "linear-gradient(135deg, #8e44ad 0%, #3498db 50%, #1abc9c 100%)",
    "linear-gradient(135deg, #2d5016 0%, #4a8c28 50%, #7dce5a 100%)",
    "linear-gradient(135deg, #34495e 0%, #7f8c8d 40%, #f39c12 100%)",
]

PRICE_FILTERS = {
    "under500": (None, 500),
    "500-1000": (500, 1000),
    "1000-2500": (1000, 2500),
    "2500-5000": (2500, 5000),
    "5000-10000": (5000, 10000),
    "over10000": (10000, None),
}

SIZE_FILTERS_INCHES = {
    "small": (None, 16),
    "medium": (16, 40),
    "large": (40, 60),
    "oversized": (60, None),
}


def _artwork_presenter(artwork):
    """Convert an Artwork model instance to a dict suitable for templates."""
    w_in = round(artwork.width_cm / 2.54, 1) if artwork.width_cm else 0
    h_in = round(artwork.height_cm / 2.54, 1) if artwork.height_cm else 0
    dimensions = f"{w_in:.0f} x {h_in:.0f} in" if w_in and h_in else ""
    dimensions_cm = f"{artwork.width_cm:.1f} x {artwork.height_cm:.1f} cm" if artwork.width_cm and artwork.height_cm else ""

    gradient_idx = (artwork.id * 7) % len(GRADIENTS)

    return {
        "id": artwork.id,
        "title": artwork.title,
        "slug": artwork.slug,
        "artist_id": artwork.artist_id,
        "artist_name": artwork.artist.name if artwork.artist else "Unknown Artist",
        "artist_location": artwork.artist.location if artwork.artist else "",
        "artist_bio_short": (artwork.artist.bio[:200] + "...") if artwork.artist and artwork.artist.bio and len(artwork.artist.bio) > 200 else (artwork.artist.bio if artwork.artist else ""),
        "category": artwork.category.name if artwork.category else "",
        "category_slug": artwork.category.slug if artwork.category else "paintings",
        "price": artwork.price,
        "price_display": f"{artwork.price:,.0f}",
        "medium": artwork.medium or "",
        "style": artwork.style or "",
        "subject": artwork.subject or "",
        "dimensions": dimensions,
        "dimensions_cm": dimensions_cm,
        "orientation": artwork.orientation or "",
        "year": artwork.year_created or "",
        "description": artwork.description or "",
        "image_url": artwork.image_url or "",
        "is_original": artwork.is_original,
        "edition": "One of a kind" if artwork.is_original else "Limited edition print",
        "print_available": artwork.print_available,
        "views_count": artwork.views_count,
        "favorites_count": artwork.favorites_count,
        "status": artwork.status,
        "placeholder_gradient": GRADIENTS[gradient_idx],
    }


def _collection_presenter(collection):
    """Convert a Collection model instance to a dict suitable for templates."""
    gradient_idx = (collection.id * 3) % len(COLLECTION_GRADIENTS)
    return {
        "id": collection.id,
        "name": collection.title,
        "title": collection.title,
        "slug": collection.slug,
        "description": collection.description or "",
        "count": collection.artworks.count(),
        "placeholder_gradient": COLLECTION_GRADIENTS[gradient_idx],
    }


def _get_session_id():
    """Get or create session identifier for cart/favorites."""
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return session["session_id"]


def _cart_count():
    """Return current cart item count."""
    sid = session.get("session_id")
    if not sid:
        return 0
    return CartItem.query.filter_by(user_session=sid).count()


def _selected_args(name):
    """Return non-empty repeated query parameter values."""
    return [value for value in request.args.getlist(name) if value]


def _price_range_condition(price_range):
    """Build a SQLAlchemy condition for a named price filter."""
    bounds = PRICE_FILTERS.get(price_range)
    if not bounds:
        return None
    min_price, max_price = bounds
    conditions = []
    if min_price is not None:
        conditions.append(Artwork.price >= min_price)
    if max_price is not None:
        conditions.append(Artwork.price <= max_price)
    return db.and_(*conditions) if conditions else None


def _size_range_condition(size_range):
    """Build a condition using the largest artwork side measured in inches."""
    bounds = SIZE_FILTERS_INCHES.get(size_range)
    if not bounds:
        return None
    min_inches, max_inches = bounds
    min_cm = min_inches * 2.54 if min_inches is not None else None
    max_cm = max_inches * 2.54 if max_inches is not None else None

    conditions = []
    if min_cm is not None:
        conditions.append(db.or_(Artwork.width_cm >= min_cm, Artwork.height_cm >= min_cm))
    if max_cm is not None:
        conditions.append(db.and_(Artwork.width_cm <= max_cm, Artwork.height_cm <= max_cm))
    return db.and_(*conditions) if conditions else None


# ---------------------------------------------------------------------------
# App Factory
# ---------------------------------------------------------------------------


def create_app(config_name=None):
    """Create and configure the Flask application."""
    if config_name is None:
        config_name = os.environ.get("FLASK_CONFIG", "development")

    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    # Ensure instance folder exists
    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)

    db.init_app(app)

    with app.app_context():
        db.create_all()
        # Seed if empty
        if Category.query.count() == 0:
            seed_database()

    # -----------------------------------------------------------------------
    # Context Processors
    # -----------------------------------------------------------------------

    @app.context_processor
    def inject_globals():
        return {
            "cart_count": _cart_count(),
            "active_nav": "",
        }

    # -----------------------------------------------------------------------
    # Routes
    # -----------------------------------------------------------------------

    # --- Homepage ---
    @app.route("/")
    def index():
        trending = Artwork.query.filter_by(status="available").order_by(
            Artwork.views_count.desc()
        ).limit(8).all()
        new = Artwork.query.filter_by(status="available").order_by(
            Artwork.created_at.desc()
        ).limit(4).all()
        collections = Collection.query.limit(3).all()

        return render_template(
            "index.html",
            trending_artworks=[_artwork_presenter(a) for a in trending],
            new_artworks=[_artwork_presenter(a) for a in new],
            curated_collections=[_collection_presenter(c) for c in collections],
            hero={
                "title": "Discover Original Art From Leading Artists",
                "subtitle": "Explore over 1.6 million original paintings, photographs, sculptures and more from artists around the world.",
            },
        )

    # --- Category pages ---
    @app.route("/paintings")
    @app.route("/photography")
    @app.route("/sculpture")
    @app.route("/drawings")
    @app.route("/prints")
    @app.route("/collage")
    @app.route("/digital")
    @app.route("/all")
    @app.route("/<slug>")
    def category(slug=None):
        if slug is None:
            slug = request.path.lstrip("/")

        page = request.args.get("page", 1, type=int)
        per_page = app.config.get("ITEMS_PER_PAGE", 24)

        cat = Category.query.filter_by(slug=slug).first()

        query = Artwork.query.filter_by(status="available")
        if cat:
            query = query.filter_by(category_id=cat.id)

        # Sorting
        sort = request.args.get("sort", "newest")
        if sort == "price-low":
            query = query.order_by(Artwork.price.asc())
        elif sort == "price-high":
            query = query.order_by(Artwork.price.desc())
        elif sort == "popular":
            query = query.order_by(Artwork.views_count.desc())
        else:
            query = query.order_by(Artwork.created_at.desc())

        # Filtering
        medium_filter = request.args.get("medium")
        if medium_filter:
            query = query.filter(Artwork.medium.ilike(f"%{medium_filter}%"))

        style_filter = request.args.get("style")
        if style_filter:
            query = query.filter(Artwork.style.ilike(f"%{style_filter}%"))

        orientation_filter = request.args.get("orientation")
        if orientation_filter:
            query = query.filter_by(orientation=orientation_filter)

        min_price = request.args.get("min_price", type=float)
        max_price = request.args.get("max_price", type=float)
        if min_price is not None:
            query = query.filter(Artwork.price >= min_price)
        if max_price is not None:
            query = query.filter(Artwork.price <= max_price)

        total_count = query.count()
        total_pages = max(1, (total_count + per_page - 1) // per_page)
        artworks = query.offset((page - 1) * per_page).limit(per_page).all()

        # Build active filters list
        active_filters = []
        if medium_filter:
            active_filters.append({"label": f"Medium: {medium_filter}"})
        if style_filter:
            active_filters.append({"label": f"Style: {style_filter}"})
        if orientation_filter:
            active_filters.append({"label": f"Orientation: {orientation_filter}"})
        if min_price:
            active_filters.append({"label": f"Min: ${min_price:,.0f}"})
        if max_price:
            active_filters.append({"label": f"Max: ${max_price:,.0f}"})

        cat_data = {"name": cat.name if cat else "All Artworks", "slug": slug}

        return render_template(
            "category.html",
            category=cat_data,
            artworks=[_artwork_presenter(a) for a in artworks],
            total_count=f"{total_count:,}",
            current_page=page,
            total_pages=total_pages,
            active_filters=active_filters,
            active_nav=slug,
        )

    # --- Artwork Detail ---
    @app.route("/art/<int:artwork_id>")
    @app.route("/art/<int:artwork_id>/<slug>")
    def artwork_detail(artwork_id, slug=None):
        artwork_obj = Artwork.query.get_or_404(artwork_id)

        # Increment view count
        artwork_obj.views_count = (artwork_obj.views_count or 0) + 1
        db.session.commit()

        artwork = _artwork_presenter(artwork_obj)

        # More by artist
        more = Artwork.query.filter(
            Artwork.artist_id == artwork_obj.artist_id,
            Artwork.id != artwork_obj.id,
            Artwork.status == "available",
        ).limit(4).all()

        # Similar artworks (same category, different artist)
        similar = Artwork.query.filter(
            Artwork.category_id == artwork_obj.category_id,
            Artwork.artist_id != artwork_obj.artist_id,
            Artwork.status == "available",
        ).order_by(Artwork.views_count.desc()).limit(4).all()

        # Reviews
        reviews = Review.query.filter_by(artwork_id=artwork_id).order_by(
            Review.created_at.desc()
        ).all()

        return render_template(
            "artwork_detail.html",
            artwork=artwork,
            more_by_artist=[_artwork_presenter(a) for a in more],
            similar_artworks=[_artwork_presenter(a) for a in similar],
            reviews=[r.to_dict() for r in reviews],
        )

    # --- Artist Profile ---
    @app.route("/artist/<int:artist_id>")
    @app.route("/artist/<int:artist_id>/<slug>")
    def artist_profile(artist_id, slug=None):
        artist_obj = Artist.query.get_or_404(artist_id)

        page = request.args.get("page", 1, type=int)
        per_page = app.config.get("ITEMS_PER_PAGE", 24)

        artworks_query = Artwork.query.filter_by(artist_id=artist_id)

        sort = request.args.get("sort", "newest")
        if sort == "price-low":
            artworks_query = artworks_query.order_by(Artwork.price.asc())
        elif sort == "price-high":
            artworks_query = artworks_query.order_by(Artwork.price.desc())
        elif sort == "popular":
            artworks_query = artworks_query.order_by(Artwork.views_count.desc())
        else:
            artworks_query = artworks_query.order_by(Artwork.created_at.desc())

        artwork_count = artworks_query.count()
        artworks = artworks_query.offset((page - 1) * per_page).limit(per_page).all()

        artist = {
            "id": artist_obj.id,
            "name": artist_obj.name,
            "slug": artist_obj.slug,
            "bio": artist_obj.bio or "",
            "location": artist_obj.location or "",
            "profile_image": artist_obj.profile_image or "",
            "artwork_count": artwork_count,
            "sales_count": artist_obj.total_sales or 0,
            "followers_count": _format_count(artist_obj.followers_count or 0),
        }

        return render_template(
            "artist_profile.html",
            artist=artist,
            artworks=[_artwork_presenter(a) for a in artworks],
        )

    # --- Search ---
    @app.route("/search")
    def search_results():
        q = request.args.get("q", "").strip()
        page = request.args.get("page", 1, type=int)
        per_page = app.config.get("ITEMS_PER_PAGE", 24)

        query = Artwork.query.filter_by(status="available")

        if q:
            search_term = f"%{q}%"
            query = query.filter(
                db.or_(
                    Artwork.title.ilike(search_term),
                    Artwork.medium.ilike(search_term),
                    Artwork.style.ilike(search_term),
                    Artwork.subject.ilike(search_term),
                    Artwork.description.ilike(search_term),
                )
            )

        # Apply additional search filters
        category_filters = _selected_args("category")
        if category_filters:
            category_ids = [
                category.id
                for category in Category.query.filter(Category.slug.in_(category_filters)).all()
            ]
            if category_ids:
                query = query.filter(Artwork.category_id.in_(category_ids))

        min_price = request.args.get("min_price", type=float)
        max_price = request.args.get("max_price", type=float)
        if min_price is not None:
            query = query.filter(Artwork.price >= min_price)
        if max_price is not None:
            query = query.filter(Artwork.price <= max_price)

        price_filters = _selected_args("price")
        price_conditions = [
            condition for condition in (_price_range_condition(value) for value in price_filters)
            if condition is not None
        ]
        if price_conditions:
            query = query.filter(db.or_(*price_conditions))

        medium_filters = _selected_args("medium")
        if medium_filters:
            query = query.filter(db.or_(*[
                Artwork.medium.ilike(f"%{medium_filter}%")
                for medium_filter in medium_filters
            ]))

        style_filter = request.args.get("style")
        if style_filter:
            query = query.filter(Artwork.style.ilike(f"%{style_filter}%"))

        orientation_filter = request.args.get("orientation")
        if orientation_filter:
            query = query.filter_by(orientation=orientation_filter)

        size_filters = _selected_args("size")
        size_conditions = [
            condition for condition in (_size_range_condition(value) for value in size_filters)
            if condition is not None
        ]
        if size_conditions:
            query = query.filter(db.or_(*size_conditions))

        # Sorting
        sort = request.args.get("sort", "relevance")
        if sort == "price-low":
            query = query.order_by(Artwork.price.asc())
        elif sort == "price-high":
            query = query.order_by(Artwork.price.desc())
        elif sort == "newest":
            query = query.order_by(Artwork.created_at.desc())
        else:
            query = query.order_by(Artwork.views_count.desc())

        result_count = query.count()
        results = query.offset((page - 1) * per_page).limit(per_page).all()

        return render_template(
            "search_results.html",
            query=q,
            results=[_artwork_presenter(a) for a in results] if (q or results) else None,
            result_count=f"{result_count:,}",
            selected_filters={
                "category": set(category_filters),
                "price": set(price_filters),
                "medium": set(medium_filters),
                "size": set(size_filters),
                "sort": sort,
            },
        )

    # --- Cart ---
    @app.route("/cart")
    def cart():
        sid = _get_session_id()
        items = CartItem.query.filter_by(user_session=sid).order_by(CartItem.added_at.desc()).all()

        cart_items = []
        for item in items:
            aw = item.artwork
            if aw:
                presenter = _artwork_presenter(aw)
                presenter["cart_item_id"] = item.id
                cart_items.append(presenter)

        subtotal = sum(item.artwork.price for item in items if item.artwork)
        shipping = "Free" if subtotal >= 1000 else "$50"
        total = subtotal

        return render_template(
            "cart.html",
            cart_items=cart_items if cart_items else [],
            subtotal=f"{subtotal:,.0f}",
            shipping=shipping,
            total=f"{total:,.0f}",
        )

    @app.route("/cart/add/<int:artwork_id>", methods=["POST"])
    def cart_add(artwork_id):
        sid = _get_session_id()
        artwork = Artwork.query.get_or_404(artwork_id)

        # Check if already in cart
        existing = CartItem.query.filter_by(user_session=sid, artwork_id=artwork_id).first()
        if not existing:
            cart_item = CartItem(user_session=sid, artwork_id=artwork_id)
            db.session.add(cart_item)
            db.session.commit()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify({"success": True, "cart_count": _cart_count()})
        return redirect(url_for("cart"))

    @app.route("/cart/remove/<int:item_id>", methods=["POST"])
    def cart_remove(item_id):
        sid = _get_session_id()
        item = CartItem.query.filter_by(id=item_id, user_session=sid).first_or_404()
        db.session.delete(item)
        db.session.commit()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify({"success": True, "cart_count": _cart_count()})
        return redirect(url_for("cart"))

    # --- Favorites ---
    @app.route("/favorites")
    def favorites():
        sid = _get_session_id()
        favs = Favorite.query.filter_by(user_session=sid).order_by(Favorite.added_at.desc()).all()

        if favs:
            fav_artworks = []
            for fav in favs:
                if fav.artwork:
                    fav_artworks.append(_artwork_presenter(fav.artwork))
            return render_template(
                "favorites.html",
                favorites=fav_artworks,
                favorites_count=len(fav_artworks),
            )

        return render_template(
            "favorites.html",
            favorites=[],
            favorites_count=0,
            show_empty=True,
        )

    @app.route("/favorites/add/<int:artwork_id>", methods=["POST"])
    def favorites_add(artwork_id):
        sid = _get_session_id()
        artwork = Artwork.query.get_or_404(artwork_id)

        existing = Favorite.query.filter_by(user_session=sid, artwork_id=artwork_id).first()
        if not existing:
            fav = Favorite(user_session=sid, artwork_id=artwork_id)
            db.session.add(fav)
            artwork.favorites_count = (artwork.favorites_count or 0) + 1
            db.session.commit()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify({"success": True, "favorites_count": artwork.favorites_count})
        return redirect(url_for("favorites"))

    @app.route("/favorites/remove/<int:artwork_id>", methods=["POST"])
    def favorites_remove(artwork_id):
        sid = _get_session_id()
        fav = Favorite.query.filter_by(user_session=sid, artwork_id=artwork_id).first_or_404()
        artwork = fav.artwork
        db.session.delete(fav)
        if artwork:
            artwork.favorites_count = max(0, (artwork.favorites_count or 1) - 1)
        db.session.commit()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify({"success": True})
        return redirect(url_for("favorites"))

    # --- Collections ---
    @app.route("/collections")
    def collections():
        all_collections = Collection.query.all()
        featured = all_collections[0] if all_collections else None

        return render_template(
            "collections.html",
            collections=[_collection_presenter(c) for c in all_collections],
            featured_collection=_collection_presenter(featured) if featured else None,
        )

    @app.route("/collections/<int:collection_id>")
    @app.route("/collections/<int:collection_id>/<slug>")
    def collection_detail(collection_id, slug=None):
        col = Collection.query.get_or_404(collection_id)
        artworks = col.artworks.all()

        collection_data = _collection_presenter(col)

        return render_template(
            "collection_detail.html",
            collection=collection_data,
            artworks=[_artwork_presenter(a) for a in artworks],
        )

    # --- Authentication ---
    @app.route("/account/login", methods=["GET", "POST"])
    def login():
        error = None
        if request.method == "POST":
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")

            user = User.query.filter_by(email=email).first()
            if user and check_password_hash(user.password_hash, password):
                session["user_id"] = user.id
                session["user_email"] = user.email
                session["user_name"] = user.name
                return redirect(url_for("profile"))
            else:
                error = "Invalid email or password. Please try again."

        return render_template("login.html", error=error)

    @app.route("/account/register", methods=["GET", "POST"])
    def register():
        error = None
        if request.method == "POST":
            first_name = request.form.get("first_name", "").strip()
            last_name = request.form.get("last_name", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")

            if not email or not password:
                error = "Email and password are required."
            elif User.query.filter_by(email=email).first():
                error = "An account with this email already exists."
            else:
                user = User(
                    email=email,
                    password_hash=generate_password_hash(password),
                    first_name=first_name,
                    last_name=last_name,
                )
                db.session.add(user)
                db.session.commit()
                session["user_id"] = user.id
                session["user_email"] = user.email
                session["user_name"] = user.name
                return redirect(url_for("profile"))

        return render_template("register.html", error=error)

    @app.route("/account/profile")
    def profile():
        user_data = None
        if "user_id" in session:
            user = User.query.get(session["user_id"])
            if user:
                user_data = {
                    "name": user.name,
                    "email": user.email,
                    "first_name": user.first_name or "",
                    "last_name": user.last_name or "",
                    "phone": "",
                }
        return render_template("profile.html", user=user_data)

    # --- Static pages ---
    @app.route("/art-advisory")
    def art_advisory():
        return render_template("art_advisory.html")

    @app.route("/about")
    def about():
        return render_template("about.html")

    # -----------------------------------------------------------------------
    # Environment/Admin routes
    # -----------------------------------------------------------------------

    @app.route("/env/reset", methods=["POST"])
    def env_reset():
        """Reset the database and re-seed."""
        db.drop_all()
        db.create_all()
        seed_database()
        # Clear session
        session.clear()
        return jsonify({"success": True, "message": "Database reset and re-seeded."})

    @app.route("/env/state", methods=["GET"])
    def env_state():
        """Return current application state as JSON."""
        sid = session.get("session_id")
        cart_items = []
        favorites_list = []
        if sid:
            cart_items = [ci.to_dict() for ci in CartItem.query.filter_by(user_session=sid).all()]
            favorites_list = [f.to_dict() for f in Favorite.query.filter_by(user_session=sid).all()]

        user_data = None
        if "user_id" in session:
            user = User.query.get(session["user_id"])
            if user:
                user_data = user.to_dict()

        return jsonify({
            "session_id": sid,
            "user": user_data,
            "cart_items": cart_items,
            "cart_count": len(cart_items),
            "favorites": favorites_list,
            "favorites_count": len(favorites_list),
            "stats": {
                "categories": Category.query.count(),
                "artists": Artist.query.count(),
                "artworks": Artwork.query.count(),
                "collections": Collection.query.count(),
                "reviews": Review.query.count(),
                "users": User.query.count(),
            },
        })

    @app.route("/env/set_user", methods=["POST"])
    def env_set_user():
        """Set user session (for testing). Accepts JSON with user_id or email."""
        data = request.get_json(silent=True) or {}
        user = None

        if "user_id" in data:
            user = User.query.get(data["user_id"])
        elif "email" in data:
            user = User.query.filter_by(email=data["email"]).first()

        if user:
            session["user_id"] = user.id
            session["user_email"] = user.email
            session["user_name"] = user.name
            return jsonify({"success": True, "user": user.to_dict()})
        else:
            return jsonify({"success": False, "error": "User not found."}), 404

    return app


# ---------------------------------------------------------------------------
# Utilities
# ---------------------------------------------------------------------------


def _format_count(count):
    """Format a number for display (e.g. 2100 -> '2.1K')."""
    if count >= 1000:
        return f"{count / 1000:.1f}K"
    return str(count)


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)

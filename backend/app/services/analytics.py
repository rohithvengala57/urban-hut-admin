from sqlalchemy import text
from sqlalchemy.orm import Session


def one(db: Session, sql: str):
    row = db.execute(text(sql)).mappings().first()
    return dict(row) if row else {}


def all_rows(db: Session, sql: str):
    return [dict(r) for r in db.execute(text(sql)).mappings().all()]


def get_overview_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          (SELECT COUNT(*) FROM users) AS total_users,
          (SELECT COUNT(*) FROM listings WHERE status = 'active') AS active_listings,
          (SELECT COUNT(*) FROM households) AS total_households,
          (SELECT COUNT(*) FROM chat_messages) AS total_messages,
          (SELECT COUNT(*) FROM listing_inquiries) AS total_interests
        """,
    )


def get_user_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          COUNT(*) AS total_users,
          COUNT(*) FILTER (WHERE is_verified = true) AS verified_users,
          COUNT(*) FILTER (WHERE status = 'active') AS active_users
        FROM users
        """,
    )


def get_listing_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          COUNT(*) AS total_listings,
          COUNT(*) FILTER (WHERE status = 'active') AS active_listings,
          COALESCE(SUM(view_count), 0) AS total_views,
          COALESCE(AVG(rent), 0) AS avg_rent
        FROM listings
        """,
    )


def get_household_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          COUNT(*) AS total_households,
          COALESCE(AVG(member_count), 0) AS avg_member_count
        FROM households
        """,
    )


def get_engagement_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          (SELECT COUNT(*) FROM chat_messages) AS total_messages,
          (SELECT COUNT(*) FROM listing_inquiries) AS total_interests
        """,
    )


def get_funnel_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          COALESCE((SELECT COUNT(*) FROM telemetry_events WHERE event_name = 'search_performed'), 0) AS searches,
          COALESCE((SELECT COUNT(*) FROM listing_inquiries), 0) AS interests,
          COALESCE((SELECT COUNT(*) FROM matches WHERE status = 'closed'), 0) AS closes
        """,
    )


def get_revenue_metrics(db: Session):
    return one(
        db,
        """
        SELECT
          COALESCE(SUM(amount), 0) AS mrr,
          COALESCE(AVG(amount), 0) AS arpu
        FROM subscriptions
        WHERE status = 'active'
        """,
    )


def get_geo_metrics(db: Session):
    return all_rows(
        db,
        """
        SELECT city, COUNT(*) AS users
        FROM users
        WHERE city IS NOT NULL
        GROUP BY city
        ORDER BY users DESC
        LIMIT 20
        """,
    )

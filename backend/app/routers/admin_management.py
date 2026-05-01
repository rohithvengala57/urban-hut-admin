from fastapi import APIRouter, Depends, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.middleware.auth import admin_auth
from app.services.audit import log_admin_action

router = APIRouter(prefix="/admin", tags=["admin-management"], dependencies=[Depends(admin_auth)])


@router.get("/users")
def list_users(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, email, full_name, city, status, is_verified, created_at
            FROM users
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}


@router.get("/users/{user_id}")
def get_user(user_id: str, db: Session = Depends(get_db)):
    row = db.execute(
        text(
            """
            SELECT id, email, full_name, city, status, is_verified, created_at, updated_at
            FROM users
            WHERE id = :user_id
            """
        ),
        {"user_id": user_id},
    ).mappings().first()
    return dict(row) if row else {"error": "User not found"}


@router.post("/users/{user_id}/suspend")
def suspend_user(user_id: str, db: Session = Depends(get_db)):
    db.execute(text("UPDATE users SET status = 'suspended' WHERE id = :user_id"), {"user_id": user_id})
    db.commit()
    log_admin_action(db, actor="admin", action="suspend_user", target_type="user", target_id=user_id)
    return {"ok": True, "user_id": user_id, "status": "suspended"}


@router.post("/users/{user_id}/verify")
def verify_user(user_id: str, db: Session = Depends(get_db)):
    db.execute(text("UPDATE users SET is_verified = true WHERE id = :user_id"), {"user_id": user_id})
    db.commit()
    log_admin_action(db, actor="admin", action="verify_user", target_type="user", target_id=user_id)
    return {"ok": True, "user_id": user_id, "is_verified": True}


@router.get("/listings")
def list_listings(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, owner_id, title, city, status, rent, view_count, created_at
            FROM listings
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}


@router.post("/listings/{listing_id}/approve")
def approve_listing(listing_id: str, db: Session = Depends(get_db)):
    db.execute(text("UPDATE listings SET status = 'active' WHERE id = :listing_id"), {"listing_id": listing_id})
    db.commit()
    log_admin_action(db, actor="admin", action="approve_listing", target_type="listing", target_id=listing_id)
    return {"ok": True, "listing_id": listing_id, "status": "active"}


@router.post("/listings/{listing_id}/flag")
def flag_listing(listing_id: str, db: Session = Depends(get_db)):
    db.execute(text("UPDATE listings SET status = 'flagged' WHERE id = :listing_id"), {"listing_id": listing_id})
    db.commit()
    log_admin_action(db, actor="admin", action="flag_listing", target_type="listing", target_id=listing_id)
    return {"ok": True, "listing_id": listing_id, "status": "flagged"}


@router.get("/households")
def list_households(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, name, city, member_count, created_at
            FROM households
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}


@router.get("/interests")
def list_interests(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, listing_id, user_id, status, created_at
            FROM listing_inquiries
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}


@router.get("/messages")
def list_messages(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, sender_id, receiver_id, created_at, LEFT(message, 120) AS preview
            FROM chat_messages
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}


@router.get("/reports")
def list_reports(limit: int = Query(default=50, ge=1, le=500), db: Session = Depends(get_db)):
    rows = db.execute(
        text(
            """
            SELECT id, report_type, target_id, status, created_at
            FROM moderation_reports
            ORDER BY created_at DESC
            LIMIT :limit
            """
        ),
        {"limit": limit},
    ).mappings().all()
    return {"items": [dict(r) for r in rows]}

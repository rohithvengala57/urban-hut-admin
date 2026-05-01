from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.middleware.auth import admin_auth
from app.services import analytics

router = APIRouter(prefix="/analytics", tags=["analytics"], dependencies=[Depends(admin_auth)])


@router.get("/overview")
def overview(db: Session = Depends(get_db)):
    return analytics.get_overview_metrics(db)


@router.get("/users")
def users(db: Session = Depends(get_db)):
    return analytics.get_user_metrics(db)


@router.get("/listings")
def listings(db: Session = Depends(get_db)):
    return analytics.get_listing_metrics(db)


@router.get("/households")
def households(db: Session = Depends(get_db)):
    return analytics.get_household_metrics(db)


@router.get("/engagement")
def engagement(db: Session = Depends(get_db)):
    return analytics.get_engagement_metrics(db)


@router.get("/funnel")
def funnel(db: Session = Depends(get_db)):
    return analytics.get_funnel_metrics(db)


@router.get("/revenue")
def revenue(db: Session = Depends(get_db)):
    return analytics.get_revenue_metrics(db)


@router.get("/geography")
def geography(db: Session = Depends(get_db)):
    return {"cities": analytics.get_geo_metrics(db)}

from sqlalchemy.orm import Session
from sqlalchemy import select

def maj_statut_prospect(db: Session, prospect_id: int, nouveau_statut: str):
       if prospect:
        prospect.statut_funnel = nouveau_statut
        db.commit()
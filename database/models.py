from datetime import datetime
from typing import List, Optional


class Message(Base):
    """La Mémoire : Historique des conversations pour l'IA"""
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    prospect_id: Mapped[int] = mapped_column(ForeignKey("prospects.id"))
    
    # 'user' (le prospect a parlé) ou 'assistant' (ton compte IG a parlé)
    role: Mapped[str] = mapped_column(String(20)) 
    
    contenu: Mapped[str] = mapped_column(Text)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relation
    prospect: Mapped["Prospect"] = relationship(back_populates="messages")
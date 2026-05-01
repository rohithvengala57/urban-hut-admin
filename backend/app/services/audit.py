from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session


def log_admin_action(
    db: Session,
    *,
    actor: str,
    action: str,
    target_type: str,
    target_id: str,
    metadata: str | None = None,
) -> None:
    """Best-effort audit insert. If table doesn't exist yet, ignore insert errors."""
    try:
        db.execute(
            text(
                """
                INSERT INTO admin_audit_logs (
                    actor,
                    action,
                    target_type,
                    target_id,
                    metadata,
                    created_at
                ) VALUES (
                    :actor,
                    :action,
                    :target_type,
                    :target_id,
                    :metadata,
                    :created_at
                )
                """
            ),
            {
                "actor": actor,
                "action": action,
                "target_type": target_type,
                "target_id": target_id,
                "metadata": metadata,
                "created_at": datetime.now(timezone.utc),
            },
        )
        db.commit()
    except Exception:
        db.rollback()

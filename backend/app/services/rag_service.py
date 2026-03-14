from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.knowledge_base import KnowledgeBaseDocument


class RagService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def search_context(
        self, team_name: str, query_embedding: list[float], top_k: int = 3
    ) -> list[str]:
        sql = text(
            """
            SELECT content
            FROM knowledge_base
            WHERE team_name = :team_name AND embedding IS NOT NULL
            ORDER BY embedding <-> :embedding
            LIMIT :top_k
            """
        )
        rows = self.db.execute(
            sql, {"team_name": team_name, "embedding": query_embedding, "top_k": top_k}
        ).fetchall()
        return [row[0] for row in rows]

    def add_document(
        self,
        owner_id: int,
        team_name: str,
        title: str,
        content: str,
        object_key: str | None = None,
    ) -> None:
        self.db.add(
            KnowledgeBaseDocument(
                owner_id=owner_id,
                team_name=team_name,
                title=title,
                content=content,
                object_key=object_key,
            )
        )
        self.db.commit()

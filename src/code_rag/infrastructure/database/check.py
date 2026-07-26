import asyncio

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from code_rag.infrastructure.database.event_loop import (
    create_compatible_event_loop,
)
from code_rag.infrastructure.database.session import engine


async def check_database_connection() -> int:
    try:
        async with engine.connect() as connection:
            database_version_result = await connection.execute(
                text("SELECT version()")
            )
            database_version = database_version_result.scalar_one()

            vector_version_result = await connection.execute(
                text(
                    """
                    SELECT extversion
                    FROM pg_extension
                    WHERE extname = 'vector'
                    """
                )
            )
            vector_version = vector_version_result.scalar_one_or_none()

        print("PostgreSQL connection successful.")
        print(f"Database version: {database_version}")

        if vector_version is None:
            print(
                "The pgvector extension is not enabled yet. "
                "Run the Alembic migration."
            )
        else:
            print(f"pgvector extension version: {vector_version}")

        return 0

    except SQLAlchemyError as error:
        print(f"Database connection failed: {error}")
        return 1

    finally:
        await engine.dispose()


def main() -> None:
    exit_code = asyncio.run(
        check_database_connection(),
        loop_factory=create_compatible_event_loop,
    )

    raise SystemExit(exit_code)


if __name__ == "__main__":
    main()
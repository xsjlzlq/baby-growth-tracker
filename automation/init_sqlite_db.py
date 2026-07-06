import os
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    api_dir = repo_root / "baby_growth_api"

    os.chdir(api_dir)
    sys.path.insert(0, str(api_dir))

    from app.core.database import Base, engine  # noqa: WPS433
    import app.models  # noqa: F401,WPS433

    uploads_dir = api_dir / "uploads" / "photos"
    uploads_dir.mkdir(parents=True, exist_ok=True)

    Base.metadata.create_all(bind=engine)
    print(f"Initialized database: {os.environ.get('SQLALCHEMY_DATABASE_URI')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

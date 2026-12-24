"""Point DVC at the Azure folder that the environment names.

This repository is public, so the names of the storage account, the container and the
folder stay out of it, as the token does. The container and the folder go into
``.dvc/config.local``, which git ignores; DVC reads the account and the token from the
environment by itself. ``pixi run data-push`` and ``pixi run data-pull`` run this first.

Never run ``dvc gc --cloud``: it would delete what geobench tracks in the same store.
"""

from __future__ import annotations

import os
import subprocess
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import parse_qs

import cyclopts
from loguru import logger


REPOSITORY = Path(__file__).resolve().parent.parent
REMOTE = "azure"
CONTAINER = "AZURE_STORAGE_CONTAINER"
FOLDER = "AZURE_STORAGE_FOLDER"
# Without a token DVC tries every other Azure login in turn, for minutes.
REQUIRED = ("AZURE_STORAGE_ACCOUNT", "AZURE_STORAGE_SAS_TOKEN", CONTAINER, FOLDER)

app = cyclopts.App()


def _expiry(token: str) -> datetime | None:
    """When a shared access token stops working: its ``se`` field, if it has one."""
    ends = parse_qs(token.lstrip("?")).get("se")
    if not ends:
        return None
    moment = datetime.fromisoformat(ends[0])
    return moment if moment.tzinfo else moment.replace(tzinfo=UTC)


def remote_url(environment: Mapping[str, str], now: datetime | None = None) -> str:
    """The address of the DVC store, ``geobench/dvc`` in the folder named.

    It is geobench's store: the Gallery's pictures are drawn and tracked there already,
    and DVC keeps one copy of a file however many repositories track it.

    Raises:
        ValueError: If a variable is missing or empty, or the token has expired; the
            message says which.
    """
    missing = [name for name in REQUIRED if not environment.get(name, "").strip("/ ")]
    if missing:
        raise ValueError(f"set {', '.join(missing)} to reach the data on Azure")
    ends = _expiry(environment["AZURE_STORAGE_SAS_TOKEN"])
    if ends is not None and ends <= (now or datetime.now(UTC)):
        raise ValueError(
            f"AZURE_STORAGE_SAS_TOKEN expired on {ends:%d %B %Y}: replace it"
        )
    container, folder = (environment[name].strip("/ ") for name in (CONTAINER, FOLDER))
    return f"azure://{container}/{folder}/geobench/dvc"


@app.default
def write(repository: Path = REPOSITORY) -> None:
    """Write the remote into ``.dvc/config.local`` as DVC's default."""
    try:
        url = remote_url(os.environ)
    except ValueError as error:
        logger.error(error)
        raise SystemExit(1) from None
    command = ["dvc", "remote", "add", "--quiet", "--local", "--force", "--default"]
    subprocess.run([*command, REMOTE, url], cwd=repository, check=True)


if __name__ == "__main__":
    app()

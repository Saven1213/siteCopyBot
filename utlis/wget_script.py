from pathlib import Path
import asyncio
import shutil
from aiogram.types import FSInputFile

BASE_DIR = Path(__file__).resolve().parent.parent
SITES_DIR = BASE_DIR / "sites"
SITES_DIR.mkdir(exist_ok=True)


async def copy_site(url: str, tg_id: int) -> Path:
    user_dir = SITES_DIR / f"{tg_id}-site"
    user_dir.mkdir(exist_ok=True)

    cmd = [
        "wget",

        # 🔐 ограничения
        "--quota=50m",
        "--timeout=10",
        "--wait=1",
        "--limit-rate=500k",

        # 🪞 зеркалирование
        "--mirror",
        "--page-requisites",
        "--convert-links",
        "--adjust-extension",
        "--no-parent",
        "--no-use-server-timestamps",

        # 📂 куда сохранять
        "-P", str(user_dir),

        # 🌐 сайт
        url
    ]

    process = await asyncio.create_subprocess_exec(
        *cmd,
        stdout=asyncio.subprocess.DEVNULL,
        stderr=asyncio.subprocess.PIPE
    )

    _, stderr = await process.communicate()

    if process.returncode not in (0, 8):
        raise RuntimeError(stderr.decode(errors="ignore"))

    return user_dir

def zip_site(folder: Path) -> Path:
    zip_path = folder.with_suffix(".zip")

    shutil.make_archive(
        base_name=str(zip_path.with_suffix("")),
        format="zip",
        root_dir=folder
    )

    return zip_path


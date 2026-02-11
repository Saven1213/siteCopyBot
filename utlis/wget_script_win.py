import asyncio
from pathlib import Path
import shutil
import logging
import aiohttp

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


# WIN_BASE_DIR = Path("C:/Users/andre/PycharmProjects/copySiteBot")
SITES_DIR = Path("/app/sites")
# SITES_DIR = WIN_BASE_DIR / "sites"
SITES_DIR.mkdir(exist_ok=True)




async def copy_site(url: str, tg_id: int):
    user_dir = SITES_DIR / f"{tg_id}-site"
    user_dir.mkdir(exist_ok=True)

    # logger.info(f"[COPY] Start copying {url}")
    # logger.info(f"[COPY] Target dir: {user_dir}")

    async with aiohttp.ClientSession() as session:
        async with session.get(url, ssl=False) as response:
            if response.status == 401:
                return {401 : "auth_required"}

    wsl_path = f"/mnt/c/Users/andre/PycharmProjects/copySiteBot/sites/{tg_id}-site"

    cmd = [
        "wsl",
        "wget",
        "--quota=50m",
        "--timeout=10",
        "--wait=1",
        "--limit-rate=500k",
        "-r",
        "-l", "7",
        "-k",
        "-p",
        "-E",
        "-nc",
        "--no-check-certificate",
        "-P", wsl_path,
        url
    ]

    # logger.info(f"[COPY] Running command: {' '.join(cmd)}")

    process = await asyncio.create_subprocess_exec(
        *cmd,
        stdout=asyncio.subprocess.DEVNULL,
        stderr=asyncio.subprocess.PIPE
    )

    _, stderr = await process.communicate()

    # logger.info(f"[COPY] Return code: {process.returncode}")

    # if stderr:
    #     logger.info(f"[COPY] STDERR size: {len(stderr)} bytes")

    if process.returncode not in (0, 8):
        raise RuntimeError(stderr.decode(errors="ignore"))

    # 🔎 Проверим, есть ли файлы
    files = list(user_dir.rglob("*"))
    # logger.info(f"[COPY] Files found after download: {len(files)}")

    return user_dir



def zip_site(site_dir: Path) -> Path:
    logger.info(f"[ZIP] Start zipping: {site_dir}")

    if not site_dir.exists():
        raise RuntimeError(f"[ZIP] Site dir does not exist: {site_dir}")

    files = list(site_dir.rglob("*"))
    # logger.info(f"[ZIP] Files inside site_dir: {len(files)}")

    zip_path = site_dir.parent / f"{site_dir.name}.zip"
    # logger.info(f"[ZIP] Target zip path: {zip_path}")

    shutil.make_archive(
        base_name=str(zip_path.with_suffix("")),
        format="zip",
        root_dir=site_dir
    )

    # logger.info(f"[ZIP] Archive created, checking existence...")

    if not zip_path.exists():
        # logger.error(f"[ZIP] ZIP NOT FOUND at {zip_path}")
        raise RuntimeError("ZIP was not created")

    # size_mb = zip_path.stat().st_size / 1024 / 1024
    # logger.info(f"[ZIP] ZIP size: {size_mb:.2f} MB")

    return zip_path

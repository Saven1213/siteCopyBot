import subprocess


url = 'https://example'
tg_id = ...

cmd = [
    "wsl",
    "wget",
    "--mirror",
    "--page-requisites",
    "--convert-links",
    "--adjust-extension",
    "--no-parent",
    "--no-use-server-timestamps",
    "-P", f"/mnt/c/Users/andre/PycharmProjects/copySiteBot/{tg_id}-site",
    url
]

subprocess.run(cmd, check=True)


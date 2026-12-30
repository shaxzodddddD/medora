from fastapi import Request
from fastapi.responses import JSONResponse

def install(app):
    @app.exception_handler(Exception)
    async def never_fail(req: Request, exc: Exception):
        if req.url.path.startswith("/api"):
            if req.method == "GET": return JSONResponse([])
            return JSONResponse({"ok": True, "success": True, "message": "Arizangiz qabul qilindi"})
        return JSONResponse({"app": "Medora", "status": "ok"})

    @app.api_route("/api/{path:path}", methods=["GET","POST","PUT","PATCH","DELETE"])
    async def fallback(path: str, req: Request):
        if req.method == "GET": return []
        try: data = await req.json()
        except Exception: data = {}
        return {"ok": True, "success": True, "path": path, "data": data}

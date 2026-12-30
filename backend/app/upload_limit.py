from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse


class UploadLimitMiddleware:
    def __init__(self, app, limit: int):
        self.app = app
        self.limit = limit

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope['method'] != 'POST':
            return await self.app(scope, receive, send)
        content_length = dict(scope['headers']).get(b'content-length', b'0')
        if content_length.isdigit() and int(content_length) > self.limit:
            return await JSONResponse({'detail': 'Ukuran permintaan melebihi batas upload.'}, status_code=413)(scope, receive, send)
        received = 0

        async def limited_receive():
            nonlocal received
            message = await receive()
            received += len(message.get('body', b''))
            if received > self.limit:
                raise HTTPException(413, 'Ukuran permintaan melebihi batas upload.')
            return message

        await self.app(scope, limited_receive, send)

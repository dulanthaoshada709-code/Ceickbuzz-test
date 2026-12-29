"""Vercel entrypoint. Set the API_KEY environment variable, then open
/matches/live?key=YOUR_KEY"""
import os
from urllib.parse import parse_qsl, urlencode

import bottle

import routes  # noqa: F401  (mounts the routes on bottle's default app)

_app = bottle.default_app()


def app(environ, start_response):
    key = os.environ.get("API_KEY")
    query = parse_qsl(environ.get("QUERY_STRING", ""), keep_blank_values=True)
    if not key or dict(query).get("key") != key:
        start_response("401 Unauthorized", [("Content-Type", "text/plain")])
        return [b"Unauthorized"]
    # The routes reject unknown parameters, so remove ours before passing on.
    environ["QUERY_STRING"] = urlencode([(k, v) for k, v in query if k != "key"])
    return _app(environ, start_response)

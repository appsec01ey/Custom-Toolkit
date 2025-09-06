import sys
import time

from .requester import corsreq
from .wrap import run_cors_checks


def corstest(url, scheme, netloc, method="GET", headers=None):
    target  = url
    headers = headers or {}
    method  = (method or "GET").lower()

    origin  = target
    cors_headers = corsreq(target, method, headers, origin)

    if not cors_headers:
        return None
    
    #1. Check for Reflected Origin
    origin  = f"{scheme}://example.com"
    cors_headers = corsreq(target, method, headers, origin)
    acao_header  = cors_headers.get('Access-Control-Allow-Origin',None) 
    acac_header  = cors_headers.get('Access-Control-Allow-Credentials',None)

    if acao_header and acao_header == origin:
        if acac_header and acac_header == "true":
            output = {
                "class"      : "Reflected Origin",
                "origin"     : origin,
                "acao header": acao_header,
                "acac header": acac_header
            }
            return({url : output})

    result = run_cors_checks(url, target, scheme, method, headers, netloc)
    if result:
        return result

    return None

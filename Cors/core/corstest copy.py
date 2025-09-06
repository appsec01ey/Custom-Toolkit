import sys
import time

from core.requester import corsreq

#details = load_json(sys.path[0] + '/db/details.json')


def corstest(url, scheme, netloc, method="GET", headers=None):
    target  = url
    headers = headers or {}
    method  = (method or "GET").lower()
    origin  = target

    cors_headers = corsreq(target, method, headers, origin)
    print(cors_headers)
    if not cors_headers:
        return None
    
    origin  = scheme + "://" + "example.com"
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

    origin  = scheme + "://" + netloc + ".example.com"
    cors_headers = corsreq(target, method, headers, origin)
    acao_header  = cors_headers.get('Access-Control-Allow-Origin',None) 
    acac_header  = cors_headers.get('Access-Control-Allow-Credentials',None)
    if acao_header and acao_header == origin:
        if acac_header and acac_header == "true":
            output = {
                "class"      : "Post-Domain Wildcard",
                "origin"     : origin,
                "acao header": acao_header,
                "acac header": acac_header
            }
        return({url : output})  

    origin  = scheme + "://cors" + netloc 
    cors_headers = corsreq(target, method, headers, origin)
    acao_header  = cors_headers.get('Access-Control-Allow-Origin',None) 
    acac_header  = cors_headers.get('Access-Control-Allow-Credentials',None)
    if acao_header and acao_header == origin:
        if acac_header and acac_header == "true":
            output = {
                "class"      : "Sub-Domain Wildcard",
                "origin"     : origin,
                "acao header": acao_header,
                "acac header": acac_header
            }
        return({url : output})  

    return None

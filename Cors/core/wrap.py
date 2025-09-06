import time
from core.requester import corsreq

def build_format(scheme,netloc):
    return{
        "scheme" : scheme,
        "netloc" : netloc,
        "netloc_replaced" : netloc.replace(".","x",1)
    }
    

def cors_test(url, target, scheme, method, headers, netloc, origin_format, label):
    format_vars = build_format(scheme,netloc)
    origin = origin_format.format(**format_vars)
    cors_headers = corsreq(target, method, headers, origin)
    acao_header  = cors_headers.get('Access-Control-Allow-Origin', None) 
    acac_header  = cors_headers.get('Access-Control-Allow-Credentials', None)

    if acao_header and acao_header == origin:
        if acac_header and acac_header == "true":
            output = {
                "class"      : label,
                "origin"     : origin,
                "acao header": acao_header,
                "acac header": acac_header
            }
            return {url: output} 
    return None


def run_cors_checks(url, target, scheme, method, headers, netloc, delay=1.5):
    origin_variants = [
        ("{scheme}://{netloc}.example.com", "Post-Domain Wildcard"),
        ("{scheme}://cors{netloc}", "Sub-Domain Wildcard"),
        ("null", "Null Origin Allowed"),
        ("{scheme}://{netloc}_.example.com","Underscore"), #Need to check on domain
        ("{scheme}://{netloc}%60.example.com","Backtick Bypass"),
        ("{scheme}://{netloc_replaced}","Unescaped . in Regex")

        # Add more variants here if needed
    ]

    for origin_format, label in origin_variants:
        result = cors_test(url, target, scheme, method, headers, netloc, origin_format, label)
        if result:
            return result
        time.sleep(delay)

    return None  # Nothing matched


 
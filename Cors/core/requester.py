import urllib3
import requests


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def corsreq(target, method, headers, origin):
    headers['Origin'] = origin

    try:
        method_func  = getattr(requests, method)
        response     = method_func(target, headers=headers, verify=False)

        cors_headers = response.headers
        if 'Access-Control-Allow-Origin' in cors_headers:
            return cors_headers

    except AttributeError:
            print(f"[!] Invalid HTTP method: {method}")
    except requests.exceptions.TooManyRedirects as r:
            print(f"[!] Too Many Redirect: {r}")
    except requests.exceptions.RequestException as e:
            print(f"[!] Request failed: {e}")
    
        
    return {}



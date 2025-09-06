##Imports
import requests
import argparse
import json
import sys
from urllib.parse import urlparse
from requests.exceptions import ConnectionError

from core.corstest import corstest

## Banner 

## Argument Parser
parser = argparse.ArgumentParser()

parser.add_argument("-u", "--url", help = "Url to Scan")
parser.add_argument("-l", "--list", help = "List of Urls to Scan from File")
parser.add_argument("-m", "--method", help = "HTTP Methods , default GET")
parser.add_argument("-H", "--headers" , help = "Add Headers ,default None")
parser.add_argument("-v", "--verbose" , help = "Verbose Output")
parser.add_argument("-o", "--output" , help = "Save Output to a file")
parser.add_argument("-p", "--proxy", help = "Forward to proxy")

args = parser.parse_args()

## Build URL list
urls = []
if args.url:
    urls.append(args.url)
elif args.list:
    with open(args.list) as f:
        urls = [line.strip() for line in f if line.strip()]

json_file = args.output

## Parsing Headers
def parse_headers(header_string):
    headers = {}
    if header_string:
        for line in header_string.split("\\n" if "\\n" in header_string else "\n"):
            if ':' in line:
                key, value = line.split(":", 1)
                headers[key.strip()] = value.strip()
    return headers

## CORS Function

def cors(url, method="GET", headers=None):
    target = url
    parsed = urlparse(target)
    scheme = parsed.scheme
    netloc = parsed.netloc # test.com:8080
    path   = parsed.path

    url = scheme + "://" + netloc + path

    try:
        return corstest(url, scheme, netloc, method, headers or {}) #headers needs to be a dict so adding `or {}` for None
    except ConnectionError as exc:
        print(f"Unable to  Connect to {url}")

## Main Scan Loop
results = []

parsed_headers = parse_headers(args.headers)

if urls:
    for url in urls:
        result = cors(url, method=args.method, headers=parsed_headers)
        if result:
            results.append(result)

    if results:
        # You can later implement format_result(), for now just dump raw
        if json_file:
            with open(json_file, "w+") as file:
                json.dump(results, file, indent=4)
        else:
            for result in results:
                for url, output in result.items():
                    print(f"[+] VULNERABLE : {url}")
                    print(f"   Class: {output['class']}")
                    print(f"   Origin: {output['origin']}")
                    print(f"   ACAO Header: {output['acao header']}")
                    print(f"   ACAC Header: {output['acac header']}\n")
    else:
        print(" [-] No misconfigurations found.")

else:
    print(" [-] No valid URLs to test.")

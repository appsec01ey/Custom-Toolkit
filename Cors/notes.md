### Cors.py 

##### Imports

- Here first we import all the required modules like requests , argparse , sys , json , urlparse , ConnectionError
- We have functions in other files so we also import those like `from core.corstest import corstest` , here corstest is a func() in corstest.py where corstest.py is present in a dir named core 

##### Banner
- Creating a Banner for the tool

##### Argument Parser
- Creating a parser object from ArgumentParser() Class using `parser = argparse.ArgumentParser()`
- Then we add arguments using `parser.add_argument`
- args = parser.parse_args() : This line actually parses the cli args and stores it in a variable named args , so we can access it using args.url

##### Build URL List 
- Here we create an array called urls[] , if we have a -u , then we do urls.append(args.url) but if we have a file containing list of urls then we do :
    ```
    with open (args.list) as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                urls.append(stripped)
    
    ## Why are we using `if stripped` cz if after stripping we have empty line like "" then it is not appended to the array

    One Liner : urls = [line.strip() for line in f if line.strip()]

    ```
- We store the output of ars.output in a variable json_file to avoid repition of using ars.output

##### CORS Function 

- Here we define a cors() and perform parsing for the urls 
- cors() takes 3 input params :
    - url
    - [OPTIONAL] method="GET" , which says default method is GET if -m is not specified in the code 
    - [OPTIONAL] headers=None , which says by default header is None
- Then we store url in a variable named target and parse the url using urlparse and store the scheme and netloc in a variable , eg scheme = https ; netloc = example.com:8080 ; path = /api/test
- Then we recreate the url using `url = scheme + "://" + netloc + path` 
- Then we call the corstest() and pass the params i.e url, method="GET", headers=None or {} ; here headers needs to be a dict so adding `None or {}` for None if we dont add `or {}` it might throw an error 
- We handle the exception using ConnectionError 


##### Main Scan Loop

- We first create an empty array called `results` i.e results = []
- We check if urls[] is not empty , it iterates through all the urls in url and passes it to cors() 
- The cors() calls corstest() 
- The corstest() function returns a dict {url : info} 
    ```
    Example : 

     {
    "https://victim.com/path": {
        "class": "...",
        "description": "...",
        "severity": "...",
        "exploitation": "...",
        "acao header": "...",
        "acac header": "..."
    }
    }

    ```
- We store the output in results and print it in the console
- For No misconfigurations or Invalid URLs we print accordingly



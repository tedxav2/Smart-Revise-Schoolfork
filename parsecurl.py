def parse_curl(curlFile):
 
    curlStr = "".join(curlFile.readlines())
    curlStr = curlStr.split("\n")
 
    headers = []

    for item in curlStr:
 
        if item.startswith("  -H "):
            if item.startswith("  -H ^"): 
                item = item.strip("-H ^")
                item = item.strip("\"^")
            else:
                item = item.strip("-H ")
                item = item.strip("\\ \'")
            headers.append(item)

        elif item.startswith("  -b "):
            if item.startswith("  -b ^"):
                item = item.strip("-b ^")
                item = item.strip("\'\"^")
            else:
                item = item.strip("-b ")
                item = item.strip("\\ \'")
            item = "cookie: " + item
            headers.append(item)

 
    for header in headers:
        if header.lower().startswith("cookie: "):
            cookie = header.lstrip("cookie: ")
        if header.lower().startswith("requestverificationtoken: "):
            requestVerificationToken = header.lstrip("requestverificationtoken: RequestVerificationToken: " )

    try:
        return cookie.strip(), requestVerificationToken.strip()
    
    except:
        print("cURL parse failed, please check that your curldata.txt is correct!")
        exit()


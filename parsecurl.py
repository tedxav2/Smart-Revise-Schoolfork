def parse_curl(curlFile):
 
    curlStr = "".join(curlFile.readlines())
    curlStr = curlStr.split("\n")
 
    headers = []

    for item in curlStr:

        # Lots of stripping of different cURL request formats I found in firefox and chrome to get to a useable format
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


    # Grabbing the important auth headers that are needed to fake an authentic request
    for header in headers:
        if header.lower().startswith("cookie: "):
            cookie = header.lstrip("cookie: ")
        if header.lower().startswith("requestverificationtoken: "):
            requestVerificationToken = header.lstrip("requestverificationtoken: RequestVerificationToken: " )

    try:
        return cookie, requestVerificationToken
    except:
        print("cURL parse failed, please check that your curldata.txt is correct!")
        exit()


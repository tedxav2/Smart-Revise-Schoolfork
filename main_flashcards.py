import http.client
import json
import gzip
import time
import brotli
import os

from parsecurl import parse_curl
from parsehtml import parse_html

with open("tutorials.txt", "r") as f:
    curlTutorial = f.readlines()[0]

with open("config.json", "r") as f:
    configData = json.load(f)
    headers = configData["headers"]
    confidence_json_data = configData["confidence_json_data"]
    attempt_json_data = configData["attempt_json_data"]
    get_term_data = configData["get_term_data"]


if os.path.exists("curldata.txt"):
    with open("curldata.txt", "r") as f: 
        headers["cookie"], headers["RequestVerificationToken"] = parse_curl(f)
else: 
    with open("curldata.txt", "w") as f: 
        f.write("Replace this text with your curl request data.")
        print(curlTutorial)
        exit()

conn = http.client.HTTPSConnection('smartrevise.online')

# Request to get course flashcard data

conn.request(
        'POST',
        '/student/reviseterminology/GetTermDataAjax/100?termId=unidentified',
        json.dumps(get_term_data),
        headers)

response = conn.getresponse()
body = response.read()
decoded = brotli.decompress(body)
decoded = str(decoded).strip("\n").strip("\r")
parsedHTML = parse_html(decoded)

# --------------------------

for flashcard in parsedHTML:

    confidence_json_data["PackEntryId"] = flashcard["packentryid"]
    attempt_json_data["PackEntryId"] = flashcard["packentryid"]

    print("-" * 40)
    print(f"Topic: <{flashcard["topic-name"]}>\n\n{flashcard["question"][0]}\n{flashcard["title"]}\n")

    print("Record Attempt Request:")

    conn.request(
        'POST',
        '/student/reviseterminology/RecordAttemptAjax/100',
        json.dumps(attempt_json_data),
        headers)
    response = conn.getresponse()
    body = response.read()
    body = gzip.decompress(body)
    bodyDict = json.loads(body.decode())

    print(f"Status: {response.status}")

    dailyCount = bodyDict.get("dailyCount")
    if dailyCount: print(f"Daily count: {dailyCount}")
    
    newNonce = bodyDict["c"]
    attempt_json_data["Nonce"] = newNonce
    print(f"New nonce: {newNonce}\n")
    

    print("Record Confidence Request:")
    conn.request(
        'POST',
        '/student/reviseterminology/RecordConfidenceAjax/100',
        json.dumps(confidence_json_data),
        headers)
    response = conn.getresponse()
    body = response.read()

    print(f"Status: {response.status}")
    
    time.sleep(3)

conn.close()

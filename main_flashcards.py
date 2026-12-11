import http.client
import json
import time
import os

from decompress_types import decompress_response_content
from parsecurl import parse_curl
from parsehtml import parse_html

# Grabbing default headers/body settings 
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
        print("cURL data file created. Please refer to the README.md file for instructions on how to obtain your cURL request data!")
        exit()

conn = http.client.HTTPSConnection('smartrevise.online')

# Request to get course flashcard data

conn.request(
        'POST',
        '/student/reviseterminology/GetTermDataAjax/100?termId=unidentified',
        json.dumps(get_term_data),
        headers)

response = conn.getresponse()
body = decompress_response_content(response)

parsedHTML = parse_html(body)

# --------------------------

for flashcard in parsedHTML:

    confidence_json_data["PackEntryId"] = flashcard["packentryid"]
    attempt_json_data["PackEntryId"] = flashcard["packentryid"]

    # Flashcard data printing 
    print("-" * 40)
    # Topic name
    print(f"Topic: <{flashcard["topic-name"]}>\n\n{flashcard["question"][0]}\n{flashcard["title"]}\n")

    # Flashcard flip (record attempt) request
    print("Record Attempt Request:")
    conn.request(
        'POST',
        '/student/reviseterminology/RecordAttemptAjax/100',
        json.dumps(attempt_json_data),
        headers)
    
    response = conn.getresponse()
    body = decompress_response_content(response)
    bodyDict = json.loads(body)

    print(f"Status: {response.status}")

    # Daily count not present on first attempt so .get to avoid keyerror
    dailyCount = bodyDict.get("dailyCount")
    if dailyCount: print(f"Daily count: {dailyCount}")

    # Updating nonce for next request (request is otherwise rejected)
    newNonce = bodyDict["c"]
    attempt_json_data["Nonce"] = newNonce
    print(f"New nonce: {newNonce}\n")

    # Happy, meh or sad flashcard confidence request
    print("Record Confidence Request:")
    conn.request(
        'POST',
        '/student/reviseterminology/RecordConfidenceAjax/100',
        json.dumps(confidence_json_data),
        headers)
    
    response = conn.getresponse()

    # Read response to allow for next request to be sent (otherwise connection is closed)
    body = response.read()

    print(f"Status: {response.status}")
    time.sleep(3)

conn.close()

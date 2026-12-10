import html_to_json
import json

def parse_html(rawHTML):

    rawJson = html_to_json.convert(rawHTML)
    trimmedJson = rawJson["div"][0]["div"][0]["div"][0]["div"]

    cleanJsonList = []

    for item in trimmedJson:

        ans = ""
        for ansLine in item["div"][1]["div"][1]["div"][1]["div"]:
            ans = ans + ansLine["_value"] + " "

        cleanItem = {
            "packentryid": int(item["_attributes"]["data-packentryid"]),
            "topic-name": item["_attributes"]["data-tname"],
            "title":item["div"][1]["div"][0]["span"][0]["_value"].replace("\\r", "").replace("\\n", "").strip(),
            "question":[
                item["div"][1]["div"][0]["div"][0]["span"][0]["_value"],
                item["div"][1]["div"][0]["div"][0]["span"][1]["_value"]],
            "answer": ans
            
        }
        cleanJsonList.append(cleanItem)

    return cleanJsonList

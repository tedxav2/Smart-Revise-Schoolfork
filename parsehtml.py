import html_to_json # flipping awesome library
#import json

def parse_html(rawHTML):

    rawJson = html_to_json.convert(rawHTML)

    # Removing slop returned by smart revise which OBVIOUSLY needs to be sent to the client in html 🤤🤤🤤🤤
    trimmedJson = rawJson["div"][0]["div"][0]["div"][0]["div"]

    cleanJsonList = []

    for item in trimmedJson:

        ans = ""
        for ansLine in item["div"][1]["div"][1]["div"][1]["div"]:
            ans = ans + ansLine["_value"] + " "

        # Cleaning up (slightly messy) HTML smart revise response (Craig and Dave, why on earth is this not in json?)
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

    print(f"{len(cleanJsonList)} flashcards found in selected topic.")

    #with open("trimmed.json", "w") as f: json.dump(trimmedJson, f, indent=1)
    #with open("cleanlist.json", "w") as f: json.dump(cleanJsonList, f, indent=1)

    return cleanJsonList

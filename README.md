# Python tools for https://smartrevise.online
This code is adapted from my previous Smart Revise quiz section code, but modified to complete flashcards and made a lot easier to initially set up and to work with in the future.

I will eventually be adding support for the other Smart Revise sections.
Please post any issues you find on the issues page of this project!

What does it do right now?
• Grabs the data of all of the flashcards on your course (or from topics you specify) from smartrevise

• Completes them all with a confidence rating of 3 (or whatever you specify)

## Tutorials

### cURL data grabbing

How to get your curl request data from Smart Revise: Go to https://smartrevise.online, and go to the flashcards section. Open devtools with f12, ctrl+shift+i or by right clicking and pressing "Inspect", then navigate to the "Network" tab. Then, complete a flash card. A 2 new requests should pop up, both with the display "100". Right click one of these requests, and press Copy -> Copy as cURL. Paste the cURL command into the new curldata.txt file in this folder.

## To-Do list

### Flashcards
• Main user input menu for task choice (CLI, GUI is far off because I am terrible at tkinter)


• Add automatic/opt-in topic fetching (More HTML parsing)

• Add tutorials on how to change topic/confidence level/card selection mode

• Add manual answering mode for LEGITIMATE(ew) flashcard completion


• Possibly custom flashcard playlists? 1upping craig and dave would be crazy

### Other Priorities
• Quiz

• Advance

^Both coming after flashcards have been perfected^


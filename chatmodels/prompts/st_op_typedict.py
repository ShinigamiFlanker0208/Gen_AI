from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict,Annotated, Optional
from dotenv import load_dotenv
load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-3-flash-preview',
                             temperature=0.3,
                             max_retries=2
                              )
class Review(TypedDict):
    summary:Annotated[str, "Summary of the review"]
    sentiment:Annotated[str, "Sentiment of the review"]
    pros:Annotated[Optional[list[str]], "Pros of the review"]
    cons:Annotated[Optional[list[str]], "Cons of the review"]
    key_points:Annotated[list[str], "Key points of the review"]



structured_model=model.with_structured_output(Review)

REUSLT=structured_model.invoke("""
 I’ve been using the Nova X5 Pro for about two weeks now, and overall, it delivers a solid experience for its price segment.

Design & Build:
The phone looks premium with its slim profile and matte glass back. It feels comfortable in hand and doesn’t attract fingerprints easily. The button placement is ergonomic, and the in-display fingerprint sensor is fast and reliable.

Display:
The 6.7-inch AMOLED display is one of the highlights. Colors are vibrant, blacks are deep, and the 120Hz refresh rate makes scrolling and gaming feel extremely smooth. Outdoor visibility is good, even under direct sunlight.

Performance:
Powered by the Snapdragon 7-series chipset and 12GB RAM, the Nova X5 Pro handles daily tasks effortlessly. Multitasking is smooth, and even heavy games like BGMI and Genshin Impact run well on high settings with minimal heating.

Camera:
The 64MP main camera captures sharp and detailed photos in daylight. Night mode performs decently, though low-light shots can sometimes lose detail. The 16MP front camera is good for selfies and video calls, offering natural skin tones.

Battery & Charging:
The 5000mAh battery easily lasts a full day with heavy usage. The 67W fast charging is impressive—it takes around 45 minutes to go from 0 to 100%.

Software:
The phone runs Android 14 with Nova UI on top. The UI is clean and smooth, though there are a few pre-installed apps that could be removed.

Verdict:
The Nova X5 Pro is a well-balanced smartphone with a great display, strong performance, and fast charging. While the camera could be slightly better in low light, it’s still an excellent choice for users looking for a premium feel at a mid-range price.
""")

print(REUSLT)
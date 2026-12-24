import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_poizon_3x2():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    poizon_request = RecognitionComplexImageTaskRequest(
        # Exactly seven images: the word image, then grid cells 1-6
        # (left to right, top to bottom; the empty cell is included)
        imagesBase64=[
            "your_word_image_base64",
            "your_cell_1_base64",
            "your_cell_2_base64",
            "your_cell_3_base64",
            "your_cell_4_base64",
            "your_cell_5_base64",
            "your_cell_6_base64",
        ],
        metadata={
            "Task": "poizon_3x2",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    # The solution contains "answer": the number of the matching cell (1-6)
    result = await client.solve_captcha(poizon_request)
    print("Solution:", result)


asyncio.run(solve_poizon_3x2())

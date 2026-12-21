import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_betpunch_3x3_rotate():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    betpunch_request = RecognitionComplexImageTaskRequest(
        imagesBase64=[
            "your_image_1_base64",
            "your_image_2_base64",
            "your_image_3_base64",
            "your_image_4_base64",
            "your_image_5_base64",
            "your_image_6_base64",
            "your_image_7_base64",
            "your_image_8_base64",
            "your_image_9_base64",
        ],
        metadata={
            "Task": "betpunch_3x3_rotate",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(betpunch_request)
    print("Solution:", result)


asyncio.run(solve_betpunch_3x3_rotate())

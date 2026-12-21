import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_portugal_text_find_icon():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    portugal_text_find_icon_request = RecognitionComplexImageTaskRequest(
        imagesBase64=[
            "your_image_base64",
        ],
        metadata={
            "Task": "portugal_text_find_icon",
            "TaskArgument": "Encontre o(a) avi\\u00E3o.",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(portugal_text_find_icon_request)
    print("Solution:", result)


asyncio.run(solve_portugal_text_find_icon())

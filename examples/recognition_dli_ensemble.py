import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_dli():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    dli_request = RecognitionComplexImageTaskRequest(
        imagesBase64=[
            "your_image_base64",
        ],
        metadata={
            "Task": "dli",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(dli_request)
    print("Solution:", result)


asyncio.run(solve_dli())

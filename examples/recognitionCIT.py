import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_oocl_rotate_double_new():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    oocl_request = RecognitionComplexImageTaskRequest(
        imagesBase64=[
            "background_base64",
            "ring_base64",
            "circle_base64",
        ],
        metadata={
            "Task": "oocl_rotate_double_new",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(oocl_request)
    print("Solution:", result)


asyncio.run(solve_oocl_rotate_double_new())

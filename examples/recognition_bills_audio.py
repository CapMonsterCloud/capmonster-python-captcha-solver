import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_bills_audio():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecognitionComplexImageTaskRequest
    bills_audio_request = RecognitionComplexImageTaskRequest(
        imagesBase64=[
            "your_audio_base64"
        ],
        metadata={
            "Task": "bills_audio",
            "PayloadType": "Audio",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(bills_audio_request)
    print("Solution:", result)


asyncio.run(solve_bills_audio())

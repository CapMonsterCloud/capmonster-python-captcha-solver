import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecaptchaComplexImageTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_complex_image_recaptcha():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecaptchaComplexImageTaskRequest
    complex_image_request = RecaptchaComplexImageTaskRequest(
        imagesUrls=[
            "your-image-url"
        ],
        # Replace with your own values
        metadata={
            "Task": "Select all squares with mountains or hills",
            "Grid": "3x3",
        },
        websiteUrl="https://yourwebsite.com/page-with-recaptcha",
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(complex_image_request)
    print("Solution:", result)


asyncio.run(solve_complex_image_recaptcha())

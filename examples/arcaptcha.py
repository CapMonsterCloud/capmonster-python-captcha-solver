import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import ArCaptchaRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_arcaptcha():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    arcaptcha_request = ArCaptchaRequest(
        websiteUrl="https://yourwebsite.com/page-with-arcaptcha",
        websiteKey="your-website-key",
        isInvisible=False,
        userAgent="userAgentPlaceholder",
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(arcaptcha_request)
    print("Solution:", result)


asyncio.run(solve_arcaptcha())

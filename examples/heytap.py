import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import HeyTapCustomTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_heytap():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    heytap_request = HeyTapCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-heytap",
        websiteKey="your-website-key",
        userAgent="userAgentPlaceholder",
        metadata={"apiServer": "captcha-sec.heytapmobi.com"},
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(heytap_request)
    print("Solution:", result)


asyncio.run(solve_heytap())

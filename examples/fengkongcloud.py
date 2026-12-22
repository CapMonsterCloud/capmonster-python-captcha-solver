import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import FengkongCloudCustomTaskRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_fengkongcloud():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    fengkongcloud_request = FengkongCloudCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-fengkongcloud",
        websiteKey="your-website-key",
        userAgent="userAgentPlaceholder",
        metadata={"apiJsUrl": "https://castatic.fengkongcloud.com/pr/vX.X.X/smcp.min.js"},
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(fengkongcloud_request)
    print("Solution:", result)


asyncio.run(solve_fengkongcloud())

import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import HuntCustomTaskRequest
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_hunt():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # HUNT can only be solved with your own proxy
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    hunt_request = HuntCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-hunt",
        userAgent="userAgentPlaceholder",
        metadata={
            "apiGetLib": "https://yourwebsite.com/hd-api/external/apps/<app-hash>/api.js",
            "data": "your-site-meta-token",
        },
        proxy=proxy,
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(hunt_request)
    print("Solution:", result)


asyncio.run(solve_hunt())

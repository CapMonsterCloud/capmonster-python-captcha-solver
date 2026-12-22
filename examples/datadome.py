import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import DataDomeCustomTaskRequest
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_datadome():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # DataDome can only be solved with your own proxy
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    datadome_request = DataDomeCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-datadome",
        userAgent="userAgentPlaceholder",
        proxy=proxy,
        metadata={
            "captchaUrl": "your-captcha-url",
            "datadomeVersion": "new",
            "datadomeCookie": "your-datadome-cookie",
        },
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(datadome_request)
    print("Solution:", result)


asyncio.run(solve_datadome())

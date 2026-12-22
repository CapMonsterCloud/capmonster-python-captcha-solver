import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import TspdCustomTaskRequest
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_tspd():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # TSPD can only be solved with your own proxy
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    tspd_request = TspdCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-tspd",
        userAgent="userAgentPlaceholder",
        metadata={
            "tspdCookie": (
                "TS386a400d029=08...010245; "
                "TS386a400d029=08...01a06e; "
                "TS386a400d078=08...dbb3b0c; "
                "TSd2153684027=08...1944"
            ),
            "htmlPageBase64": "your_html_page_base64",
        },
        proxy=proxy,
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(tspd_request)
    print("Solution:", result)


asyncio.run(solve_tspd())

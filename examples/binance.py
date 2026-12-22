import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import BinanceTaskRequest
# Import ProxyInfo if you plan to use your own proxy
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_binance_captcha():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Basic example without a proxy
    # CapMonster Cloud uses its own proxies automatically
    binance_request = BinanceTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-binance-captcha",
        websiteKey="your-website-key",
        validateId="your-validate-id",
    )

    # Example with your own proxy
    # Uncomment this block if you want to use your own proxy
    """
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    binance_request = BinanceTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-binance-captcha",
        websiteKey="your-website-key",
        validateId="your-validate-id",
        proxy=proxy,
    )
    """

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(binance_request)
    print("Solution:", result)


asyncio.run(solve_binance_captcha())

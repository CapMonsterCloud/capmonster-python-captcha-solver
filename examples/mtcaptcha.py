import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import MTCaptchaRequest
# Import ProxyInfo if you plan to use your own proxy
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_mtcaptcha():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Basic example without a proxy
    # CapMonster Cloud uses its own proxies automatically
    mtcaptcha_request = MTCaptchaRequest(
        websiteUrl="https://yourwebsite.com/page-with-mtcaptcha",
        websiteKey="your-website-key",
        isInvisible=False,
        pageAction="login",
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

    mtcaptcha_request = MTCaptchaRequest(
        websiteUrl="https://yourwebsite.com/page-with-mtcaptcha",
        websiteKey="your-website-key",
        isInvisible=False,
        pageAction="login",
        proxy=proxy,
        userAgent="userAgentPlaceholder",
    )
    """

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(mtcaptcha_request)
    print("Solution:", result)


asyncio.run(solve_mtcaptcha())

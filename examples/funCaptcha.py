import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import FuncaptchaRequest
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_funcaptcha():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # FunCaptcha can only be solved with your own proxy
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    funcaptcha_request = FuncaptchaRequest(
        websiteUrl="https://yourwebsite.com/page-with-funcaptcha",
        websitePublicKey="your-website-public-key",
        funcaptchaApiJSSubdomain="your-funcaptcha-api-subdomain",
        data='{"blob":"your-blob-value"}',
        userAgent="userAgentPlaceholder",
        proxy=proxy,
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(funcaptcha_request)
    print("Solution:", result)


asyncio.run(solve_funcaptcha())

import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import AmazonWafRequest
# Import ProxyInfo if you plan to use your own proxy
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_aws_waf():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Basic example without a proxy
    # CapMonster Cloud uses its own proxies automatically
    amazon_request = AmazonWafRequest(
        websiteUrl="https://yourwebsite.com/page-with-aws-waf",
        websiteKey="your-website-key",
        challengeScript="your-challenge-script-url",
        captchaScript="your-captcha-script-url",
        context="your-context",
        iv="your-iv",
        # Set False to get ExistingToken and CaptchaVoucher.
        # Set True to get Cookies.
        cookieSolution=False,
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

    amazon_request = AmazonWafRequest(
        websiteUrl="https://yourwebsite.com/page-with-aws-waf",
        websiteKey="your-website-key",
        challengeScript="your-challenge-script-url",
        captchaScript="your-captcha-script-url",
        context="your-context",
        iv="your-iv",
        proxy=proxy,
        userAgent="userAgentPlaceholder",
        # Set False to get ExistingToken and CaptchaVoucher.
        # Set True to get Cookies.
        cookieSolution=False,
    )
    """

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(amazon_request)
    print("Solution:", result)


asyncio.run(solve_aws_waf())

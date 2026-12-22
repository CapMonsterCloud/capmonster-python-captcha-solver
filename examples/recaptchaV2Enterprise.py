import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecaptchaV2EnterpriseRequest
# Import ProxyInfo if you plan to use your own proxy
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_recaptcha_v2_enterprise():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Basic example without a proxy
    # CapMonster Cloud uses its own proxies automatically
    recaptcha2_enterprise_request = RecaptchaV2EnterpriseRequest(
        websiteUrl="https://yourwebsite.com/page-with-recaptcha",
        websiteKey="your-website-key",
        pageAction="your-page-action",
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

    recaptcha2_enterprise_request = RecaptchaV2EnterpriseRequest(
        websiteUrl="https://yourwebsite.com/page-with-recaptcha",
        websiteKey="your-website-key",
        pageAction="your-page-action",
        proxy=proxy,
    )
    """

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(recaptcha2_enterprise_request)
    print("Solution:", result)


asyncio.run(solve_recaptcha_v2_enterprise())

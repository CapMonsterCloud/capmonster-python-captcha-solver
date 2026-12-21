import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import RecaptchaV3EnterpriseRequest

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_recaptcha_v3_enterprise():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for RecaptchaV3EnterpriseRequest
    recaptcha3_enterprise_request = RecaptchaV3EnterpriseRequest(
        websiteUrl="https://yourwebsite.com/page-with-recaptcha",
        websiteKey="your-website-key",
        minScore=0.7,
        pageAction="your-page-action",
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(recaptcha3_enterprise_request)
    print("Solution:", result)


asyncio.run(solve_recaptcha_v3_enterprise())

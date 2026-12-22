import os
import asyncio

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import ImpervaCustomTaskRequest
from capmonstercloudclient.requests.proxy_info import ProxyInfo

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def main():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Imperva (Incapsula) can only be solved with your own proxy
    proxy = ProxyInfo(
        proxyType="http",
        proxyAddress="123.45.67.89",
        proxyPort=8080,
        proxyLogin="username",
        proxyPassword="password",
    )

    imperva_request = ImpervaCustomTaskRequest(
        websiteUrl="https://yourwebsite.com/page-with-imperva",
        metadata={
            "incapsulaScriptUrl": (
                "_Incapsula_Resource?SWJIYLWA=1234567890abcdef1234567890abcdef"
            ),
            "incapsulaCookies": (
                "incap_ses_1234_5678901=testSessionValue1234567890abcdef==; "
                "visid_incap_5678901=testVisitorValue1234567890abcdef==;"
            ),
        },
        proxy=proxy,
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(imperva_request)
    print("Solution:", result)


asyncio.run(main())

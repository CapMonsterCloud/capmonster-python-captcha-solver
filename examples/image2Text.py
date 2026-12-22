import os
import asyncio
import base64

from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import ImageToTextRequest
# Import TextModules if you need a specific module
from capmonstercloudclient.requests.enums import TextModules

API_KEY = os.environ["CAPMONSTER_API_KEY"]


async def solve_image_to_text():
    client = CapMonsterClient(options=ClientOptions(api_key=API_KEY))

    # Proxies are not used for ImageToTextRequest
    # Replace with your base64-encoded image
    base64_body = "eW91cl9pbWFnZQ=="

    image_to_text_request = ImageToTextRequest(
        image_bytes=base64.b64decode(base64_body),

        # Optionally specify additional parameters
        module_name=TextModules.yandex_captcha.value,
        threshold=80,
        case=True,
        numeric=0,
        math=False,
    )

    # Optionally check the balance
    balance = await client.get_balance()
    print("Balance:", balance)

    result = await client.solve_captcha(image_to_text_request)
    print("Solution:", result)


asyncio.run(solve_image_to_text())

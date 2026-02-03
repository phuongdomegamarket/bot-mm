import asyncio
import os
import time
from datetime import datetime, timedelta

import aiohttp
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL_API = os.getenv("base_url_api")


async def login(username, password):
    try:
        headers = {
            "vversion": "3004",
            "mtd": "DFirW9BiGVsddnvmIL8/95QZvdHPXJZL04hqKItbAPj0vwHQEebh7quUhRNFL3F8oCuY64AqucTePJyRECVYNIFKdMXmF8eSjRV3tDTseti6FSQkivBIlYQlwo+gzbmvxe8S40oGB2ZiDqVEhdOM+/bkzyww+ICE/L4gyJBYAjirimZIkJcAx2Xg9oOmDwEnC4giNw5xLTJmZHd/zNWydI3PVDJe9kLCfkZ24Y5zGPm89zlhWbfr2v/LDLIDVWuE4oE9iqcmBsHUu4wNH6Lo+DK2IwiA3fazb2bsQRDEDrY4j/zGTgKa27jKo+DoHq48y0+mk5/XPke6W0OtWpkOx/lFiybG7v9MtQijOYecZq1tVZlZ+EjPNediX1YMZQhc0waw1yHX1O8/VE/3ekn/J1hTaEBcSA8B6siAbc6LLlNkafr18SvC0KoeUk2da0rfn48cWgV0H9L7Q0CMoDBxbA==",
            "ftv": "1&40200&1&(null)",
            "mky": "gPqXRoHedT1o65P06zFWUHy80+mpn8GbtxoPIKyrMizeiFx8dD/Y2J770UwtBLBx5jFpP3CKiYlc88tHh9jsNLkzlbfpGNJ0WnjFQt98WELPjTxpwjAHnit5js4jOEMI7W0NYSdCjv2TzIqrPDtpC9d4nw/deVuxtOI91YVKltFPQvDXDDEb+1n5vgtCBI3qfhtcaX55ijkCdymuuz1F1i2p660zvMF90U1LddJJ9g13zh2/tQBNohRucp/93cBQfYjkPDibGVhP5yo9eKUJpeKGiervmxq1WnDihpWEXvMX/jx7VKik8u3sVtEGd1Lz5m64b9nk0XjDTVWONAldVw==",
            "vts": "rm2BaQ==",
            "tbid": "CA99BA75B97F31E6C1679F449C1E16499D2231EA",
            "vcs": "CC/XnA==",
            "vsign": "G+AyP+pmlhYQYqZkRIMT7kOBa1tB9BK9llY6pCILDwlSosiF4lmzF97wPDxvpX6mzGF+S8CqiQZRWLXHYW9/lQ+wLQ9V9V5UmyUpMH2tKtNz8QyUEC+HI3EpRVDbnELr3wNbT2nwYCsR6+O0ylJ2T4PB6KKxDUj7JcR7l8Wf4Z4VrqJnsviVrWvnFcR3dpRJJ7srwfn2Ph20ZulXT2UWPE8kDoaA4PzOVLIs4XqRLeGLnJMGOomi/dQNdRdf4rIIHlv083uTvM3abCgHSvDwyHig/EC7T6TWBRI2OGn/xrjVbuJ/4oppuoC9ZE1TfDSxXb9ckOBjI3RwMmkazYY99g==",
            "app_version": "42120",
        }
        payload = {
            "user": username,
            "pass": password,
            "msgType": "USER_LOGIN_MSG",
            "momoMsg": {
                "_class": "mservice.backend.entity.msg.LoginMsg",
                "isSetup": False,
            },
            "extra": {
                "pHash": "0Wd2e/28hWodW7NLQ+Ax/q//Sajazvr0KVcJwx0gFRkPg3jU4nsA6bj3U62vkBxO",
                "IDFA": "",
                "SIMULATOR": False,
                "TOKEN": "c1WrveD3IE_em9B8YcqfNK:APA91bH-fpfO_bLbLYs15t60OQrcb2E9NLdb9b4Ef0-ahfmZzjT_wW9-HFOHsn_cxV3f4AtuIxkVYo49Kd8klIuor0WBKPzuQR-dJkyNWeJa8MQjMsXH6-S6PLkI8Ve6mLuWl1aK0xZ2",
                "ONESIGNAL_TOKEN": "c1WrveD3IE_em9B8YcqfNK:APA91bH-fpfO_bLbLYs15t60OQrcb2E9NLdb9b4Ef0-ahfmZzjT_wW9-HFOHsn_cxV3f4AtuIxkVYo49Kd8klIuor0WBKPzuQR-dJkyNWeJa8MQjMsXH6-S6PLkI8Ve6mLuWl1aK0xZ2",
                "SECUREID": "",
                "MODELID": "4508152d18f3a87a9ba07f4c678095d10d7fb67315698ab15ce9baec0ff5ba75",
                "DEVICE_TOKEN": "A8590B2934BC754E3988EBA36F03B1FD47CD612987F9DA8FA9BE405B50D85C85",
                "isNFCAvailable": True,
                "checkSum": "e4GK93HokpEqW2rmtV3PK1Hq+AY44CpWmcagLsEIi1A2V8v8lUSs8Oqwqi/Ni4swS54fHhpcfD0oNlNIwOHZxA==",
                "publicKey": os.getenv("public_key"),
                "sHash": "ad71ed3ed34d15c6c5aaaf238bd7658aab50814e2df47bde72c119f2763e9ce0",
            },
            "appVer": 42120,
            "appCode": "4.2.12",
            "lang": "vi",
            "deviceName": "iPhone 12 Pro Max",
            "deviceOS": "ios",
            "channel": "APP",
            "buildNumber": 0,
            "appId": "vn.momo.platform",
            "cmdId": "1770089902658000000",
            "time": 1770089902658,
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"https://owa.{BASE_URL_API}public/login",
                headers=headers,
                json=payload,
            ) as response:
                if response.status == 200:
                    jsonData = await response.json()
                    return jsonData
                else:
                    raise Exception(f"Login failed with status code {response.status}")
    except Exception as e:
        print(f"Login got a {e}")
        raise Exception(f"Login failed {e}")


async def getTransactionHistory(headers):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f"https://api.momo.vn/transhis/api/transhis/chunks?client=sync_app&chunkSize=20&startDate=2025-02-03T00%3A00%3A00&endDate=2026-02-03T23%3A59%3A59&dbPart=0&page=0&requestId={str(datetime.now().timestamp()).replace('.', '')}&buildNumber=10393",
                headers=headers,
            ) as response:
                if response.status == 200:
                    jsonData = await response.json()
                    if jsonData:
                        return jsonData["momoMsg"]
                else:
                    raise Exception(
                        f"Get transaction history failed with status code {response.status}"
                    )
    except Exception as e:
        print(f"Get transaction history got a {e}")
        raise Exception(f"Get transaction history failed {e}")

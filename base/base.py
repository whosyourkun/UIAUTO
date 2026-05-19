import time, datetime, os
import uiautomator2 as u2
from config import pathConfig


class myDevices():
    def __init__(self):
        self.dev = u2.connect()
        time.sleep(1)
        self.dev.wait_timeout = 5
        # self.dev.click_post_delay(0.5)

    def getDevInfo(self)->dict:
        return self.dev.info

    def startApp(self, appName):
        self.dev.app_start(appName)

    def waitByText(self, ele: str, timeout=5):
        res = self.dev(text=ele).wait(timeout=timeout)
        return res

    def clickByText(self, ele):
        self.dev(text=ele).click()

    def waitById(self, ele, timeout=5):
        res = self.dev(resourceId=ele).wait(timeout=timeout)
        return res

    def clickById(self, ele):
        self.dev(resourceId=ele).click()

    def waitByXpath(self, ele, timeout=5):
        res = self.dev.xpath(ele).wait(timeout=timeout)
        return res

    def clickByXpath(self, ele: str):
        self.dev.xpath(ele).click()

    def clickByXY(self, x, y):
        self.dev.click(x=x, y=y)

    def sendTextById(self, ele, text):
        self.dev(resourceId=ele).send_keys(text)

    def swip(self, x, y, endX, endY, duration=0.5):
        self.dev.swipe(x, y, endX, endY, duration)

    def getCenterByXpath(self, ele):
        x, y = self.dev.xpath(xpath=ele).center()
        return x, y

    def getScreenshot(self,msg):
        tm = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
        path =os.path.join(pathConfig.temps_path,f'{tm}')
        self.dev.screenshot(f'{path}_{msg}.png')
        return f'{path}_{msg}.png'

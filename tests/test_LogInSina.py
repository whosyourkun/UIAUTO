'''
登录新浪微博
'''
import logging,allure
import pytest,time
from base import base

packageName = 'com.sina.weibo'

@pytest.mark.uc
def test_logInSina(logger):
    with allure.step('链接设备'):
        try:
            dev = base.myDevices()
            logger.info('设备链接成功')
        except Exception as e:
            logger.error(f'设备链接失败')
            raise '设备链接失败'

    with allure.step('开启app'):
        try:
            logger.info('开启新浪微博app')
            dev.startApp(appName=packageName)
        except Exception as e:
            logger.error(f'开启app失败')
            screenShot = dev.getScreenshot('开启app失败')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '开启app失败'

    with allure.step('同意用户协议和隐私条款'):
        try:
            logger.info('等待用户协议和隐私条款出现')
            res = dev.waitByText(ele='用户协议和隐私条款',timeout=60)
            assert res
            time.sleep(3)
        except Exception as e:
            logger.error(f'未等待到用户协议和隐私条款出现')
            screenShot = dev.getScreenshot('协议和隐私条款')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '未等待到用户协议和隐私条款出现'

        try:
            logger.info('点击同意并继续')
            dev.clickByText('同意并继续')
            time.sleep(3)
            logger.info('等待授权弹窗出现')
            res = dev.waitById(ele='com.android.permissioncontroller:id/permission_message',timeout=120)
            assert res
            time.sleep(3)
        except Exception as e:
            logger.error(f'授权弹窗未出现')
            screenShot = dev.getScreenshot('授权弹窗')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '授权弹窗未出现'

    with allure.step('进入微博首页'):
        try:
            logger.info('点击允许')
            dev.clickById(ele='com.android.permissioncontroller:id/permission_allow_button')
            time.sleep(3)
            logging.info('等待左下角我的出现')
            res = dev.waitByXpath(ele='(//android.widget.FrameLayout)[37]',timeout=5)
            assert res
            time.sleep(3)
        except Exception as e:
            logger.error('未进入微博首页')
            screenShot = dev.getScreenshot('微博首页')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '没有进入微博首页'

    with allure.step('进入登录页面'):
        try:
            logger.info('点击我')
            # x,y=dev.getCenterByXpath(ele='(//android.widget.FrameLayout)[60]')
            # logger.info(f'获取到我的坐标为：{x},{y}')
            # time.sleep(1)
            # logger.info('点击我的坐标')
            # dev.clickByXY(x=x,y=y)
            devInfo = dev.getDevInfo()
            dev.clickByXY(devInfo['displayWidth']*0.9,devInfo['displayHeight']*0.98)
            time.sleep(3)
            logger.info('等待登录界面出现')
            res = dev.waitById(ele='com.sina.weibo:id/tv_login_sms_title',timeout=30)
            assert res
            time.sleep(3)
        except Exception as e:
            logger.error('登录界面未出现')
            screenShot = dev.getScreenshot('登录界面')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '登录界面未出现'

    with allure.step('登录微博'):
        try:
            logger.info('点击邮箱登录')
            dev.clickById(ele='com.sina.weibo:id/iv_psw')
            time.sleep(1)
            logger.info('输入账号：535362810@qq.com')
            dev.sendTextById(ele='com.sina.weibo:id/et_login_view_uname',text='535362810@qq.com')
            time.sleep(1)
            logger.info('输入密码: zdk19930323')
            dev.sendTextById(ele='com.sina.weibo:id/et_login_view_psw',text='zdk19930323')
            time.sleep(3)
            logger.info('点击登录')
            dev.clickById(ele='com.sina.weibo:id/btn_login_view_psw')
            logger.info('等待用户协议与隐私条款')
            dev.waitByText(ele='用户协议与隐私条款',timeout=5)
            logger.info('点击同意并登录')
            dev.clickByText(ele = '同意并登录')
            time.sleep(3)
        except Exception as e:
            logger.error(f'登录失败')
            screenShot = dev.getScreenshot('登录失败')
            allure.attach.file(screenShot,name='失败截图',attachment_type=allure.attachment_type.PNG)
            raise '登录失败'
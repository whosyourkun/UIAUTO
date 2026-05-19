import pytest, os, datetime,subprocess
from util import get_devices, getLogger, deviceInit
from config import pathConfig


@pytest.fixture(scope="session", autouse=False)
def logger():
    Logger = getLogger.Logger()
    logPath = os.path.join(pathConfig.logs_path, f'{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}_log.log')
    Logger.setFileHandler(logPath)
    return Logger.logger


@pytest.fixture(scope="session", autouse=True)
def getDevice(logger):
    '''
    判断是否链接了设备
    :param logger:
    :return:
    '''
    deviceList = get_devices.get_devices()
    try:
        if len(deviceList) == 1:
            logger.info(f'链接的设备为{deviceList[0]}')
            return deviceList
        elif len(deviceList) > 1:
            logger.error(f'链接的设备有{deviceList}')
        else:
            raise Exception('链接的设备大于1个！！！')
    except Exception as e:
        raise '未连接设备/链接的设备数大于1'


@pytest.fixture(scope="session", autouse=True)
def testInit(logger):
    '''
    setup and teardown
    :param logger:
    :return:
    '''
    deviceInit.set_ATX(logger)
    logger.info('test setup.....')
    reportsList = subprocess.check_output(['ls', '-r', f'{pathConfig.reports_path}'], text=True).split()
    if reportsList:
        logger.info(f'清理历史reports:{reportsList}')
        for report in reportsList:
            cmd = f'rm -rf {pathConfig.reports_path}/{report}'
            logger.info(f'执行命令{cmd}')
            subprocess.check_output(cmd.split(), text=True)
    else:
        logger.info('无历史reports')
    yield
    logger.info('test teardown.....')
    cmd = 'adb shell pm clear com.sina.weibo'
    logger.info(f'执行命令:{cmd}')
    res = subprocess.check_output(cmd.split(), text=True)
    logger.info(f'命令执行结果：{res}')
    tempsList = subprocess.check_output(['ls', f'{pathConfig.temps_path}'], text=True).split()
    logger.info(f'tempsList:{tempsList}')
    if tempsList:
        logger.info(f'暂存截图为：{tempsList}')
        for temp in tempsList:
            cmd = f'rm -rf {pathConfig.temps_path}/{temp}'
            logger.info(f'执行命令：{cmd}')
            subprocess.check_output(cmd.split(),text=True)
    else:
        logger.info('temps文件夹下无文件')
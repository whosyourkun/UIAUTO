import subprocess,logging

def set_ATX(logger:logging.Logger):
    get_packages = subprocess.check_output(['adb','shell','pm','list','packages','-3'],text=True)
    print(get_packages.split())
    if 'package:com.github.uiautomator' in get_packages.split():
        logger.info('已安装ATX,无需再次安装')
    else:
        logger.info('开始安装ATX')
        subprocess.run('python -m uiautomator2 init',shell=True)
        logger.info('ATX安装完成')

if __name__ == '__main__':
    set_ATX()
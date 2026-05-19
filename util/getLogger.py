import logging,os
from config import pathConfig
import datetime

class Logger():
    def __init__(self,level = logging.DEBUG,formatter = '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'):
        # 创建一个日志记录器，名称
        self.logger = logging.Logger('__name__')
        self.formatter = logging.Formatter(formatter)
        self.logger.handlers.clear()
        self.setStreamHandler(level=level)
        

    def setStreamHandler(self,level=logging.INFO):
        # 设置控制
        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(level)
        stream_handler.setFormatter(self.formatter)
        self.logger.addHandler(stream_handler)

    def setFileHandler(self,path,level=logging.INFO):
        # 设置文件
        fileHandler = logging.FileHandler(path)
        fileHandler.setLevel(level)
        fileHandler.setFormatter(self.formatter)
        self.logger.addHandler(fileHandler)


if __name__ == '__main__':
    Logger = Logger()
    logPath = os.path.join(pathConfig.logs_path,f'{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}_log.log')
    Logger.setFileHandler(logPath)
    Logger.logger.info('This is a test log message.')
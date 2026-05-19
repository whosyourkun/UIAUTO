# 环境
1. 虚拟环境.venv
2. 开启方式
   1. cd ./.venv/bin
   2. source activate

# 报告使用的allure
1. 需要先安装allure：https://github.com/allure-framework/allure2/releases
2. 生成报告后命令行运行命令：allure serve ./reports

# 元素定位方式采用的uiauto工具
1. 安装方式：pip install -U uiautodev -i https://pypi.doubanio.com/simple
2. 调用方式：命令行工具运行 uiauto.dev
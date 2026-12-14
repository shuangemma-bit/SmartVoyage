"""
需求:管理SmartVoyage项目的配置信息，包括大模型、数据库、日志等配置思路步骤:
1.定义项目根目录路径
2.设置环境变量(生产/测试/开发/预生产)
3.创建Config类管理所有配置项
4.配置大模型参数(API地址、密钥、模型名称)
5、配置数据库参数(主机、用户名、密码、数据库名)
6.配置日志文件路径
7、配置票务查询接口地址
8.配置意图映射字典
9、实现根据环境获取不同数据库配置的方
"""

import os
from dotenv import load_dotenv
load_dotenv()

# 项目根目录
project_root = os.path.dirname(os.path.abspath(__file__))
#print(project_root)

# 生产环境
# env = "prod"
# 测试环境
# env = "test"
# 开发环境
env = "dev"
# 预生产环境
# env = "pre_prod"

#定义配置文件
class Config:

    def __init__(self):
        # 大模型配置
        self.base_url = "https://api.deepseek.com"
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.model_name = "deepseek-flash"

        # mysql数据库配置
        self.host = 'localhost'
        self.user = 'smart_voyage'  # 不是root
        self.password = '123456'
        self.database = 'travel_rag'

        #日志配置
        self.log_file = os.path.join(project_root, 'logs', 'logs/app.log')

        # 意图预设
        self.intent = {
            "weather": "WeatherQueryAssistant",
            "flight": "TicketAssistant",
            "train": "TicketAssistant",
            "concert": "TicketAssistant",
            "order": "TicketAssistant",
            "car_rental": "TripAssistant",
            "tour_group": "TripAssistant",
            "insurance": "TripAssistant",
            "trip_order": "TripAssistant",
        }

        self.temperature = 0.1  # 大模型的随机性

        # 天气数据源配置
        # 可选值："database"（从数据库获取） / "api"（直接从和风API获取）
        self.weather_source = "api"

        #和风天气API配置
        self.weather_api_key = os.getenv("WEATHER_API_KEY")
        self.weather_base_url = "https://ng5u9yu9y2.re.qweatherapi.com"
        self.weather_api_host = "ng5u9yu9y2.re.qweatherapi.com"
        self.weather_timezone = "Asia/Shanghai"

        #天气监控城市列表
        # 查询天气的城市映射
        self.city_codes = {
            # --- 一线及新一线热门 ---
            "北京": "101010100",
            "上海": "101020100",
            "成都": "101270101"
        }

        # 天气定时更新调度时间（北京时间）
        self.weather_schedule_time = "01:00"

        # Milvus 向量数据库配置
        self.milvus_host = "localhost"
        self.milvus_port = 19530
        self.tour_group_collection = "tour_groups"

        # Qwen Embedding API 配置
        self.embedding_url = "https://dashscope.aliyuncs.com/compatible-mode/v1/embeddings"
        self.embedding_dim = 1024

if __name__ == '__main__':
    print(Config().log_file)

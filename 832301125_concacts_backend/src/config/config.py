# 配置文件
class Config:
    # 数据库配置
    DATABASE = {
        'name': 'contacts.db',
        'path': './data/'
    }
    
    # API配置
    API_PREFIX = '/api'
    PORT = 3000
    HOST = '0.0.0.0'
    
    # CORS配置
    CORS_ORIGINS = ['*']
    
    # 日志配置
    LOG_LEVEL = 'INFO'
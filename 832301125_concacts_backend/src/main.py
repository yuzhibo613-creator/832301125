from .app import create_app
from .config.config import Config

if __name__ == '__main__':
    # 创建应用实例
    app = create_app()
    
    # 启动服务器
    print(f"服务器启动在 http://{Config.HOST}:{Config.PORT}")
    print(f"API文档: http://{Config.HOST}:{Config.PORT}/")
    print(f"健康检查: http://{Config.HOST}:{Config.PORT}/health")
    
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=True
    )
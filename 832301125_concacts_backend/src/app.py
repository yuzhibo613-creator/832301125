from flask import Flask
from flask_cors import CORS
from .config.config import Config
from .controller.contacts import contacts_bp

def create_app():
    # 创建Flask应用
    app = Flask(__name__)
    
    # 配置CORS
    CORS(app, origins=Config.CORS_ORIGINS)
    
    # 注册蓝图
    app.register_blueprint(contacts_bp, url_prefix=Config.API_PREFIX)
    
    # 根路由
    @app.route('/')
    def index():
        return {
            'message': '通讯录API服务',
            'version': '1.0.0',
            'endpoints': {
                'get_all_contacts': 'GET /api/contacts',
                'get_contact': 'GET /api/contacts/<id>',
                'create_contact': 'POST /api/contacts',
                'update_contact': 'PUT /api/contacts/<id>',
                'delete_contact': 'DELETE /api/contacts/<id>',
                'search_contacts': 'GET /api/contacts?q=<query>'
            }
        }
    
    # 健康检查端点
    @app.route('/health')
    def health_check():
        return {'status': 'healthy'}
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host=Config.HOST, port=Config.PORT, debug=True)
def register_routes(app):
    from .hello import bp as hello_bp
    app.register_blueprint(hello_bp)

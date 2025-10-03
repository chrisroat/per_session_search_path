import os

import flask
import flask_sqlalchemy
from sqlalchemy import event

db = flask_sqlalchemy.SQLAlchemy()


def create_app():
    app = flask.Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
    db.init_app(app)
    with app.app_context():
        # @event.listens_for(db.engine, "connect", insert=True)
        # def set_search_path(dbapi_connection, connection_record):
        #     schema_name = "test"
        #     existing_autocommit = dbapi_connection.autocommit
        #     dbapi_connection.autocommit = True
        #     cursor = dbapi_connection.cursor()
        #     cursor.execute("SET SESSION search_path='%s'" % schema_name)
        #     cursor.close()
        #     dbapi_connection.autocommit = existing_autocommit

        @event.listens_for(db.engine, "connect")
        def connect(dbapi_connection, conn_rec):
            cursor = dbapi_connection.cursor()
            cursor.execute("SET search_path TO test")
            cursor.close()
            dbapi_connection.commit()  # <--- important bit

        # @event.listens_for(db.engine, "checkout")
        # def set_schema(dbapi_connection, connection_record, connection_proxy):
        #     cursor = dbapi_connection.cursor()
        #     try:
        #         sql_command = "SET search_path TO test"
        #         cursor.execute(sql_command)
        #     finally:
        #         cursor.close()

    return app

from website import create_app
import os

app = create_app()

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "0") == "1")





# from website import create_app, create_database
#
# app=create_app()
# if __name__=="__main__":
#     create_database(app,db_path)
#     app.run(debug=True)

# from website import create_app
# import os
#
# app = create_app()
#
# # If you want to call create_database manually from main.py
# db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "website", "database.db")
# from website import create_database
# create_database(app, db_path)
#
# if __name__ == "__main__":
#     app.run(debug=True)

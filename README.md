# To-do list
A simple to-do list REST API built with FastAPI.

![Picture of the FastAPI docs](/assets/docs.png)

# Setup
1. Make your own SQL database following the schema in schemas.py

2. Add the credentials into a .env file with the template (change your_xxx_here according to what you've named them):

        DB_USER = your_username_here
        DB_PASS = your_password_here
        DB_HOST = your_host_here
        DB_NAME = your_database_name_here

3. Install the dependencies:
        
        pip install -r requirements.txt

4. Run the following command in cmd:

        uvicorn main:app --reload

5. Open http://127.0.0.1:8000/docs in your browser
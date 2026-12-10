# Notes

Web application for writing notes with intentional security flaws.

Start up instructions:

1. Clone the repository to your computer.
2. Change the working directory to the repository's root directory.
3. Create a virtual environment with the command:
```
$ python3 -m venv venv  
```
4. Activate the virtual environment with the command:
```
$ source venv/bin/activate
```
5. Install the dependencies with the command:
```
$ pip install -r ./requirements.txt
```
6. Synchronize database state with the command:
```
python3 manage.py migrate
```
7. Run the server with the command:
```
python3 manage.py runserver
```
8. Now the application can be accessed by going to http://localhost:8000 on your web browser.

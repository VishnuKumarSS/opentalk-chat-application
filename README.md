# OpenTalk

<a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/opentalk.png" alt="OpenTalk: a chat room with messages between two people"></a>

<p>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/opentalk-2.png" width="49%" alt="OpenTalk: the list of rooms with each one's last message"></a>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/opentalk-3.png" width="49%" alt="OpenTalk: the Register form"></a>
</p>

A Django-powered chat application allowing users to create asynchronous chat rooms. Each room is accessible to all users, providing a platform to archive their conversations. Registration and login are mandatory for using the chat application.

Django's channels were utilized to handle asynchronous operations, enabling bidirectional communication between the client and server. This implementation guaranteed smooth message delivery. By leveraging Django's channels, the application facilitated seamless message transmission, greatly enhancing the overall user experience.

Before accessing the chat application's features and engaging in real-time communication, user registration is a necessary initial step.

## 🚀 Features
- Image upload functionality
- Asynchronous chat rooms makes Instant message loading and real time communication without the need of page reload using websockets
- Chat rooms/spaces with seperate chat style for current user and other users
- Dashboard with list of rooms to join

## Screenshots

Register and sign in:

<p>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/register.png" width="49%" alt="The Register form, with a username and the password twice"></a>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/sign-in.png" width="49%" alt="The Sign in form, with a username and a password"></a>
</p>

A room before you sign in and the list of rooms:

<p>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/join-room.png" width="49%" alt="The Python room asking a visitor to sign in or register"></a>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/rooms.png" width="49%" alt="The list of rooms, each with its last message, beside a field to open a new room"></a>
</p>

A room with messages and a room with no messages yet:

<p>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/room.png" width="49%" alt="The OpenTalk room, with messages from two people and the other rooms on the left"></a>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/empty-room.png" width="49%" alt="The Testroom room, with no messages yet"></a>
</p>

Send an image and an image in a room:

<p>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/send-image.png" width="49%" alt="The Send an image form, with a title and a chosen file"></a>
  <a href="https://github.com/VishnuKumarSS/opentalk-chat-application"><img src="docs/images/screens/image-in-room.png" width="49%" alt="The Python room, with an image sent as a message"></a>
</p>

## 📚 What I've learned
- Focused a lot on learning websockets and django channels
- Learnt the MongoDB integration in python using pymongo
- Asynchronous bi-directional communication
- And much more...


## ⚡ Main Technologies
<code>Python</code> <code>Django</code> <code>HTML</code> <code>CSS</code> <code>Postgresql</code> <code>Websockets</code> <code>Django Channels</code> <code>MongoDB</code>
## ⚙️ Installation
```bash
# Clone the repository to your local machine.
git clone https://github.com/VishnuKumarSS/opentalk-chat-application.git
```
**Create & Activate the Virtual Environment:**
```bash
# Create the virtual environment
$ python -m venv venv

# Activate the virtual environment in Windows (In git bash)
$ source venv/Scripts/activate
# Activate the virtual environment in Linux/Mac
$ source venv/bin/activate
```
**Install the required python packages:**
```bash
$ pip install -r requirements.txt
```
## Run the application:
**Create the .env file:**
```bash
$ cp .env.example .env

# Make a secret key, and paste it into .env as SECRET_KEY. Fill in the database details too.
$ python -c "import secrets; print(secrets.token_urlsafe(50))"
```
**Start it:**
```bash
# Create and Apply migrations
$ python manage.py makemigrations chat
$ python manage.py migrate

# Create superuser to help managing for the first time
$ python manage.py createsuperuser

# To start the Django server
$ python manage.py runserver
```
**View the app:**
> Open http://127.0.0.1:8000/ (or the address shown in your console) in your web browser to view the app.

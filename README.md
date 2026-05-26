Simple Flask Todo App using SQLAlchemy and SQLite database.

For styling [semantic-ui](https://semantic-ui.com/) is used.

### Setup
Create project with virtual environment

```console
$ mkdir myproject
$ cd myproject
$ python3 -m venv venv
```

Activate it
```console
$ . venv/bin/activate
```

or on Windows
```console
venv\Scripts\activate
```

Install Flask
```console
$ pip install Flask
$ pip install Flask-SQLAlchemy
```

Set environment variables in terminal
```console
$ export FLASK_APP=app.py
$ export FLASK_ENV=development
```

or on Windows
```console
$ set FLASK_APP=app.py
$ set FLASK_ENV=development
```

Run the app
```console
$ flask run
```

## REST API Feature Added

A REST API CRUD feature was added to the original Flask Todo application.

### Added API Endpoints

#### Get all todos


```http
GET /api/todos
```

#### Get one todo

```http
GET /api/todos/<id>
```

#### Create a todo

```http
POST /api/todos
```

Example JSON body:

```json
{
    "title": "Study Flask API"
}
```

#### Update a todo

```http
PUT /api/todos/<id>
```

Example JSON body:

```json
{
    "title": "Updated Todo",
    "complete": true
}
```

#### Delete a todo

```http
DELETE /api/todos/<id>
```

### Testing

The REST API feature was tested using pytest.

Test coverage includes:
- Positive test cases
- Negative test cases
- CRUD operation testing
- Error handling validation

Run tests with:

```console
pytest
```

Run coverage check with:

```console
pytest --cov=app
```

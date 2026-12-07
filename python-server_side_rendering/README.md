# Python - Server-Side Rendering

## Description

This project introduces server-side rendering using Python,
Flask, and Jinja to generate dynamic web applications and
display data from JSON, CSV, and SQLite databases.

## Learning Objectives

- Understand server-side rendering.
- Understand client-side rendering.
- Generate personalized templates.
- Handle files and exceptions.
- Create Flask applications.
- Render HTML templates using Jinja.
- Create reusable headers and footers.
- Use loops and conditions in templates.
- Read JSON and CSV files.
- Create and query SQLite databases.
- Handle URL query parameters.
- Filter products by ID.
- Handle invalid inputs and database errors.

## Project Files

| File | Description |
| --- | --- |
| task_00_intro.py | Generates personalized invitations. |
| task_01_jinja.py | Creates basic Flask web pages. |
| task_02_logic.py | Displays dynamic items using JSON. |
| task_03_files.py | Displays products from JSON or CSV. |
| task_04_db.py | Displays products from JSON, CSV, or SQLite. |
| create_database.py | Creates and populates the SQLite database. |
| items.json | Stores the list of items. |
| products.json | Stores products in JSON format. |
| products.csv | Stores products in CSV format. |
| products.db | Stores products in a SQLite database. |
| templates/index.html | Home page template. |
| templates/about.html | About page template. |
| templates/contact.html | Contact page template. |
| templates/header.html | Reusable navigation header. |
| templates/footer.html | Reusable footer. |
| templates/items.html | Dynamic items list. |
| templates/product_display.html | Dynamic product table. |

## Database

The products.db database contains a Products table
with the following columns:

| Column | Type |
| --- | --- |
| id | INTEGER PRIMARY KEY |
| name | TEXT |
| category | TEXT |
| price | REAL |

## Usage

Create the SQLite database:

    python3 create_database.py

Run the Flask application:

    python3 task_04_db.py

## Routes

| Route | Description |
| --- | --- |
| / | Home page in Task 1 and Task 2. |
| /about | About page in Task 1 and Task 2. |
| /contact | Contact page in Task 1 and Task 2. |
| /items | Displays items from JSON in Task 2. |
| /products?source=json | Displays JSON products. |
| /products?source=csv | Displays CSV products. |
| /products?source=sql | Displays SQLite products in Task 4. |
| /products?source=sql&id=1 | Filters SQLite products by ID. |

## Error Handling

- Wrong source: Invalid or missing source parameter.
- Product not found: Requested product ID does not exist.
- Database error: SQLite database operation failed.
- Error reading data: File reading or parsing failed.

## Technologies

- Python
- Flask
- Jinja
- HTML5
- JSON
- CSV
- SQLite
- SQL
- Pycodestyle
- Git and GitHub

## Repository

https://github.com/harryPerez14495/holbertonschool-higher_level_programming

## Author

**Harry Perez**

- Holberton School
- Cohort 30
- Puerto Rico

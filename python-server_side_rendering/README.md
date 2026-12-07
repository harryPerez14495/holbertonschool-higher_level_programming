# Python - Server-Side Rendering

## Description

This project introduces server-side rendering using Python,
Flask, and Jinja to create dynamic web applications and
display data from multiple sources.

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
- Handle query parameters.
- Filter products by ID.
- Handle invalid inputs.

## Project Files

| File | Description |
| --- | --- |
| task_00_intro.py | Generates personalized invitations. |
| task_01_jinja.py | Creates basic Flask web pages. |
| task_02_logic.py | Displays dynamic items using JSON. |
| task_03_files.py | Displays products from JSON or CSV. |
| items.json | Stores the list of items. |
| products.json | Stores product data in JSON format. |
| products.csv | Stores product data in CSV format. |
| templates/index.html | Home page template. |
| templates/about.html | About page template. |
| templates/contact.html | Contact page template. |
| templates/header.html | Reusable navigation header. |
| templates/footer.html | Reusable footer. |
| templates/items.html | Dynamic items list template. |
| templates/product_display.html | Dynamic product table. |

## Routes

| Route | Description |
| --- | --- |
| / | Home page. |
| /about | About page. |
| /contact | Contact page. |
| /items | Displays items from JSON. |
| /products?source=json | Displays JSON products. |
| /products?source=csv | Displays CSV products. |
| /products?source=json&id=1 | Filters products by ID. |

## Error Handling

- Wrong source: Invalid or missing source parameter.
- Product not found: The requested product ID does not exist.

## Technologies

- Python
- Flask
- Jinja
- HTML5
- JSON
- CSV
- Pycodestyle
- Git and GitHub

## Repository

https://github.com/harryPerez14495/holbertonschool-higher_level_programming

## Author

**Harry Perez**

- Holberton School
- Cohort 30
- Puerto Rico

# PyScript Password Generator

A lightweight, serverless web application that allows users to register their email and choose between setting a custom password or generating a secure, random 8-character password. 

This project demonstrates the power of **PyScript**, running pure Python logic directly inside the web browser without requiring a backend framework like Flask or Django.

## Features

- **Front-End Design:** Clean and responsive user interface built with HTML5 and CSS3.
- **Python in Browser:** Utilizes PyScript to handle core application logic natively on the client side.
- **Dynamic UI:** Automatically toggles the custom password input field based on the user's choice.
- **Random Generator:** Generates secure, randomized passwords using Python's `random` capability.

## Project Structure

```text
├── index.html   # Front-end user interface and PyScript configuration
└── main.py      # Core Python application logic and DOM manipulation
How to Run Locally
Important Note: Since PyScript fetches external scripts dynamically, opening the index.html file directly via double-click might trigger browser CORS security restrictions. Follow the steps below to run it correctly.

Choose One of the Following Methods:
Method 1: Using Python's Built-in Server (Recommended)
Open your terminal or command prompt inside the project directory.

2:Start a quick local server by running this command:
python -m http.server 8000
3:Open your web browser and go to: http://localhost:8000

Method 2: Using VS Code Extensions
1:Install the Live Server or Live Preview extension from the VS Code Marketplace.
2:Open index.html in VS Code, right-click anywhere inside the file, and select Open with Live Server.
3:Your default browser will automatically open the live web page.


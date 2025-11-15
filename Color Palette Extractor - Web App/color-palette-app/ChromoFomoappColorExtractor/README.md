# Color Palette Extraction Web Application

This project is a full-stack web application built using Flask that allows users to upload images, extract the main color palette using OpenCV and Numpy, and save the results in a database. The application also includes user management features.

## Features

- User registration and authentication
- Image upload functionality
- Extraction of color palettes from uploaded images
- Display of extracted palettes
- User profiles showing uploaded palettes

## Project Structure

```
color-palette-app
├── app
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── services.py
│   ├── static
│   │   └── css
│   │       └── style.css
│   └── templates
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── profile.html
│       └── register.html
├── uploads
├── config.py
├── requirements.txt
├── run.py
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd color-palette-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Configure the database settings in `config.py`.

## Usage

1. Run the application:
   ```
   python run.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000`.

3. Register a new account or log in with an existing account.

4. Upload an image to extract its color palette.

5. View your uploaded palettes in your profile.

## Technologies Used

- Flask
- OpenCV
- Numpy
- SQLAlchemy
- HTML/CSS
- JavaScript

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features you'd like to add.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
# Expenses Tracker

A Django web application for tracking personal expenses with full CRUD operations and summary statistics.

## Features

- **Category Management**: Organize expenses by categories
- **CRUD Operations**: Create, Read, Update, and Delete expenses
- **Expense Tracking**: Track expenses with title, amount, category, date, and description
- **Summary Dashboard**: View monthly totals, category breakdowns, and top expenses
- **Filtering**: Filter expenses by category and month
- **Admin Panel**: Full Django admin interface for managing categories and expenses

## Project Structure

```
expenses_tracker/
├── expenses_tracker/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── expenses/                   # Main app
│   ├── models.py              # Category and Expense models
│   ├── views.py               # CRUD views
│   ├── forms.py               # Django forms
│   ├── admin.py               # Admin configuration
│   ├── templates/             # HTML templates
│   └── static/                # CSS files
├── manage.py
└── README.md
```

## Setup Instructions

1. **Navigate to the project directory**:
   ```bash
   cd expenses_tracker
   ```

2. **Create and activate virtual environment** (recommended):
   
   On Windows (PowerShell):
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   
   On Windows (Command Prompt):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   
   On Linux/Mac:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install Django directly:
   ```bash
   pip install django
   ```

4. **Run migrations** to create the database:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** to access the admin panel:
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### Adding Categories

1. Go to the admin panel (http://127.0.0.1:8000/admin/)
2. Click on "Categories"
3. Add a new category (e.g., "Food", "Transport", "Entertainment")

### Adding Expenses

1. Click "Add Expense" in the navigation or on the home page
2. Fill in the expense details:
   - Title: Name of the expense
   - Amount: Cost in dollars
   - Category: Select from existing categories
   - Date: When the expense occurred
   - Description: Optional notes
3. Click "Add Expense"

### Viewing Expenses

- **Home Page**: View all expenses with filtering options
- **Expense Detail**: Click on any expense to view full details
- **Summary Page**: View monthly totals, category breakdowns, and statistics

### Editing/Deleting Expenses

- Click "Edit" on any expense to modify it
- Click "Delete" to remove an expense (with confirmation)

## Models

### Category
- `name`: Category name (unique)
- `description`: Optional description
- `created_at`: Timestamp

### Expense
- `title`: Expense title
- `amount`: Expense amount (decimal)
- `category`: Foreign key to Category
- `description`: Optional description
- `date`: Date of expense
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## URLs

- `/` - Home page (list all expenses)
- `/expense/<id>/` - Expense detail view
- `/expense/add/` - Add new expense
- `/expense/<id>/edit/` - Edit expense
- `/expense/<id>/delete/` - Delete expense
- `/summary/` - Summary and statistics page
- `/admin/` - Django admin panel

## Technologies Used

- Django 5.2+
- Python 3.x
- SQLite (default database)
- HTML/CSS

## Notes

- The project uses SQLite by default (suitable for development)
- For production, consider using PostgreSQL or MySQL
- Remember to change the SECRET_KEY in settings.py for production
- Set DEBUG = False for production deployments


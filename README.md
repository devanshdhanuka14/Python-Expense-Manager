# Personal Expense Manager (Django)

A simple Django-based personal expense manager app.

## Features
- User Signup, Login, Logout (Django auth)
- Add, view, edit, delete expenses (date, amount, category, description)
- Each user sees only their own expenses
- Dashboard with total expenses
- Clean Bootstrap UI

## Setup Instructions

1. **Create and activate a virtual environment**
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install requirements**
   ```sh
   pip install django
   ```

3. **Run migrations**
   ```sh
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (admin account)**
   ```sh
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```sh
   python manage.py runserver
   ```

6. **Access the app**
   - Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

- To access the admin panel, go to [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- All expenses are private to each user.

---

**Project structure follows standard Django conventions.**

---

MIT License

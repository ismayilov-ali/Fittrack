# FitTrack Pro ⚡

FitTrack Pro is a modern, comprehensive fitness analytics and tracking platform built with Django. It allows users to log their body measurements and uses scientific formulas to calculate vital body composition metrics such as Body Fat Percentage, V-Taper Ratio, Lean Body Mass (LBM), and BMI.

The application features a sleek, dark-themed interface with neon accents, providing a premium "Fitness Dashboard" experience.

## ✨ Features

- **Scientific Calculations Engine**: Accurately computes your metrics using established formulas:
  - **U.S. Navy Body Fat Formula**: Calculates body fat percentage based on height, neck, waist, and hip (for females) measurements.
  - **Lean Body Mass (LBM)**: Estimates fat-free mass.
  - **V-Taper Ratio**: Measures shoulder-to-waist ratio to track the aesthetic "Golden Ratio" (1.618).
  - **Body Mass Index (BMI)**: Standard weight-to-height ratio.
- **Comprehensive Measurement Logging**: Track core measurements (weight, height, neck, waist, shoulders, hip) alongside optional detailed metrics (chest, arm, forearm, wrist, thigh, calf).
- **Interactive Dashboard**: Visualizes your progress over time using dynamic `Chart.js` graphs for Weight, LBM, Body Fat, and V-Taper.
- **Historical Tracking**: View a detailed, paginated history of all past entries and see progress comparisons.
- **User Authentication & Profiles**: Secure sign-up, login, and personalized user profiles with goal tracking and avatars.
- **Modern UI/UX**: Fully responsive, glassmorphism-inspired dark theme built with generic CSS and Bootstrap 5.

## 🛠️ Technology Stack

- **Backend**: Python, Django 5.2
- **Database**: SQLite (Default, easily configurable to PostgreSQL)
- **Frontend**: HTML5, Vanilla CSS, Bootstrap 5, Chart.js
- **Icons**: Bootstrap Icons

## 🚀 Installation & Setup

Follow these instructions to run the project locally on your machine.

### Prerequisites

- Python 3.10+
- pip (Python package installer)

### 1. Clone or Download the Repository

```bash
cd fittrack-pro
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

You'll need Django, Pillow (for image processing), and django-crispy-forms.

```bash
pip install django pillow django-crispy-forms crispy-bootstrap5
```

### 4. Apply Database Migrations

Set up the SQLite database by running the migration commands:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Optional)

To access the Django admin panel, create a superuser account:

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and navigate to `http://127.0.0.1:8000/`.

## 📐 How to Take Measurements

For the most accurate results, follow these guidelines:
- **Height**: Standing completely straight, barefoot.
- **Weight**: In the morning, before eating.
- **Neck**: Just below the Adam's apple (larynx) for men, at the narrowest point for women.
- **Waist**: Across the navel (belly button), at the widest point for men, or the narrowest point for women.
- **Shoulders**: Across the widest point of the deltoids.
- **Hips (Women only)**: At the widest circumference of the buttocks.

## 📁 Project Structure

```
.
├── manage.py                # Django CLI utility
├── db.sqlite3               # SQLite database
├── fittrack/                # Core Django settings
├── tracker/                 # Main application
│   ├── models.py            # Database schema (FitnessEntry, UserProfile)
│   ├── forms.py             # Django Forms logic
│   ├── views.py             # Request handling and routing
│   ├── calculations.py      # Scientific formula logic
│   └── urls.py              # App routing
├── templates/               # HTML Templates
│   ├── base.html            # Core layout
│   └── tracker/             # App specific pages (dashboard, etc.)
└── static/
    └── css/
        └── style.css        # Global dark theme styling
```

## 📄 License

This project is open-source and available under the MIT License.

@echo off
setlocal
cd /d "%~dp0"
echo [1/5] Creating virtual environment if needed...
if not exist myvenv\Scripts\activate.bat py -m venv myvenv
call myvenv\Scripts\activate.bat
if errorlevel 1 goto error
echo [2/5] Installing dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto error
pip install -r requirements.txt
if errorlevel 1 goto error
echo [3/5] Creating database migrations...
python manage.py makemigrations organization
if errorlevel 1 goto error
echo [4/5] Applying database migrations...
python manage.py migrate
if errorlevel 1 goto error
echo [5/5] Creating admin account is the next manual step.
echo Run: python manage.py createsuperuser
echo Then run: python manage.py runserver
pause
exit /b 0
:error
echo.
echo Setup failed. Read the error shown above and check your Python installation / internet connection.
pause
exit /b 1

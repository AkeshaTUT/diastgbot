@echo off
echo Checking PostgreSQL...
pg_isready -h localhost -p 5432
if %ERRORLEVEL% NEQ 0 (
    echo PostgreSQL is not running!
    echo Please start PostgreSQL service and try again
    exit /b 1
)

echo Creating database...
createdb -h localhost -p 5432 -U postgres giftly

echo Initializing database...
python src/database/init_db.py

echo Starting bot...
python src/main.py
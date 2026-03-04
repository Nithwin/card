Write-Host "Creating Python virtual environment..." -ForegroundColor Green
python -m venv venv

Write-Host "`nActivating virtual environment..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

Write-Host "`nInstalling requirements..." -ForegroundColor Green
pip install --upgrade pip
pip install -r requirements.txt

Write-Host "`nSetup complete!" -ForegroundColor Green
Write-Host "`nTo activate the environment in the future, run:" -ForegroundColor Yellow
Write-Host ".\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "`nThen run your program with:" -ForegroundColor Yellow
Write-Host "python main.py" -ForegroundColor Cyan


Set-Location $PSScriptRoot

Write-Host "Instalando dependencias..." -ForegroundColor Cyan
python -m pip install -r requirements.txt -q

$port = 5000
if (netstat -ano | Select-String ":5000\s" | Select-String "LISTENING") {
    Write-Host "Puerto 5000 ocupado. Usando 5001..." -ForegroundColor Yellow
    $port = 5001
}

$env:FLASK_PORT = $port
Write-Host "RAG empaquetado: http://127.0.0.1:$port" -ForegroundColor Green
Write-Host "Deja esta terminal ABIERTA (no Ctrl+C)." -ForegroundColor Yellow
Write-Host "IA: ollama pull llama3.1:8b" -ForegroundColor Gray
python app.py

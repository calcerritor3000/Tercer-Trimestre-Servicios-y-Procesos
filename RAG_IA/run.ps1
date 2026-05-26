Set-Location $PSScriptRoot
python -m pip install -r requirements.txt
$port = 8000
$inUse = netstat -ano | Select-String ":$port\s" | Select-String "LISTENING"
if ($inUse) {
    Write-Host "Puerto $port ocupado. Usando 8002..." -ForegroundColor Yellow
    $port = 8002
}
Write-Host "RAG + IA interfaz: http://127.0.0.1:$port" -ForegroundColor Green
Write-Host "API tecnica:       http://127.0.0.1:$port/docs" -ForegroundColor Gray
Write-Host "Necesitas Ollama: ollama pull llama3.1:8b" -ForegroundColor Yellow
python -m uvicorn app:app --reload --port $port

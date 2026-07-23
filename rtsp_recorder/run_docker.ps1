# Define variables
$ImageName = "rtsp-recorder"
$ContainerName = "rtsp-recorder"
$HostPort = 8000
$OutputDir = Join-Path (Get-Location) "output"

# Create output directory if it doesn't exist
if (-Not (Test-Path -Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir | Out-Null
}

# Stop and remove existing container (if any)
$existing = docker ps -aq -f "name=$ContainerName"
if ($existing) {
    Write-Host "🛑 Stopping and removing existing container..."
    docker stop $ContainerName | Out-Null
    docker rm $ContainerName | Out-Null
}

# Run the Docker container
Write-Host "🚀 Running Docker container..."
docker run -d `
  -v "${OutputDir}:/output" `
  -p ${HostPort}:8000 `
  --name $ContainerName `
  $ImageName

Write-Host "✅ RTSP Recorder is running. Access it at: http://localhost:$HostPort"
#Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   
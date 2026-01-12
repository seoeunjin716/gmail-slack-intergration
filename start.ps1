# Gmail-Slack Integration 자동 시작 스크립트

Write-Host "Gmail-Slack Integration 시작 중..." -ForegroundColor Green

# 기존 컨테이너 중지 및 제거
Write-Host "기존 컨테이너 정리 중..." -ForegroundColor Yellow
docker-compose down

# 이미지 빌드
Write-Host "이미지 빌드 중..." -ForegroundColor Yellow
docker-compose build

# 컨테이너 시작
Write-Host "컨테이너 시작 중..." -ForegroundColor Yellow
docker-compose up -d

# 잠시 대기
Start-Sleep -Seconds 3

# 상태 확인
Write-Host "`n컨테이너 상태 확인 중..." -ForegroundColor Cyan
docker-compose ps

Write-Host "`n로그 확인 (최근 20줄):" -ForegroundColor Cyan
docker-compose logs --tail=20

Write-Host "`n서버가 실행되었습니다!" -ForegroundColor Green
Write-Host "API 엔드포인트: http://localhost:8001" -ForegroundColor Cyan
Write-Host "Health Check: http://localhost:8001/health" -ForegroundColor Cyan
Write-Host "`n로그 확인: docker-compose logs -f" -ForegroundColor Yellow
Write-Host "중지: docker-compose down" -ForegroundColor Yellow

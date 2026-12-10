Write-Host "===== ARKY CHECK ====="
Write-Host "--- versoes ---"
python --version
pip --version
git --version
gh --version
$PSVersionTable.PSVersion.ToString() | Out-Host
git config --global user.name
git config --global user.email
Write-Host "--- github cli ---"
gh auth status
Write-Host "--- pasta atual ---"
(Get-Location).Path | Out-Host
Get-ChildItem -Force -Name | Out-Host
Write-Host "--- gitignore ---"
Get-Content .gitignore | Out-Host
Write-Host "--- git ---"
git status --short --branch
git log --oneline -5
git remote -v
Write-Host "===== FIM ====="

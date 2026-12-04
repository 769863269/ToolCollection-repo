# 发布更新：重新生成索引 → 提交 → 推送到 GitHub
# 用法（在本目录右键“使用 PowerShell 运行”，或）：powershell -File .\发布更新.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

# 1. 重新生成 extera-plugins.json（自动算 sha256 / size / updated_at）
python .\update_index.py
if ($LASTEXITCODE -ne 0) { throw 'update_index.py 失败' }

# 2. 提交
$ver = (Select-String -Path '.\plugins\ToolCollection\ToolCollection.plugin' -Pattern "^__version__ = '(.+)'").Matches[0].Groups[1].Value
git add -A
git commit -m "ToolCollection $ver"
if ($LASTEXITCODE -ne 0) { Write-Host '没有变更需要提交' }

# 3. 推送（本机 ~/.git-credentials 里有 GitHub 凭据就用它，否则走 git 自己的认证）
$line = Get-Content "$HOME\.git-credentials" -ErrorAction SilentlyContinue | Where-Object { $_ -match 'github\.com' } | Select-Object -First 1
if ($line -match 'https://[^:]+:([^@]+)@') {
    $b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes('769863269:' + $Matches[1]))
    git -c http.extraHeader="Authorization: Basic $b64" push
} else {
    git push
}
if ($LASTEXITCODE -ne 0) { throw '推送失败' }
Write-Host "发布完成：ToolCollection $ver"

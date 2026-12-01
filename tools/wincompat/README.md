# Windows 相容墊片（colab CLI）

Google 的 `colab` 命令列工具（`google-colab-cli`）在匯入時就會 `import termios`，
Windows 沒有這個模組，因此一執行就崩潰。這個資料夾提供兩個空實作（`termios.py`、`tty.py`），
讓 CLI 可以在 Windows 上跑一般指令：`new`、`exec`、`run`、`ls`、`upload`、`download`、`stop`。

只有互動式終端（`colab ssh`、`colab repl`）需要真正的原始終端模式，在 Windows 上會失效，
其他功能不受影響。

## 安裝

把這個資料夾的路徑寫進目前虛擬環境的 `.pth` 檔即可（Python 啟動時會自動載入）：

```powershell
# 在專案根目錄、虛擬環境已啟用的情況下
$site = python -c "import sysconfig; print(sysconfig.get_paths()['purelib'])"
$target = (Resolve-Path "tools\wincompat").Path
Set-Content -Path (Join-Path $site "colab_wincompat.pth") -Value $target -Encoding ascii
```

驗證：

```powershell
python -c "import termios, tty; print('ok')"
colab --help
```

## 移除

```powershell
$site = python -c "import sysconfig; print(sysconfig.get_paths()['purelib'])"
Remove-Item (Join-Path $site "colab_wincompat.pth")
```

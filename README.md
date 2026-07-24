# Transit Route Demo

応募用の交通経路検索デモです。架空データで、FastAPIの検索APIと利用者向け画面を提供します。

## ローカル起動

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

ブラウザで `http://127.0.0.1:8000` を開きます。API仕様は `/docs` です。

## Render公開

1. このフォルダをGitHubリポジトリへ登録します。
2. Renderで「New +」からBlueprintを作成し、リポジトリを選択します。
3. `render.yaml` を検出したらデプロイします。
4. 発行されたURLをポートフォリオに登録します。

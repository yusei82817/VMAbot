from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="VMAbot API",
    description="AI-powered VRM Avatar Generation Service",
    version="0.1.0"
)

# リクエストボディのデータ型定義
class AvatarRequest(BaseModel):
    prompt: str
    style: str = "cyberpunk"

@app.get("/")
def read_root():
    return {"status": "ok", "message": "VMAbot API is running!"}

@app.post("/generate-avatar")
def generate_avatar(request: AvatarRequest):
    """
    ユーザーのテキストプロンプトを受け取り、VRM生成処理（今後ここにコアロジックを繋ぐ）を呼び出すエンドポイント
    """
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")
    
    # TODO: core/ ディレクトリのAI生成・変換処理を呼び出す
    # 暫定のモック応答
    return {
        "status": "processing",
        "received_prompt": request.prompt,
        "style": request.style,
        "vrm_url": None # 生成完了後にファイルのURLを返すようにする
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

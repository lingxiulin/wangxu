"""
王旭工笔花鸟 — GitHub Pages 部署脚本
首次使用时请在下方填入你的 GitHub 令牌（personal access token）
填好后运行：python deploy.py
"""
GITHUB_TOKEN = ""  # ← 在这里填入你的 GitHub 令牌

import urllib.request, urllib.error, urllib.parse, json, base64, os

TOKEN = GITHUB_TOKEN.strip()
if not TOKEN:
    print("错误：请先在脚本第 4 行填入你的 GitHub 令牌！")
    exit(1)

HEADERS = {"Authorization": f"token {TOKEN}", "Accept": "application/vnd.github.v3+json"}
REPO = "wangxu-artist"

def gh(method, path, data=None):
    url = f"https://api.github.com{path}"
    body = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=body, method=method, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read()), r.status
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read()), e.code
        except:
            return {"error": e.read().decode("utf-8", errors="replace")}, e.code

# 获取用户名
resp, status = gh("GET", "/user")
if status != 200:
    print(f"令牌无效或权限不足: {status} {resp}")
    exit(1)
USERNAME = resp["login"]
print(f"GitHub 用户名: {USERNAME}")

# 创建仓库
payload = {"name": REPO, "description": "王旭工笔花鸟 · 河北艺术职业学院", "private": False, "has_issues": True, "has_wiki": False}
resp2, status2 = gh("POST", "/user/repos", payload)
if status2 == 422:
    print("仓库已存在，直接使用。")
elif status2 not in (200, 201):
    print(f"创建仓库失败: {status2} {resp2}")
    exit(1)
else:
    print("仓库创建成功！")

base = "c:/Users/Administrator/WorkBuddy/20260408145407/wangxu-artist"
skip = {".git", ".github", ".workbuddy", "node_modules", "server.js", "测试报告.md",
        "deploy-gh.py", "deploy2.py", "enable-pages.ps1", "test-pages.ps1", "gitee-test2.py"}

def upload_file(filepath, content_bytes):
    rel = os.path.relpath(filepath, base).replace("\\", "/")
    if rel in skip:
        return
    encoded = base64.b64encode(content_bytes).decode("ascii")
    path_enc = urllib.parse.quote(rel, safe="/")
    url = f"/repos/{USERNAME}/{REPO}/contents/{path_enc}"
    try:
        existing, _ = gh("GET", url)
        sha = existing.get("sha") if isinstance(existing, dict) else None
    except:
        sha = None
    payload = {"message": f"Update {rel}", "content": encoded}
    if sha:
        payload["sha"] = sha
    resp, status = gh("PUT", url, payload)
    if status in (200, 201):
        print(f"  OK: {rel}")
    else:
        print(f"  FAIL: {rel} -> {status}")

print("\n上传文件...")
for root, dirs, files in os.walk(base):
    dirs[:] = [d for d in dirs if d not in {".git", ".github", ".workbuddy", "node_modules"}]
    for fname in files:
        fpath = os.path.join(root, fname)
        try:
            with open(fpath, "rb") as f:
                upload_file(fpath, f.read())
        except Exception as e:
            print(f"  ERROR: {fpath}: {e}")

print("\n开启 GitHub Pages...")
payload = {"source": {"branch": "main"}}
resp, status = gh("POST", f"/repos/{USERNAME}/{REPO}/pages", payload)
if status in (200, 201, 204):
    print("GitHub Pages 开启成功！")
else:
    print(f"Pages 状态: {status} {resp}")

print(f"\n部署完成！~2分钟后访问:")
print(f"https://{USERNAME}.github.io/{REPO}/")

failed_count = 0
logs = ["info login ok", "error login failed", "error login failed", "error login failed"]
for line in logs:
    if "error" in line:
        failed_count = failed_count + 1

if failed_count >= 3:
    print("警告: ログイン失敗が多い")
else:
    print("まだ大丈夫")
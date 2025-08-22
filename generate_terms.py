import os

# 读取模板内容
with open("terms_template.md", "r", encoding="utf-8") as f:
    template = f.read()

# 读取邮箱列表
with open("emails.txt", "r", encoding="utf-8") as f:
    emails = [line.strip() for line in f if line.strip()]

os.makedirs("docs", exist_ok=True)

for email in emails:
    content = template.replace("{{EMAIL}}", email)
    filename = f"docs/terms_{email.replace('@', '_at_').replace('.', '_')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

print("All terms files generated.")

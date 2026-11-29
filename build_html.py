with open("ai.arizonan.html", "r", encoding="utf-8") as f:
    html = f.read()

patch_tag = '<script src="ai-arizonan-patch.js"></script>\n</body>'
if 'ai-arizonan-patch.js' not in html:
    with open("ai-arizonan-patch.js", "r", encoding="utf-8") as p:
        patch_js = p.read()
    html = html.replace("</body>", f"<script>\n{patch_js}\n</script>\n</body>", 1)
    with open("ai.arizonan.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Done! ai.arizonan.html updated into a single file.")

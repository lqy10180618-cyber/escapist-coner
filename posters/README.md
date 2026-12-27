# escapist coner 海报备份

- 原始 JSON 记录：163 条
- 已上传独立海报：162 张
- 缺少海报：1 (title-1797697676508-1n52o)
- 每张图使用稳定作品 ID 命名，例如 `posters/demo-1.jpg`。
- `manifest.json` 保存作品 ID 到图片路径的映射。

## 下次更新

1. 在网站里导出最新的“完整备份” JSON。
2. 将文件保存到电脑。
3. 在本地仓库根目录运行：

   ```powershell
   python tools/extract_posters.py "C:\\path\\to\\latest-backup.json" --output-dir posters --manifest posters/manifest.json
   ```

4. 用 GitHub Desktop 查看变化，提交并 Push；或执行 `tools/update-posters.ps1`，它会提取海报并通过 Git 提交推送。

脚本不会删除旧图片。ID 不变时新海报会覆盖旧文件，新增作品会增加新文件。保留原始 JSON 作为完整恢复备份。

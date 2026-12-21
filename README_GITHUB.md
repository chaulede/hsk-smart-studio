# HSK Smart Studio — GitHub Pages 自动课程库说明

## 2 分钟部署步骤

1. 在 GitHub 新建一个公开仓库（例如 `hsk-smart-studio`）。
2. 把本压缩包解压后的所有文件上传到仓库根目录：
   - `index.html`（已集成所有功能：教学模式、笔顺动画奖励、汉字拆解/拼字、完整分词造句、自动补英文、GitHub 自动发现）
   - `lessons/` 文件夹（内含示例 `HSK3-2.txt` 和可选的 `manifest.json`）
3. 进入仓库 **Settings → Pages**，在 **Source** 选择 `Deploy from a branch`，分支选 **`main`**、目录选 **`/ (root)`**，保存即可。
4. 以后每次上传新课，只需把 `.md` 或 `.txt` 课件直接拖进 `lessons/` 文件夹（例如 `HSK3-3.md`、`HSK4-1_餐厅.txt`）：
   - 程序会自动通过 GitHub API（和可选 `manifest.json`）识别新文件并出现在 **`Active Lesson → GitHub Lessons`** 下拉菜单中。
   - 点击 **`Sync GitHub`** 可立即刷新课程列表（默认缓存 5 分钟）。
   - 支持直接分享单课链接给学生：`https://<你的用户名>.github.io/<仓库名>/?lesson=HSK3-2`
   - 若使用自定义域名，可在 URL 后加 `?repo=<用户名>/<仓库名>` 或直接填写 `index.html` 中的 `GITHUB_LESSONS_CONFIG.owner/repo`。

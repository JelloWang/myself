# daily-ai-notes

自动生成 AI 新闻日报，并从 FDE（Forward Deployed Engineer）视角点评应用落地。

## 怎么运作

- GitHub Actions 每天按 UTC 00:00（北京时间 08:00）调度。实际启动时间可能延后。
- 生成脚本从 RSS 抓取 AI 新闻，写入 `notes/YYYY-MM-DD.md`。日期取运行时的 UTC 日期。
- AI 接口遇到临时错误时，脚本最多调用三次。点评仍不可用时，脚本按公开标题生成 FDE 阅读要点，保留新闻链接，并在日报与 Actions 中标记降级。阅读要点只提供落地检查建议。
- 抓不到任何 AI 新闻时，运行失败且不生成日报。

## 手动测试

在仓库的 **Actions → daily-ai-notes** 页面点 **Run workflow**。运行会重新生成该 UTC 日期的日报，并提交内容变更。

## AI 点评配置

在仓库的 **Settings → Secrets and variables → Actions** 设置以下 Secrets。

| 名称 | 用途 |
|---|---|
| `API_KEY` | 模型接口密钥 |
| `BASE_URL` | OpenAI 兼容接口的基础 URL，通常以 `/v1` 结尾 |
| `MODEL` | 接口支持的模型 ID |

# 人民交通出版社交通 IP 展示网站

本仓库通过 GitHub Actions 发布[当前演示网站](https://publisher-transport-ip-2026.leslii6293.chatgpt.site/)的完整离线包。发布后的网页资源由 GitHub Pages 托管，浏览时无需连接原演示网站。

## 发布地址

https://leslii6293-alt.github.io/transport-ip-demo/

## 更新网站

演示网站内容更新后，在本仓库的 **Actions → Publish transport IP website → Run workflow** 手动运行一次，即可重新发布。工作流会下载演示网站的 `publisher-ip-offline.zip` 并检查首页文件。

首次发布如果提示 Pages 尚未启用，请在 **Settings → Pages → Build and deployment** 中选择 **GitHub Actions**，再重新运行工作流。

GitHub Pages 在中国内地的连通性取决于当地网络，无法保证所有地区始终稳定访问。

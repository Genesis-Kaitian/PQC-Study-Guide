# PQC后量子密码学学习项目

开天 Genesis 旗下的以太坊后量子密码学（PQC）共学网站，基于 MkDocs Material 构建为纯静态站点，视觉风格对齐开天官网（暖纸底、墨色、宋体与书法标题、细线与水墨元素），支持浅色 / 深色模式。

仓库地址：`https://github.com/Genesis-Kaitian/PQC-Study-Guide`

## 内容规模

- **43 讲正课**，分为 3 个部分、8 个阶段：
  - 起步（01–13 讲）：第一阶段 密码学如何工作、第二阶段 密码学为什么可以提供保障、第三阶段 以太坊如何使用密码学
  - 进阶（14–26 讲）：第四阶段 量子计算带来了什么变化、第五阶段 后量子密码学如何工作、第六阶段 以太坊为什么需要全面迁移
  - 研究（27–43 讲）：第七阶段 以太坊如何进行后量子迁移、第八阶段 研究以太坊 PQC 与毕业实践
- **8 篇阶段导读**，以及各阶段的阶段案例（`case.md`）与延伸阅读页（收束、图解、附页、毕业作品）。
- **全课资料页**：课程详情、全课导航（43 讲与 27 段阅读安排）、术语速查（99 个词）、原文索引（113 份资料）。
- **PQC 实验**：66 个实验（58 个随堂实验、7 个阶段综合实验、1 个毕业项目），按 8 个阶段分 8 个页面呈现，并提供离线实验包 `PQC-Labs-01-66-v1.2.zip` 直接下载。

## 目录结构

```text
.
├── .github/workflows/deploy.yml   # GitHub Pages 部署工作流
├── docs/                          # 所有 Markdown 正文与静态资源
│   ├── index.md                   # 首页（使用 overview.html 模板）
│   ├── beginner/stage-01..03/     # 起步部分：导读 index.md、讲次 NN.md、案例与附页
│   ├── advanced/stage-04..06/     # 进阶部分
│   ├── research/stage-07..08/     # 研究部分
│   ├── labs/                      # 实验总览 index.md、01.md–08.md 与离线 ZIP 包
│   ├── course-details.md          # 课程详情（不进侧边栏导航，首页与内页链接可达）
│   ├── course-nav.md              # 全课导航（not_in_nav，可搜索）
│   ├── glossary.md                # 术语速查
│   ├── references.md              # 原文索引
│   └── assets/                    # navigation.css、lesson.css 与 kaitian/ 品牌字体、印章 Logo、水墨素材
├── overrides/                     # Material 模板覆盖
│   ├── overview.html              # 首页布局（3 个部分、实验板块、全课资料卡片）
│   ├── lesson.html                # 讲次与导读页布局（加载 lesson.css）
│   ├── stage.html                 # 阶段落地页模板
│   └── partials/footer.html       # 上一讲 / 下一讲页脚（kind: case 时显示「上一篇 / 下一篇」）
├── mkdocs.yml                     # 站点配置与导航树
├── navigation.py                  # MkDocs hook：页脚翻页跳过导读等 index 页，按导航顺序串联正文页
├── requirements.txt               # 锁定依赖版本
└── .gitignore                     # 忽略 .venv/、site/、__pycache__/、.DS_Store 等
```

## 本地运行与构建

依赖 Python 3.8+（本地可用 3.9+，CI 使用 Python 3.12）：

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# 启动本地预览（127.0.0.1:8012）
# 加上 --watch overrides，修改 overrides/ 下的模板也会自动重建刷新
.venv/bin/mkdocs serve -a 127.0.0.1:8012 --watch overrides

# 严格构建静态站到 site/
.venv/bin/mkdocs build --strict
```

## GitHub Pages 与自定义域名部署

部署使用 `.github/workflows/deploy.yml`（GitHub 官方 `actions/configure-pages`、`actions/upload-pages-artifact`、`actions/deploy-pages`，通过 OIDC 鉴权，无需配置 Personal Access Token）。

1. 在 GitHub 仓库打开 **Settings → Pages → Build and deployment → Source**，选择 **GitHub Actions**。
2. 推送代码到 `main` 或 `master` 分支（或在 Actions 页面手动运行 `Deploy to GitHub Pages` 工作流），自动构建并发布。

`site_url` 的生成优先级（仅在 CI 构建时写入临时配置，不改动本地 `mkdocs.yml`）：

1. `mkdocs.yml` 中已显式填写的 `site_url`：原样保留；
2. 存在 `docs/CNAME` 且内容非空：使用 `https://<文件首行域名>/`；
3. 否则使用 `configure-pages` 读取到的 Pages 实际基础地址（包含在 GitHub 页面设置里配置的自定义域名，或默认的 `https://<用户>.github.io/<仓库名>/`）。

如果绑定自定义域名（例如 `pqc.example.com`），除了让构建产物包含 `CNAME` 外，还需要在你的 DNS 服务商处添加一条记录：

- 类型：`CNAME`
- 主机记录：`pqc`（按你的子域前缀填写）
- 记录值：`genesis-kaitian.github.io`

DNS 生效后，GitHub Pages 会自动签发 HTTPS 证书。

## 内容编写与导入规范

后续新增或替换讲次、资料页时遵循现有约定，可保持样式与全站检查一致：

- 讲次页 frontmatter 使用 `template: lesson.html`，正文保留唯一一级标题 `# 第 NN 讲　标题`，问题副标题用 `##`。
- 阶段导读放在各阶段的 `index.md`（自动获得 `stage-guide` 样式），讲次链接列表写成无序列表 `- [第 NN 讲　...](NN.md)`。
- 案例页命名为 `case.md`，frontmatter 加 `kind: case`（页脚相邻链接显示为「上一篇 / 下一篇」），内部小节标题使用 `##`。
- 其他延伸阅读页（收束、图解、附页、毕业作品）使用 `template: lesson.html`，如需页脚显示「篇」也可加 `kind: case`；所有要进侧边栏的页面需在 `mkdocs.yml` 的 `nav` 中列出。
- 从 Notion 导出原稿导入时，去掉顶部「阶段目录 · 全课导航 · 术语速查」菜单、读前提示末尾的「回看 [xx]」、「继续读 →」按钮行和底部翻页导航，保留「下一讲 / 阶段案例 / 下一阶段」等文字预告和「查读原文」链接；站内引用写成相对 `.md` 路径，外部原文链接原样保留。
- 若正文含作答填空用的连续下划线（如 `____`），写为转义形式 `\_\_\_\_`，避免被 Markdown 解析成加粗或斜体标记。
- 提交前运行 `.venv/bin/mkdocs build --strict`，确保没有断链、缺失锚点或构建警告。

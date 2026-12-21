# 文献本地化与 Zotero

在本机打开[全文索引](../data/localization/index.html)，筛选“重点文献”或“已有全文”。题名跳转到 DOI，本地 PDF 链接直接打开附件。[逐篇清单](../data/localization/inventory.csv)保留来源、页数、SHA-256 和已匹配的 Zotero key。索引汇合原 297 条候选与 7 条补充题录，同行评审材料和勘误单列。不能用记录总数代表正式纳入量。

## 取得全文

1. 公开获取的论文优先使用出版商开放链接、[PMC 开放数据](https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/)及机构仓储。自动下载只读取公开链接，不使用浏览器 Cookie。访问受限、返回网页或未识别出文章 DOI 都不算下载成功。
2. 学校订阅资源从[北航图书馆数据库导航](https://lib.buaa.edu.cn/db/)进入。校外按站点提示选择 CARSI、Shibboleth 或学校 VPN。在浏览器确认具体论文可以打开全文后，用 [Zotero Connector](https://www.zotero.org/download/) 从出版商文章页保存并检查附件。仅在 WoS 找到记录不能证明出版商提供了本文。浏览器登录不一定延续到桌面版的查找全文功能，见 [Zotero 访问说明](https://forums.zotero.org/discussion/103321/how-does-find-available-pdf-works)。
3. 已有题录时，将 PDF 附到对应条目，避免重复创建。保持 Zotero 桌面端运行，在项目目录执行下列命令，将个人库中 DOI 匹配的本地 PDF 复制到项目并刷新索引。此步骤按需执行，不在后台监控。

```bash
.venv/bin/python scripts/localize_papers.py --zotero
.venv/bin/python scripts/library_index.py
```

两个脚本均不写入 Zotero。首次运行会从 Crossref 获取尚未缓存的重点题录。要下载指定论文的开放链接，可以给第一个命令追加 `--oa` 和空格分隔的数字 paper_id。此参数只取原候选表内标为 OA 且有 HTTPS 来源的链接。没有直链的记录仍需查找开放存档或通过学校访问。

## 导入范围和版本

### 方式一：Zotero Web API v3 全自动增量同步（推荐）

执行下列命令（API Key 仅通过环境变量传入，不写入仓库或磁盘），可直接通过 Zotero 官方 REST API 将文献库增量同步到 `01-热电材料 -> 01E-P型碲化铋综述` 及 11 个有序子分类（按 DOI 自动去重，零云空间占用挂载本地 PDF 链接附件与 5 篇富文本精读笔记）：

```bash
ZOTERO_API_KEY="<你的API_Key>" .venv/bin/python scripts/sync_zotero_api.py --dry-run
ZOTERO_API_KEY="<你的API_Key>" .venv/bin/python scripts/sync_zotero_api.py
```

### 方式二：Zotero RDF 分级导入包（离线导入，保留多级子分类、标签、本地 PDF 与阅读笔记）

执行下列命令，可在 `data/localization/zotero_export/` 生成标准 Zotero RDF 导入包（[01E-P型碲化铋综述.rdf](../data/localization/zotero_export/01E-P型碲化铋综述.rdf) 及相对路径 PDF 符号链接目录 `files/`）：

```bash
.venv/bin/python scripts/export_zotero_rdf.py
```

脚本仅以只读临时副本比对本机 `~/Zotero/zotero.sqlite`，自动跳过库中已存在的 DOI，绝不直接写入 Zotero 数据库，完全兼容 Zotero Cloud Sync。

在 Zotero 桌面端导入步骤：
1. 点击 **文件 -> 导入... -> 一个文件（BibTeX、RIS、Zotero RDF 等）**，选择 `data/localization/zotero_export/01E-P型碲化铋综述.rdf`。
2. 保持勾选 **将导入的分类和条目放入新分类**（将自动创建名为 `01E-P型碲化铋综述` 的总分类，并挂载 11 个有序子分类）。
3. 附件方式按需选择：**将文件复制到 Zotero 存储文件夹**（独立且可云同步，36 篇 PDF 约 162 MB）或 **链接到原始位置**（不占云空间，导入后请保留 `data/localization/zotero_export/files/` 与 `data/raw/pdfs/`）。
4. 导入完成后，将 `01E-P型碲化铋综述` 拖拽到已有文献的 `01-热电材料` 分类下，并可按需执行 `.venv/bin/python scripts/localize_papers.py --zotero && .venv/bin/python scripts/library_index.py` 回写 Zotero item key 到本机索引。

### 轻量备选：本机 RIS

[本机 RIS](../data/localization/BST_Zotero.ris)只含上次比对未命中的重点题录和已取得全文的文献。L1 字段指向本机 PDF 绝对路径，移动项目后应重新生成。建议在个人库“01-热电材料”下使用独立分类“01E-P型碲化铋综述”。导入属于单独的写操作，导入后需要重新比对，检查附件是否确实复制成功。重复导入相同 RIS 可能产生重复条目。

原始文件都在 `data/raw/pdfs/`。含“作者稿”“机构存档稿”“扫描版”的文件按题名、作者及来源核对，校验记录见本机 `data/localization/version_checks.json`，引用页码须按实际版本复核。其余文件按 PDF 前两页或期刊文章末页 DOI 匹配。全文可读与实验数据已核实分开记录。项目不自动更改科研数据库中的复核状态。

PDF、下载日志、个人库映射和生成的本地索引不提交 Git。

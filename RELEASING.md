# Git、PR 与发布

以下命令基于现有仓库历史，并保留原有文件。v2 在 `feature/v2-multi-renderer` 开发。只有验证通过、PR 合并后才在 main 打正式 tag；标签触发测试及打包发布。

## 在原仓库新建分支

```powershell
git clone https://github.com/XT-42/data-visualization-skill.git
cd data-visualization-skill
git switch -c feature/v2-multi-renderer
# 将 v2 交付内容应用到此 checkout，或使用交付的分支 bundle
cd chart-library-skill
python -m pip install -e ".[data,html,dev]"
python -m pytest tests/test_core.py tests/test_excel_backend.py tests/test_html_backend.py tests/test_legacy_regressions.py tests/test_public_api.py tests/test_review_regressions.py -q
python tests/test_all.py
python scripts/validate_formats.py --out tests/artifacts/formats
cd ..
git add chart-library-skill .github .gitattributes README.md RELEASING.md VERSION CHANGELOG.md IMPLEMENTATION_STATUS.md
git commit -m "feat: add editable Excel and multi-format rendering for all 40 charts"
git push -u origin feature/v2-multi-renderer
gh pr create --base main --head feature/v2-multi-renderer --title "v2.0.0: Excel-first rendering for all 40 charts" --body-file PR_BODY.md
```

交付包提供已修改的完整源码；若已使用现成 feature checkout，不重复创建分支或覆盖文件。`PR_BODY.md` 是本次验证结果对应的 PR 正文，可在交付目录中找到。

## 审查并合并后发布

```powershell
git switch main
git pull --ff-only origin main
git tag -a v2.0.0 -m "Data Visualization Skill v2.0.0"
git push origin v2.0.0
```

`.github/workflows/release.yml` 检查 VERSION 与 tag 一致、tag 指向 main 历史、测试与格式矩阵通过，然后发布 `chart-library-skill-v2.0.0.zip` 及 SHA256。不要改写已发布 tag。重复运行同一 tag 的流程会更新其相同命名附件，不强制推送 Git 历史。

## 验证与环境边界

本地运行结果见 skill 内 validation。GitHub Actions 的结果需以远端运行状态为准，不能把本地通过描述为远端 CI 已通过。Windows Excel 的可选验收需要额外安装 pywin32；它不属于核心或 CI 依赖：

```powershell
python scripts/check_excel_client.py tests/artifacts/formats validation/excel_client_results.json
```

该脚本启动独立隐藏 Excel 实例，仅打开生成的工作簿，重算后关闭且不保存。WPS 与浏览器交互验收仍需在对应可用环境完成。

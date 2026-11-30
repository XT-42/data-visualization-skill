# Data Visualization Skill · 图表可视化

包含 37 种 BCG 风格参数化 Python 图表模板、示例数据、PNG/SVG 示例和复刻对比资料。

## 开始使用

```bash
git clone https://github.com/XT-42/data-visualization-skill.git
cd data-visualization-skill/chart-library-skill
pip install -r requirements.txt
python scripts/render_examples.py
```

- [技能说明与安装](chart-library-skill/README.md)
- [Agent 技能入口](chart-library-skill/SKILL.md)
- [图表目录与参数](chart-library-skill/catalog.md)
- [图表清单](图表清单.md)
- [差异与待改进](差异与待改进.md)
- [复刻对比图片](复刻对比/)

将 `chart-library-skill` 目录注册到 Agent 的技能加载器即可使用。

## 验证

```bash
cd chart-library-skill
python tests/test_all.py
```

覆盖 37 种图表，每种使用原始数据及 3 组随机数据，共 148 次渲染。

## 许可与来源

模板代码采用 [MIT 许可证](chart-library-skill/LICENSE)。示例数据和报告资料的来源与权利说明见原技能文档及许可证。

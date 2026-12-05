# v2.1.0 新 Skill 发布验证

来源：用户提供的 `D:\qwork\skill\可视化v1` 快照，2026-12-05。发布路径为 chart-dna-viz，Skill内部协议版本1.0.0，仓库版本2.1.0。

发布前重新生成42张图的PNG/HTML/XLSX共126个文件；scripts/verify_release.py严格检查42份DNA Schema、图片完整性、HTML SVG内容、工作簿回读以及native声明对应的Excel图表部件。原tests/test_regression.py另行运行。远端CI执行相同的新包检查，并保留旧40图包的CI。

原文件夹的C24使用0–1.30坐标轴承载0–100百分数，生成高度近20万像素的PNG。发布副本将其修正为0–130，并使用显示尺寸KPI标记；原样例与扰动样例已重新生成。D盘原文件未修改。

Excel分级按源catalog保留：17 native、15 partial、10 unsupported；unsupported仅提供数据表，不能当作可编辑原生图。旧40图包继续独立提供原生/单元格近似能力。

检查通过不等于逐像素视觉相同、WPS客户端兼容或所有交互均经真实浏览器验收。源quality_report的主观视觉评分为estimated，pixel-diff为untested；这些评分不是本轮独立质量测量结果。

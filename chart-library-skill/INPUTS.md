# 自有数据输入与映射

JSON/dict 使用每图的嵌套 schema；CSV、DataFrame 和 Excel 使用显式列映射。读取 Excel 的首行作为表头，须非空且不重名；默认使用第一个 Sheet，也可指定 `sheet`。所有输入均只读，输出路径必须不同。

## 简单表

```python
from chartlib import render
render('c13', 'sales.xlsx', mapping={
    'sheet': '收入明细',
    'items': {'label': '部门', 'value': '收入'}
}, path='out/sales.xlsx')
```

CSV 和 DataFrame 使用同样映射，省略 sheet。CLI 将映射存成 JSON 后用 `--mapping mapping.json`。

## 多 Sheet

```python
mapping = {'tables': {
    'nodes': {'sheet':'节点', 'fields':{
        'label':'名称', 'x':'X', 'y':'Y', 'cagr':'增速', 'inflow':'流入'}},
    'flows': {'sheet':'流向', 'fields':{
        'from':'起点', 'to':'终点', 'value':'数值'}}
}, 'constants': {'inflow_unit':'bn'}}
render('c23', 'flows.xlsx', mapping=mapping, path='out/flows.xlsx')
```

分组字段须一致，流向引用已存在的节点名称。表格空值只允许进入 spec 声明 nullable 的指标；布局坐标不能空缺。

## 长表分组为嵌套数据

例如列为「组、构成、数值」，输出成熟度堆叠图：

```python
mapping = {
    'root':'groups', 'group_by':{'name':'组'},
    'children':{'segments':{
        'fields':{'label':'构成','value':'数值'}
    }}
}
render('c18', 'maturity.csv', mapping=mapping, path='out/maturity.xlsx')
```

`group_by` 的字段形成父对象，`fields` 形成当前层字段，`children` 递归产生子数组。存在多个根表时，使用 `tables` 包装各根映射。`constants` 可提供单位、标题字段、阶段列表等不来自行记录的 schema 字段。

## 数值和公式

只有声明为 numeric 的字段才将数字字符串转成数字，原始展示文本保持字符串。NaN 转为缺失，Infinity 拒绝；布尔值不作为数字。百分数按各图定义传入，不自动把 0.25 改为 25。`None` 与 0 含义不同。使用占比归一化的图显式按非负权重处理。

Excel 公式输入必须已有保存缓存；无缓存时返回单元格位置并要求在 Excel/WPS 重算保存。本库不执行公式。输出中的派生公式在客户端重算，openpyxl 的 `data_only=True` 不能代替计算。

输出工作簿再次使用时，优先调用 `refresh_workbook`，不要把含多个规范化事实表的文件当成原始 schema 自动猜测。结构性增删需从更新后的原始 JSON/CSV/Excel 重新生成。

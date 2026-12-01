"""Shared renderer contracts; no backend dependencies."""
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Column:
    key: str
    label: str
    dtype: str = 'string'
    unit: Optional[str] = None

@dataclass
class DataTable:
    key: str
    columns: list
    rows: list
    formulas: dict = field(default_factory=dict)
    source_paths: list = field(default_factory=list)
    cell_formulas: dict = field(default_factory=dict)

@dataclass
class PreparedChart:
    chart_id: str
    data: dict
    style: dict
    spec: dict
    tables: list
    views: list
    warnings: list = field(default_factory=list)

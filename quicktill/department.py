from . import td, ui
from .models import Department


def menu(func, title, allowall=False, exclude_archived=False):
    depts = td.s.query(Department)
    if exclude_archived:
        depts = depts.filter(Department.archived == False)
    depts = depts.order_by(Department.id).all()
    f = ui.tableformatter(' r l ')
    lines = [(f(d.id, d.description), func, (d.id,)) for d in depts]
    if allowall:
        lines.insert(0, ("All departments", func, (None,)))
    ui.menu(lines, title=title,
            blurb="Choose a department and press Cash/Enter.")

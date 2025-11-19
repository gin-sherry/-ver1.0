import sys
sys.path.insert(0, r'd:\code\计算物理\电场交互与可视化')
from core.field_calculator import FieldCalculator
from core.charge_objects import PointCharge

fc = FieldCalculator()
pc = PointCharge(1e-9, (0.0, 0.0))
fc.add_charge_object(pc)
X, Y, Ex, Ey = fc.calculate_field_grid((-1, 1), (-1, 1), resolution=5)
print('GRID', X.shape, Ex.shape)
print('Ex center sample:', Ex[2, 2])
print('DEV_RUN_OK')

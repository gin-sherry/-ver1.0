import sys
import os
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtCore import Qt

# Ensure project root in sys.path for local imports
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from visualization.canvas import ElectricFieldCanvas
from gui.object_panel import ObjectControlPanel

# Matplotlib FigureCanvas for external colorbar
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class MainWidget(QtWidgets.QWidget):
    """主要界面部件，包含画布和控制面板"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
    
    def _init_ui(self):
        # 使用QGridLayout而不是QHBoxLayout
        layout = QtWidgets.QGridLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # 创建画布并设置其在网格中占据更多空间
        self.canvas = ElectricFieldCanvas(self)
        layout.addWidget(self.canvas, 0, 0)
        
        # 创建控制面板容器
        control_container = QtWidgets.QFrame(self)
        control_container.setFrameStyle(QtWidgets.QFrame.StyledPanel)
        # 增加控制面板宽度以便 colorbar 的标签和刻度能完整显示
        control_container.setFixedWidth(340)
        control_container.setStyleSheet("""
            QFrame {
                background-color: #f5f5f5;
                border-left: 1px solid #dcdcdc;
            }
        """)

        # 为控制面板容器创建垂直布局
        container_layout = QtWidgets.QVBoxLayout(control_container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(0)

        # 创建独立的 colorbar canvas 并添加到控制容器顶部（增大尺寸以便显示数值刻度）
        colorbar_fig = Figure(figsize=(1.8, 3.5))
        self.colorbar_canvas = FigureCanvas(colorbar_fig)
        # 允许横向填满控制容器，增加高度与宽度以便数值刻度和标签显示完整
        self.colorbar_canvas.setFixedHeight(300)
        self.colorbar_canvas.setFixedWidth(300)
        self.colorbar_canvas.setSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        # 在 colorbar 画布上方显示一个 QLabel 用于显示 colorbar 的标题（更可靠，不会被裁剪）
        self.colorbar_label = QtWidgets.QLabel('', control_container)
        self.colorbar_label.setAlignment(QtCore.Qt.AlignCenter)
        self.colorbar_label.setWordWrap(True)
        self.colorbar_label.setFixedWidth(300)
        container_layout.addWidget(self.colorbar_label)
        container_layout.addWidget(self.colorbar_canvas)

        # 创建并添加控制面板（下面）
        self.control_panel = ObjectControlPanel(self, self.canvas)
        container_layout.addWidget(self.control_panel)

        # 将 colorbar canvas 注册到 renderer（如果可用）
        try:
            if hasattr(self.canvas, 'renderer'):
                self.canvas.renderer.external_colorbar_canvas = self.colorbar_canvas
                # 如果外部 colorbar label 存在，将其也注册，使 renderer 可以更新标题文本
                try:
                    self.canvas.renderer.external_colorbar_label = self.colorbar_label
                except Exception:
                    pass
        except Exception:
            pass
        
        # 将控制面板容器添加到主布局
        layout.addWidget(control_container, 0, 1)
        
        # 设置列伸缩因子
        layout.setColumnStretch(0, 1)  # 画布列可以伸缩
        layout.setColumnStretch(1, 0)  # 控制面板列固定宽度


class ElectricFieldMainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('电场可视化系统')
        
        # 创建主部件
        main_widget = MainWidget(self)
        self.setCentralWidget(main_widget)
        
        # 设置窗口属性
        self.setMinimumSize(1000, 600)
        self.resize(1200, 700)
        
        # 存储对画布和控制面板的引用
        self.canvas = main_widget.canvas
        self.control_panel = main_widget.control_panel


def main():
    app = QtWidgets.QApplication(sys.argv)
    w = ElectricFieldMainWindow()
    w.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
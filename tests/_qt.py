from PySide6.QtWidgets import QApplication, QMainWindow, QPlainTextEdit

app = QApplication()
window = QMainWindow()
window.setCentralWidget(QPlainTextEdit())   # 文字を書ける欄を1つ置く
window.show()
app.exec()

import sys
import math
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit


def count_digits(x, Delta, mode="narrow"):
    """Підрахунок кількості правильних значущих цифр."""
    if x == 0:
        return 0
    m = int(math.floor(math.log10(abs(x))))
    n = 1
    while True:
        if mode == "narrow":
            rhs = 0.5 * 10 ** (m - n + 1)
        else:
            rhs = 1.0 * 10 ** (m - n + 1)

        if Delta <= rhs:
            n += 1
        else:
            return n - 1


class ErrorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛР №1 – Теорія похибок (Варіант 2)")

        layout = QVBoxLayout()

        layout.addWidget(QLabel("1) Перше наближення (sqrt):"))
        self.x1_true = QLineEdit("73")   
        self.x1_approx = QLineEdit("8.54")
        layout.addWidget(QLabel("√n:"))
        layout.addWidget(self.x1_true)
        layout.addWidget(QLabel("наближене значення:"))
        layout.addWidget(self.x1_approx)

        layout.addWidget(QLabel("Друге наближення (дробове):"))
        self.frac_num = QLineEdit("7")
        self.frac_den = QLineEdit("15")
        self.x2_approx = QLineEdit("0.467")
        layout.addWidget(QLabel("чисельник:"))
        layout.addWidget(self.frac_num)
        layout.addWidget(QLabel("знаменник:"))
        layout.addWidget(self.frac_den)
        layout.addWidget(QLabel("наближене значення:"))
        layout.addWidget(self.x2_approx)

        layout.addWidget(QLabel("2a) Число ± Δ:"))
        self.x_a = QLineEdit("6.4257")
        self.Delta_a = QLineEdit("0.0024")
        layout.addWidget(self.x_a)
        layout.addWidget(self.Delta_a)

        layout.addWidget(QLabel("2b) Число і δ (%):"))
        self.x_b = QLineEdit("17.2834")
        self.delta_b = QLineEdit("0.3")
        layout.addWidget(self.x_b)
        layout.addWidget(self.delta_b)

        layout.addWidget(QLabel("3a) Число з усіма правильними цифрами (вузьке):"))
        self.x3a = QLineEdit("3.751")
        layout.addWidget(self.x3a)

        layout.addWidget(QLabel("3b) Число з усіма правильними цифрами (широке):"))
        self.x3b = QLineEdit("0.537")
        layout.addWidget(self.x3b)

        self.btn = QPushButton("Обчислити")
        self.btn.clicked.connect(self.calculate)
        layout.addWidget(self.btn)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def calculate(self):
        out = []

        n = float(self.x1_true.text())
        x1_true = math.sqrt(n)
        x1_approx = float(self.x1_approx.text())
        dx1 = abs(x1_approx - x1_true)
        delta1 = dx1 / abs(x1_approx)

        num = float(self.frac_num.text())
        den = float(self.frac_den.text())
        x2_true = num / den
        x2_approx = float(self.x2_approx.text())
        dx2 = abs(x2_approx - x2_true)
        delta2 = dx2 / abs(x2_approx)

        out.append("=== Завдання 1 ===")
        out.append(f"sqrt({n}) ≈ {x1_approx}: Δ={dx1:.6f}, δ={delta1:.6%}")
        out.append(f"{int(num)}/{int(den)} ≈ {x2_approx}: Δ={dx2:.6f}, δ={delta2:.6%}")
        out.append("Точніше: " + ("sqrt наближення" if delta1 < delta2 else "дробове наближення"))
        out.append("")

       
        x_a = float(self.x_a.text())
        Delta_a = float(self.Delta_a.text())
        n_narrow = count_digits(x_a, Delta_a, "narrow")
        n_wide = count_digits(x_a, Delta_a, "wide")

        out.append("=== Завдання 2a ===")
        out.append(f"x={x_a} ± {Delta_a}")
        out.append(f" У вузькому розумінні: n={n_narrow}")
        out.append(f" У широкому розумінні: n={n_wide}")
        out.append("")

        x_b = float(self.x_b.text())
        delta_percent = float(self.delta_b.text()) / 100
        Delta_b = x_b * delta_percent
        n_narrow_b = count_digits(x_b, Delta_b, "narrow")
        n_wide_b = count_digits(x_b, Delta_b, "wide")

        out.append("=== Завдання 2b ===")
        out.append(f"x={x_b}, δ={float(self.delta_b.text())}% → Δ={Delta_b:.6f}")
        out.append(f" У вузькому розумінні: n={n_narrow_b}")
        out.append(f" У широкому розумінні: n={n_wide_b}")
        out.append("")

       
        x3a = float(self.x3a.text())
        m1 = int(math.floor(math.log10(abs(x3a))))
        n1 = len(self.x3a.text().replace(".", "").replace("-", ""))
        Delta1 = 0.5 * 10 ** (m1 - n1 + 1)
        delta1 = Delta1 / x3a

        out.append("=== Завдання 3a ===")
        out.append(f"x={x3a}, Δ={Delta1}, δ={delta1:.6%}")
        out.append("")

    
        x3b = float(self.x3b.text())
        m2 = int(math.floor(math.log10(abs(x3b))))
        n2 = len(self.x3b.text().replace(".", "").replace("-", ""))
        Delta2 = 1 * 10 ** (m2 - n2 + 1)
        delta2 = Delta2 / x3b

        out.append("=== Завдання 3b ===")
        out.append(f"x={x3b}, Δ={Delta2}, δ={delta2:.6%}")

        self.result.setText("\n".join(out))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = ErrorApp()
    win.show()
    sys.exit(app.exec_())

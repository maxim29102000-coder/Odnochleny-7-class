from kivy.app import App
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup

BG = (0.95, 0.97, 1, 1)
CARD = (1, 1, 1, 1)
INK = (0.12, 0.15, 0.25, 1)
MUTED = (0.37, 0.41, 0.52, 1)
ACCENT = (0.31, 0.34, 0.82, 1)
GREEN = (0.08, 0.50, 0.34, 1)
RED = (0.75, 0.20, 0.27, 1)

LESSONS = [
    ("1. Что такое одночлен", [
        ("Определение", "Одночлен — произведение чисел, переменных и их степеней с натуральными показателями. Примеры: 5x, −3a²b, 7xy³."),
        ("Что не является одночленом", "Суммы и разности не являются одночленами: x + 2, a − b. Запись 3/x также не относится к одночленам стандартного вида."),
        ("Примеры", "Одночлены: 8; −4x; 2ab; 6x²y³. Не одночлены: x + y; 5a − 1; 2/x.")
    ]),
    ("2. Коэффициент и буквенная часть", [
        ("Коэффициент", "Числовой множитель называется коэффициентом. В −7a²b коэффициент равен −7."),
        ("Буквенная часть", "В −7a²b буквенная часть — a²b."),
        ("Невидимая единица", "x = 1x, поэтому коэффициент равен 1. А −x = −1x, коэффициент равен −1."),
        ("Ноль", "0·x² = 0. Степень нулевого одночлена в школьных заданиях обычно не определяют.")
    ]),
    ("3. Степень одночлена", [
        ("Главное правило", "Степень одночлена с ненулевым коэффициентом — сумма показателей степеней всех переменных."),
        ("Пример", "У 4a²b³ степень равна 2 + 3 = 5."),
        ("Ещё пример", "У −9x⁴y степень равна 4 + 1 = 5. У числа 12 степень равна 0."),
        ("Ловушка", "Коэффициент не входит в степень: у 100m³ степень 3, а не 100 и не 103.")
    ]),
    ("4. Стандартный вид", [
        ("Как привести", "Перемножь числовые множители и объедини одинаковые переменные, складывая их показатели."),
        ("Пример", "3a · 2a²b = (3·2)·(a·a²)·b = 6a³b."),
        ("Ещё пример", "−2x · 4xy² = −8x²y²."),
        ("Запись", "Обычно сначала пишут коэффициент, затем переменные: 6a³b.")
    ]),
    ("5. Умножение одночленов", [
        ("Правило", "Коэффициенты перемножаем. Показатели одинаковых букв складываем. Разные буквы записываем рядом."),
        ("Пример 1", "2x³ · 5x² = (2·5)·x⁽³⁺²⁾ = 10x⁵."),
        ("Пример 2", "−3a²b · 2ab⁴ = −6a³b⁵."),
        ("Знаки", "Плюс на плюс = плюс; минус на плюс = минус; минус на минус = плюс.")
    ]),
    ("6. Возведение в степень", [
        ("Правило", "В степень возводим коэффициент и каждую переменную. Показатели букв умножаем на внешнюю степень."),
        ("Пример 1", "(2x³)² = 2²·x⁽³·²⁾ = 4x⁶."),
        ("Пример 2", "(−3ab²)³ = (−3)³·a³·b⁶ = −27a³b⁶."),
        ("Важно", "(2x)² = 4x², а не 2x². Не забудь возвести коэффициент.")
    ]),
    ("7. Деление одночленов", [
        ("Правило", "Коэффициенты делим, показатели одинаковых переменных вычитаем. Делитель не должен быть равен нулю."),
        ("Пример 1", "12x⁵ : 3x² = 4x³."),
        ("Пример 2", "−18a⁴b³ : 6a²b = −3a²b²."),
        ("Нулевой показатель", "x³ : x³ = 1 при x ≠ 0. Переменную с нулевым показателем не записываем.")
    ])
]

ERRORS = [
    ("Сложил коэффициенты вместо умножения", "2x · 3x = 6x², а не 5x². Коэффициенты умножаем, показатели одинаковых букв складываем."),
    ("Забыл возвести коэффициент", "(3a)² = 9a², а не 3a². В степень возводится вся скобка."),
    ("Не учёл показатель буквы", "a² · a⁴ = a⁶. При умножении степеней с одинаковым основанием показатели складываются."),
    ("Перепутал умножение и деление", "При умножении показатели складываем, при делении вычитаем: x²·x³=x⁵, x⁵:x²=x³."),
    ("Потерял минус", "(−2x)·3x = −6x²; (−2x)·(−3x) = +6x²."),
    ("Сложил разные буквенные части", "3a и 3b нельзя объединить в 6ab. Это разные одночлены."),
    ("Неправильно нашёл степень", "У 5a²b³ степень 2+3=5. Коэффициент 5 не прибавляется."),
    ("Не привёл к стандартному виду", "4b·2a = 8ab. Числа перемножаем, буквы записываем вместе.")
]

QUIZ = [
    ("Что является одночленом?", ["x + 3", "−4a²b", "a − b"], 1, "Одночлен — произведение, а не сумма или разность."),
    ("Коэффициент −8x³y равен…", ["8", "−8", "3"], 1, "Коэффициент включает знак: −8."),
    ("Степень 7a²b⁴ равна…", ["4", "6", "7"], 1, "2 + 4 = 6."),
    ("3x² · 4x³ = …", ["7x⁵", "12x⁶", "12x⁵"], 2, "3·4=12, 2+3=5. Ответ: 12x⁵."),
    ("(−2a)³ = …", ["−6a³", "−8a³", "8a³"], 1, "(−2)³ = −8."),
    ("15m⁶ : 3m² = …", ["5m⁴", "12m⁴", "5m³"], 0, "15:3=5, 6−2=4."),
    ("2a · 3a²b = …", ["5a³b", "6a³b", "6a²b"], 1, "2·3=6, a¹·a²=a³."),
    ("Степень 11x⁵ равна…", ["11", "5", "16"], 1, "Коэффициент не учитываем. Степень равна 5.")
]

def label(text, size=16, color=INK, height=None, bold=False):
    w = Label(text=text, size_hint_y=None, height=height or dp( max(48, 24 + 24*text.count("\n")) ),
              color=color, font_size=sp(size), bold=bold, halign="left", valign="middle")
    w.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0]-dp(8), None)))
    return w

def sp(value):
    from kivy.metrics import sp as kivy_sp
    return kivy_sp(value)

class BaseScreen(Screen):
    def shell(self, title):
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(10))
        root.add_widget(label(title, 23, ACCENT, dp(42), True))
        scroll = ScrollView(do_scroll_x=False)
        self.content = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter("height"))
        scroll.add_widget(self.content)
        root.add_widget(scroll)
        self.add_widget(root)
        return self.content

    def card(self, heading, body, accent=ACCENT):
        box = BoxLayout(orientation="vertical", size_hint_y=None, padding=dp(13), spacing=dp(6))
        box.bind(minimum_height=box.setter("height"))
        box.add_widget(label(heading, 17, accent, dp(32), True))
        body_label = Label(text=body, color=INK, font_size=sp(15), size_hint_y=None,
                           halign="left", valign="top")
        body_label.bind(width=lambda inst, w: setattr(inst, "text_size", (w-dp(10), None)))
        body_label.bind(texture_size=lambda inst, size: setattr(inst, "height", size[1]+dp(8)))
        box.add_widget(body_label)
        from kivy.graphics import Color, RoundedRectangle
        with box.canvas.before:
            Color(*CARD)
            rect = RoundedRectangle(pos=box.pos, size=box.size, radius=[dp(14)])
        box.bind(pos=lambda inst, val: setattr(rect, "pos", val),
                 size=lambda inst, val: setattr(rect, "size", val))
        self.content.add_widget(box)

class HomeScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        c = self.shell("ОДНОЧЛЕНЫ · 7 КЛАСС")
        c.add_widget(label("Понятная обучалка по алгебре. Изучай темы, разбирай ошибки и проверяй себя.", 16, MUTED, dp(85)))
        for title, screen in [("📚 Уроки и примеры", "lessons"), ("⚠️ Типичные ошибки", "errors"),
                              ("🎯 Проверочный тест", "quiz"), ("📌 Краткая шпаргалка", "cheat")]:
            b = Button(text=title, size_hint_y=None, height=dp(58), background_normal="",
                       background_color=ACCENT, color=(1,1,1,1), font_size=sp(17))
            b.bind(on_release=lambda inst, s=screen: setattr(self.manager, "current", s))
            c.add_widget(b)
        c.add_widget(label("Работает без интернета после установки.", 13, MUTED, dp(40)))

class LessonsScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        c = self.shell("УРОКИ")
        for title, blocks in LESSONS:
            self.card(title, "\n\n".join(h + "\n" + t for h,t in blocks))
        back_button(c, self.manager)

class ErrorsScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        c = self.shell("ТИПИЧНЫЕ ОШИБКИ")
        for title, body in ERRORS:
            self.card("⚠ " + title, body, RED)
        self.card("Как проверить решение", "1. Проверь знаки коэффициентов.\n2. При умножении сложи показатели одинаковых букв.\n3. При делении вычти показатели.\n4. При возведении в степень умножь показатели на внешнюю степень.\n5. Перемножь коэффициенты отдельно.", GREEN)
        back_button(c, self.manager)

class QuizScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        self.vars = []
        self.feedback = []
        c = self.shell("ПРОВЕРОЧНЫЙ ТЕСТ")
        c.add_widget(label("Выбери один ответ в каждом задании, затем нажми «Проверить».", 14, MUTED, dp(55)))
        for i, (q, opts, correct, explain) in enumerate(QUIZ):
            self.card(f"{i+1}. {q}", "")
            group = GridLayout(cols=1, size_hint_y=None, spacing=dp(3))
            group.bind(minimum_height=group.setter("height"))
            from kivy.uix.togglebutton import ToggleButton
            var = {"choice": -1}
            self.vars.append(var)
            for j, option in enumerate(opts):
                b = ToggleButton(text=option, group=f"q{i}", size_hint_y=None, height=dp(43),
                                 background_normal="", background_color=(0.91,0.92,0.98,1),
                                 color=INK, font_size=sp(15))
                b.bind(on_release=lambda inst, v=var, n=j: v.update(choice=n))
                group.add_widget(b)
            c.add_widget(group)
            fb = label("", 13, MUTED, dp(38))
            c.add_widget(fb)
            self.feedback.append(fb)
        check = Button(text="Проверить ответы", size_hint_y=None, height=dp(52),
                       background_normal="", background_color=ACCENT, color=(1,1,1,1))
        check.bind(on_release=self.check)
        c.add_widget(check)
        back_button(c, self.manager)

    def check(self, *_):
        score = 0
        for i, (q, opts, correct, explain) in enumerate(QUIZ):
            choice = self.vars[i]["choice"]
            if choice == correct:
                score += 1
                self.feedback[i].text = "Верно! " + explain
                self.feedback[i].color = GREEN
            elif choice == -1:
                self.feedback[i].text = "Ответ не выбран. " + explain
                self.feedback[i].color = RED
            else:
                self.feedback[i].text = "Ошибка. " + explain
                self.feedback[i].color = RED
        result = f"Результат: {score} из {len(QUIZ)}"
        if score == len(QUIZ):
            result += " — отлично! 🎉"
        elif score >= 5:
            result += " — хорошо! Повтори ошибки."
        else:
            result += " — повтори уроки и попробуй снова."
        Popup(title="Итог теста", content=label(result, 17, INK, dp(100)),
              size_hint=(.88, .3)).open()

class CheatScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        c = self.shell("ШПАРГАЛКА")
        facts = [
            ("Коэффициент", "Числовой множитель. У −6x²y коэффициент −6."),
            ("Степень одночлена", "Сложи показатели всех переменных: 3a²b⁵ имеет степень 2+5=7."),
            ("Умножение", "Коэффициенты умножаем, показатели одинаковых букв складываем: 2x³·4x²=8x⁵."),
            ("Деление", "Коэффициенты делим, показатели одинаковых букв вычитаем: 12a⁵:3a²=4a³."),
            ("Степень степени", "Возводим коэффициент в степень, показатели букв умножаем: (2x³)²=4x⁶."),
            ("Знаки", "(+)·(+)=+; (−)·(+) = −; (−)·(−)=+."),
            ("План решения", "1. Отдельно работай с числами. 2. Отдельно с буквами. 3. Примени правило показателей. 4. Запиши ответ аккуратно.")
        ]
        for h,t in facts:
            self.card(h,t)
        back_button(c, self.manager)

def back_button(container, manager):
    b = Button(text="← На главную", size_hint_y=None, height=dp(48),
               background_normal="", background_color=(0.88,0.89,0.98,1), color=INK)
    b.bind(on_release=lambda *_: setattr(manager, "current", "home"))
    container.add_widget(b)

class OdnochlenyApp(App):
    def build(self):
        Window.clearcolor = BG
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(LessonsScreen(name="lessons"))
        sm.add_widget(ErrorsScreen(name="errors"))
        sm.add_widget(QuizScreen(name="quiz"))
        sm.add_widget(CheatScreen(name="cheat"))
        return sm

if __name__ == "__main__":
    OdnochlenyApp().run()

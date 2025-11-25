import tkinter as tk
import tkinter.ttk as ttk
import time
class Quizapp:
    def __init__(self):
        self.root = tk.Tk()
        self.style = ttk.Style()
        self.style.theme_use('vista')
        self.root.title("Quiz de Lógica Proposicional")
        self.start_time = None
        self.score = 0
        self.grade = 0
        self.current_question = 0
        self.questions = [
            {
                "Question": "O resultado da fórmula: (P ^ Q) → (¬P ^ Q) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 1
            },
            {
                "Question": "O resultado da fórmula:((P → ¬P) ↔ ¬P) V Q é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "O resultado da fórmula: (P → Q) ↔ (¬Q → ¬P) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "O resultado da fórmula:(P ^ (P ↔ Q)) → ((P V Q) ^ Q) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "O resultado da fórmula: ¬(P V ¬Q) ↔ (¬P ^ Q) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "O resultado da fórmula: P → ((Q → R) → ((P → R) → (P → R))) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "O resultado da fórmula: (P ^ Q) → ((R ^ ¬P) → (S ^ Q))) é",
                "Options": ["Tautologia", "Factível", "Contraditória"],
                "Correct": 0
            },
            {
                "Question": "Qual o é a tradução da proposição: Se estou em Juiz de Fora, então estou em Minas Gerais. ",
                "Options": ["¬P → Q", "P ↔ Q", "Q → P", " P → Q"],
                "Correct": 3
            },
            {
                "Question": "Qual o é a tradução da proposição: Se João estuda e não está cansado, então ele será aprovado",
                "Options": ["(P V ¬Q) → R", "(P ^ ¬Q) → R", "(P → ¬Q) → R", "(¬P V ¬Q) → R"],
                "Correct": 1
            },
            {
                "Question": "Qual o é a tradução da proposição: Se está chovendo ou está nublado,"
                            "então Maria leva o gauarda-chuva",
                "Options": ["(P V Q) ↔ R", "(P ^ ¬Q) → R", "(P V Q) → R", "(¬P V ¬Q) → R"],
                "Correct": 2
            }
        ]
        self.setup_ui()
        self.show_question()
        self.stopwatch()

    def setup_ui(self):
        self.root.geometry("500x500")
        self.question_label = ttk.Label(self.root, text="", font=("Arial", 16))
        self.question_label.pack(pady=60)
        self.options_frame = tk.Frame(self.root)
        self.options_frame.pack(pady=60)
        self.style.configure("Quiz.TButton", font=("Arial", 16), padding=10)
        self.grade_label = ttk.Label(self.root, text="Pontos: 0", font=("Arial", 16))
        self.grade_label.pack(pady=20)
        self.score_label = ttk.Label(self.root, text="Recorde: 0", font=("Arial", 16))
        self.score_label.pack(pady=20)

    def show_question(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        question = self.questions[self.current_question]
        self.question_label.config(text=question["Question"])

        for i, option in enumerate(question["Options"]):
            btn = ttk.Button(self.options_frame, text=option, command=lambda idx=i: self.check_answer(idx), width=20)
            btn.pack(pady=5)
            btn.configure(style="Quiz.TButton")

    def stopwatch(self):
        self.start_time = time.time()
    def check_answer(self, selected_idx):
        elapsed = time.time() - self.start_time
        if elapsed <= 75:
            points = 20
        elif elapsed <= 150:
            points = 10
        else:
            points = 5
        correct_idx = self.questions[self.current_question]["Correct"]
        if selected_idx == correct_idx:
            self.grade += 1
            self.score += points
            print("Correto!")
        else:
            print("Errado!")

        self.grade_label.config(text=f"Pontos: {self.grade}")
        self.score_label.config(text=f"Recorde: {self.score}")
        #Restart stopwatch
        self.start_time = time.time()
        self.next_question()

    def next_question(self):
        self.current_question += 1
        if self.current_question < len(self.questions):
            self.show_question()
        else:
            self.show_results()

    def show_results(self):
        self.question_label.config(text="Quiz concluído!")
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        result = tk.Label(self.options_frame, text=f"Pontos: {self.grade}/{len(self.questions)}",font= 16)
        result.pack(pady=20)

    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    app = Quizapp()
    app.run()

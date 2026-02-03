import tkinter as tk
from quiz_brain import QuizBrain
from functools import partial

THEME_COLOR = "#375362"
FONT = ("Arial", 20, "italic")

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = tk.Tk()
        self.window.title("Quizzler")

        self.window.config(bg=THEME_COLOR, padx=20, pady=20)

        # score label
        self.label = tk.Label(text=f"Score: {0}")
        self.label.config(foreground="white", bg=THEME_COLOR, padx=20, pady=20)
        self.label.grid(row=0, column=1)

        # question frame
        self.canvas = tk.Canvas(width=400, height=350)

        self.question_text = self.canvas.create_text(200, 175, fill=THEME_COLOR,
                                                    width=380, 
                                                    text="Question Placeholder", 
                                                    font=FONT)
        self.canvas.config(bg="white")
        self.canvas.grid(row=1, column=0, columnspan=2, padx=20, pady=20)

        # buttons
        true_img = tk.PhotoImage(file="./images/true.png")
        self.true_btn = tk.Button(image=true_img, highlightthickness=0, 
                                  border=0, bg=THEME_COLOR, command=partial(self.check_player_answer, "True"))
        self.true_btn.grid(row=2, column=0, padx=20, pady=20)

        false_img = tk.PhotoImage(file="./images/false.png")
        self.false_btn = tk.Button(image=false_img, highlightthickness=0, 
                                   border=0, bg=THEME_COLOR, command=partial(self.check_player_answer, "False"))
        self.false_btn.grid(row=2, column=1, padx=20, pady=20)

        self.get_next_question()
        # self.check_player_answer()

        self.window.mainloop()

    def get_next_question(self):
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.question_text, text=q_text)

    def check_player_answer(self, answer: str):
        is_right = self.quiz.check_answer(answer)
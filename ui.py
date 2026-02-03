import tkinter as tk
from quiz_brain import QuizBrain
from functools import partial

THEME_COLOR = "#375362"
S_FONT = ("Arial", 10, "bold")
Q_FONT = ("Arial", 20, "italic")

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.score = 0
        self.window = tk.Tk()
        self.window.title("Quizzler")

        self.window.config(bg=THEME_COLOR, padx=20, pady=20)

        # score label
        self.score_label = tk.Label(text=f"Score: {self.score}", font=S_FONT)
        self.score_label.config(foreground="white", bg=THEME_COLOR, padx=20, pady=20)
        self.score_label.grid(row=0, column=1)

        # question frame
        self.canvas = tk.Canvas(width=400, height=350)

        self.question_text = self.canvas.create_text(200, 175, fill=THEME_COLOR,
                                                    width=380, 
                                                    text="Question Placeholder", 
                                                    font=Q_FONT)
        self.canvas.config(bg="white", border=0, highlightthickness=0)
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

        self.timer_id = None

        self.window.mainloop()

    def provide_feedback(self, result: bool):

        self.canvas.itemconfig(self.question_text, fill="white")

        self.canvas.config(bg="green" if result else "red")
        self.score_label.config(text=f"Score: {self.score}")

        self.timer_id = self.window.after(300, self.reset_canvas_bg)

    def get_next_question(self):
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.show_quiz_results()

    def check_player_answer(self, answer: str):
        is_right = self.quiz.check_answer(answer)
        self.update_score(is_right)
        self.provide_feedback(is_right)

    def update_score(self, is_right: bool):
        if is_right:
            self.score += 1

    def show_quiz_results(self):
        self.canvas.itemconfig(self.question_text, text=f"End of Quiz\nScore: {self.score}")
        self.disable_buttons()
        
    def reset_canvas_bg(self):
        self.canvas.config(bg="white")
        self.canvas.itemconfig(self.question_text, fill=THEME_COLOR)

        self.get_next_question()
        self.cancel_timer()

    def cancel_timer(self):
        if self.timer_id is not None:
            self.window.after_cancel(self.timer_id)
            self.timer_id = None

    def disable_buttons(self):
        self.true_btn.config(state="disable")
        self.false_btn.config(state="disable")

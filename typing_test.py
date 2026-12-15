import customtkinter as ctk
import typing_logic
import results_window
import time
import timer


class TypingTest:

    def __init__(self,root):

        self.root = root

        self.timer = timer.Timer(self.root,self.update_timer)        

        self.text = typing_logic.load_text()

        self.create_widgets()

    def create_widgets(self):

        self.root.title("Typing Speed Test...")
        self.root.geometry("900x600")
        self.root.resizable(False,False)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.head = ctk.CTkLabel(self.root,
                                 text="WELCOME !!! TO SPEED TYPING TEST <3 ",
                                 font = ("Arial",30,"bold")
                                )
        self.head.pack(padx=30,pady=30)

        self.stats = ctk.CTkFrame(self.root,
                                  fg_color="transparent"
                                  )
        self.stats.pack(padx=15,pady=15)

        self.wpm_label = ctk.CTkLabel(self.stats,
                                      text="WPM\n0",
                                      font=("Arial",22,"bold"),
                                      width=200,
                                      height=90,
                                      fg_color="#252525",
                                      corner_radius=12
                                      )
        self.wpm_label.pack(side="left",padx=15)

        self.accuracy_label = ctk.CTkLabel(self.stats,
                                      text="ACCURACY\n0%",
                                      font=("Arial",22,"bold"),
                                      width=200,
                                      height=90,
                                      fg_color="#252525",
                                      corner_radius=12
                                      )
        self.accuracy_label.pack(side="left",padx=15)

        self.time_label = ctk.CTkLabel(self.stats,
                                      text="TIME\n00:00",
                                      font=("Arial",22,"bold"),
                                      width=200,
                                      height=90,
                                      fg_color="#252525",
                                      corner_radius=12
                                      )
        self.time_label.pack(side="left",padx=15)

        self.target_display = ctk.CTkTextbox(self.root,
                                      font=("Arial",18),
                                      width=750,
                                      height=120,
                                      wrap="word",
                                      corner_radius=12
                                      )
        self.target_display.pack(pady=20)

        self.target_display.tag_config("correct",foreground="#22C55E")

        self.target_display.tag_config("incorrect",foreground="#EF4444")

        self.target_display.tag_config("pending",foreground="#A1A1AA")

        self.target_display.insert("1.0",self.text)

        self.target_display.configure(state="disabled")

        self.typing_box = ctk.CTkTextbox(self.root,
                                      font=("Arial",18),
                                      width=750,
                                      height=120,
                                      wrap="word",
                                      corner_radius=12
                                      )
        self.typing_box.pack(pady=10)
        self.typing_box.configure(state="disabled")

        self.button_frame = ctk.CTkFrame(self.root,
                                         fg_color="transparent"
                                         )
        self.button_frame.pack(pady=20)

        self.start_button = ctk.CTkButton(self.button_frame,
                                          text="START",
                                          width=150,
                                          height=40,
                                          command=self.start_test
                                          )
        self.start_button.pack(side="left",padx=10)

        self.restart_button = ctk.CTkButton(self.button_frame,
                                          text="RESTART",
                                          width=150,
                                          height=40,
                                          command=self.restart_test
                                          )
        self.restart_button.pack(side="left",padx=10)

        self.exit_button = ctk.CTkButton(self.button_frame,
                                          text="EXIT",
                                          width=150,
                                          height=40,
                                          fg_color="#B22222",
                                          hover_color="#8B0000",
                                          command=self.root.destroy
                                          )
        self.exit_button.pack(side="left",padx=10)

        self.typing_box.bind("<KeyRelease>",self.stats_hilight,add="+")

        self.typing_box.bind("<Return>", lambda event : "break")

    def update_stats(self):

        typed = self.typing_box.get("1.0","end-1c")

        elasped_time = self.timer.get_elapsed_time()

        wpm, accuracy = typing_logic.calculate_status(typed,self.text,elasped_time)

        self.wpm_label.configure(text=f"WPM\n{wpm}")

        self.accuracy_label.configure(text=f"ACCURACY\n{accuracy}%")

        return wpm, accuracy

    def update_timer(self,elasped_time):

        elasped = int(elasped_time)

        minutes = elasped // 60
        seconds = elasped % 60

        self.time_label.configure(text=f"TIME\n{minutes:02d}:{seconds:02d}")

        self.update_stats()


    def start_test(self):

        if self.timer.running:
            return

        self.typing_box.configure(state="normal")
        self.typing_box.focus()

        self.timer.start()

    def stop_timer(self):

        self.timer.stop()

    def stats_hilight(self,event=None):

        typed = self.typing_box.get("1.0","end-1c")

        if len(typed) > len(self.text):

            self.typing_box.delete(f"1.0 + {len(self.text)} chars","end-1c")

            typed = self.typing_box.get("1.0", "end-1c")

        self.target_display.tag_remove("correct","1.0","end")

        self.target_display.tag_remove("incorrect","1.0","end")

        self.target_display.tag_remove("pending","1.0","end")

        results = typing_logic.compare_char(typed,self.text)

        for i,results in enumerate(results):

            start =f"1.0 + {i} chars"
            end = f"1.0 + {i+1} chars"

            self.target_display.tag_add(results, start, end)

        for i in range(len(typed), len(self.text)):

            start =f"1.0 + {i} chars"
            end = f"1.0 + {i+1} chars"

            self.target_display.tag_add("pending", start, end)

        if self.timer.running:
            self.update_stats()

        if len(typed) == len(self.text) and self.timer.running:
            self.finish_test()

    def restart_test(self):

        self.start_time = None

        self.wpm_label.configure(text="WPM\n0")
        self.accuracy_label.configure(text="ACCURACY\n0%")
        self.time_label.configure(text="TIME\n00:00")

        self.start_button.configure(state="normal")

        self.text = typing_logic.load_text()

        self.target_display.configure(state="normal")
        self.target_display.delete("1.0","end")
        self.target_display.insert("1.0", self.text)
        self.target_display.configure(state="disabled")

        self.typing_box.configure(state="normal")
        self.typing_box.delete("1.0","end")
        self.typing_box.configure(state="disabled")

        self.stats_hilight()


    def finish_test(self):

        elapsed_time = int(self.timer.get_elapsed_time())

        final_wpm, final_accuracy = self.update_stats()

        self.stop_timer()

        self.typing_box.configure(state="disabled")
        self.start_button.configure(state="disabled")

        results_window.show_results(self.root,final_wpm,final_accuracy,elapsed_time)

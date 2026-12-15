import customtkinter as ctk

def show_results(root,wpm,accuracy,elasped_time):

    result_window = ctk.CTkToplevel(root)

    result_window.title("RESULTS !!!")
    result_window.geometry("400x400")
    result_window.resizable(False,False)

    result_window.transient(root)
    result_window.grab_set()

    head = ctk.CTkLabel(result_window,
                        text="TEST COMPLETED",
                        font=("Arial",30,"italic")
                        )
    head.pack(pady=20)

    results_lable = ctk.CTkLabel(result_window,
                                 text=f"WPM : {wpm} \n\n"
                                 f"ACCURACY : {accuracy} \n\n"
                                 f"TIME : {elasped_time //60 : 02d}:{elasped_time % 60 : 02d}",
                                 font=("Arial",26,"bold")
                                 )
    results_lable.pack(pady=15)

    def try_again():

        result_window.destroy()

    close = ctk.CTkButton(result_window,
                          text="TRY AGAIN",
                          width=150,
                          command=try_again
                          )
    close.pack(pady=15)
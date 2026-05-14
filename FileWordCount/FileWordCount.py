import tkinter as tk
from tkinter import filedialog
from operator import itemgetter

g_filepath = ""


def read_word(file):
    ch = 'a'
    word = ""
    while ch.isalpha():
        ch = file.read(1);
        word = word + ch

    if word != "" and ch != '':
        return word[:-1]
    else: 
        if word != "" and ch == '':
            return word
        else:
            """ A way to show the end of file """
            return ":::"


def word_count():
    dict_words = {}
    with open(g_filepath, "r") as file:
        while True:
            str_word = read_word(file)
            if str_word == ":::":
                break
            if str_word == "":
                continue
            dict_words.setdefault(str_word, 0)
            dict_words[str_word] += 1
        return dict_words
         
def print_top3():
    words = word_count()
    words = dict(sorted(words.items(), key=itemgetter(1), reverse=True)[:3])
    label_file_name.set("Top 3 frwquent words are: \r\n" + str(words))     

def file_search():
    global g_filepath;
    g_filepath = tk.filedialog.askopenfilename(initialdir = "/",
											  title = "Select a File",
											  filetypes = (("all files",
															"*.*"),
															("Text files",
															"*.txt*")))

    label_file_name.set("The file choosen is: \r\n" + g_filepath)


root = tk.Tk()
root.geometry("325x250")
root.winfo_height = 100
root.title("Main Page")
root.configure(background="#C8E9F2")

frame = tk.Frame(root, pady=10, background="#C8E9F2")
frame.pack();

label_file_name = tk.StringVar()
label_for_file_name = tk.Label(frame, textvariable=label_file_name)
label_for_file_name.configure(background="#C8E9F2")
label_for_file_name.configure(font=("Arial", 14))
label_for_file_name.pack()

choose_file_button = tk.Button(frame,
                          text = "Choose file",
						  command=file_search,
                          anchor="center",
                          bd=3,
                          cursor="hand2",
                          disabledforeground="gray",
                          font=("Arial", 14),
                          height=2,
                          justify="center",
                          padx=10,
                          pady=5,
                          width=15,
                          wraplength=100,
                          background="gold")
choose_file_button.pack()

get_top3_button = tk.Button(frame,
                          text = "Get 3 most frequent words",
						  command=print_top3,
                          anchor="center",
                          bd=3,
                          cursor="hand2",
                          disabledforeground="gray",
                          font=("Arial", 14),
                          height=2,
                          justify="center",
                          padx=10,
                          pady=5,
                          width=15,
                          wraplength=100,
                          background="gold")
get_top3_button.pack()

root.mainloop()
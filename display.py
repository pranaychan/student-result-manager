import tkinter as tk
import psycopg2
import os
from dotenv import load_dotenv

class StudentResult:
    def __init__(self):
        self.root = tk.Tk()
        self.root.minsize(200, 100)

        load_dotenv()
        password = os.getenv("DB_PASSWORD")

        self.connection = psycopg2.connect(database="postgres", user="postgres", password=password, host="localhost", port=5432)
        self.cursor = self.connection.cursor()

        self.name=''
        self.maths = -1
        self.english = -1
        self.science = -1

        self.label = tk.Label(self.root, text="Student Result Manager", font=("Arial", 14))
        self.label.pack(padx=10, pady=25)

        self.textbox0 = tk.Entry(self.root)
        self.textbox0.insert(0, "Name")
        self.textbox0.bind("<Return>", self.validate_name)
        self.textbox0.pack(padx=15, pady=15)

        self.label0 = tk.Label(self.root, text="Student name")
        self.label0.pack(padx=5, pady=5)

        self.textbox1 = tk.Entry(self.root)
        self.textbox1.insert(0, "Maths marks")
        self.textbox1.bind("<Return>", self.show_scores)
        self.textbox1.pack(padx=15, pady=15)

        self.label1 = tk.Label(self.root, text="Maths marks")
        self.label1.pack(padx=5, pady=5)

        self.textbox2 = tk.Entry(self.root)
        self.textbox2.insert(0, "English marks")
        self.textbox2.bind("<Return>", self.show_scores)
        self.textbox2.pack(padx=15, pady=15)

        self.label2 = tk.Label(self.root, text="English marks")
        self.label2.pack(padx=5, pady=5)

        self.textbox3 = tk.Entry(self.root)
        self.textbox3.insert(0, "Science marks")
        self.textbox3.bind("<Return>", self.show_scores)
        self.textbox3.pack(padx=15, pady=15)

        self.label3 = tk.Label(self.root, text="Science marks")
        self.label3.pack(padx=5, pady=5)

        self.button = tk.Button(self.root, text="Submit", command=self.submit_scores)
        self.button.pack(padx=15, pady=15)

        self.root.mainloop()

    def validate_name(self, event):
         name = event.widget.get()
         if len(name) < 4 or len(name) > 255:
              raise ValueError("Number is outside bounds")
         else:
              self.label0.config(text=f"Name: {name}")
                  
    def show_scores(self, event):
        value = int(event.widget.get())
        if value < 0 or value > 100:
                raise ValueError("Number is outside bounds")
        if event.widget == self.textbox1:
            self.label1.config(text=f"Maths marks: {value}")
        elif event.widget == self.textbox2:
            self.label2.config(text=f"English marks: {value}")
        else:
            self.label3.config(text=f"Science marks: {value}")

    def submit_scores(self):
        name = self.textbox0.get()
        maths = int(self.textbox1.get())
        english = int(self.textbox2.get())
        science = int(self.textbox3.get())

        result = maths>=40 and english>=40 and science>=40
        
        self.cursor.execute(
            """
            INSERT INTO student (name, maths, english, science, result)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (name, maths, english, science, result)
        )
        self.connection.commit()        
        
student = StudentResult()

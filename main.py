import tkinter as tk
from typing import Literal


def main():
    root = tk.Tk()
    root.title("Spotlight Search")

    # Remove the title bar (top bar)
    root.overrideredirect(True)

    # Set window size
    width = 800
    height = 200

    # Get screen dimensions
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Calculate position to be 30% above center (adjust this value as needed)
    x = (screen_width - width) // 2
    y = (screen_height - height) // 3  # Using //3 instead of //2 positions it higher

    root.geometry(f"{width}x{height}+{x}+{y}")

    userTextBox = tk.Entry(root, width=550, bg="#000000", fg="#FFFFFF")
    userTextBox.place(relheight=0.15, relx=0, rely=0)

    # Force the text to start at the top left
    userTextBox.insert(0, "")
    userTextBox.focus_set()

    def search(event) -> Literal["None"]:
        print("Searching for:")
        return "None"
        # Add your search logic here
    userTextBox.bind("<Return>", search)
    root.mainloop()


if __name__ == "__main__":
    main()

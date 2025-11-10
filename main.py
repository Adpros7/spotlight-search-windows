import tkinter as tk


def main():
    root = tk.Tk()
    root.title("Spotlight Search")

    # Remove the title bar (top bar)
    root.overrideredirect(True)

    # Set window size
    width = 550
    height = 100

    # Get screen dimensions
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Calculate position to be 30% above center (adjust this value as needed)
    x = (screen_width - width) // 2
    y = (screen_height - height) // 3  # Using //3 instead of //2 positions it higher

    root.geometry(f"{width}x{height}+{x}+{y}")

    root.mainloop()


if __name__ == "__main__":
    main()

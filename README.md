# lazyTree

A simple, terminal-based file explorer built with Python and Textual.

## Features

*   Interactive directory tree view.
*   Lazy loading for fast navigation.

## How to Run (From Source)

These instructions explain how to run the application directly from the project folder.

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd lazyTree
    ```

2.  **Create the virtual environment:**
    ```bash
    # Make sure you have uv installed (pip install uv)
    uv venv
    ```

3.  **Install dependencies:**
    ```bash
    # This uses the pip inside the new .venv to install dependencies
   uv  .venv/bin/pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python lazytree.py
    ```

5.  **Quit the application:**
    Press 'q'.

---

## How to Install (System-Wide Command)

These instructions explain how to make `lazytree` available as a command everywhere on your system.

1.  **Navigate to the project directory:**
    ```bash
    cd lazyTree
    ```

2.  **Make the script executable:**
    ```bash
    chmod +x lazytree.py
    ```

3.  **Create a symbolic link:**
    This command links the script to a directory in your PATH. We previously added `$HOME/.local/bin` to your PATH.
    ```bash
    ln -s "$(pwd)/lazytree.py" "$HOME/.local/bin/lazytree"
    ```

4.  **Run from anywhere:**
    Open a new terminal (to ensure the PATH is updated) and run the command:
    ```bash
    lazytree
    ```

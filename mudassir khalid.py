class TextEditor:
    def _init_(self):
        self.text = ""
        # The undo_stack keeps track of previous text states
        self.undo_stack = []

    def write(self, new_text):
        """Adds new text to the current document and saves the state."""
        # Save the current state BEFORE modifying it
        self.undo_stack.append(self.text)
        self.text += new_text
        print(f"Typed: '{new_text}' -> Current Text: \"{self.text}\"")

    def undo(self):
        """Reverts the text to the last saved state."""
        if len(self.undo_stack) > 0:
            # Pop the last state and make it the current text
            self.text = self.undo_stack.pop()
            print(f"Action: [Undo] -> Current Text: \"{self.text}\"")
        else:
            print("Action: [Undo] -> Nothing to undo!")

    def show_document(self):
        """Displays the current text."""
        print(f"\nFinal Document Output: \"{self.text}\"\n")


# --- LIVE DEMO EXECUTION ---
if _name_ == "_main_":
    print("--- Starting Text Editor Demo ---")
    editor = TextEditor()

    # User starts typing
    editor.write("Hello ")
    editor.write("World! ")
    editor.write("This is a test.")
    
    # User makes a mistake and wants to undo the last sentence
    editor.undo()
    
    # User decides to undo one more time
    editor.undo()
    
    # User types something else
    editor.write("Everyone!")
    
    # Show final results
    editor.show_document()
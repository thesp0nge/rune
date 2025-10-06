import os


class Analyser:
    def __init__(self, target_path):
        self.target_path = target_path

    def run(self):
        print("🔍 Searching for files to analyse...")
        if os.path.isfile(self.target_path):
            self._analyse_file(self.target_path)
        elif os.path.isdir(self.target_path):
            for root, _, files in os.walk(self.target_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    self._analyse_file(file_path)

    def _analyse_file(self, file_path):
        if file_path.endswith(".java"):
            print(f"  > Found Java file: {file_path}")
            # Qui avverrà l'analisi del singolo file

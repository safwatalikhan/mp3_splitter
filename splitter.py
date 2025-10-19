import sys
import os
import subprocess
import shutil
from pydub import AudioSegment
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QSlider, QFileDialog, QMessageBox, QHBoxLayout
from PyQt5.QtCore import Qt

STEMS = ["drums", "bass", "guitar", "piano", "vocals", "other"]

class StemMixer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stem Mixer - Demucs 6 Stem")
        self.resize(400, 500)

        self.stem_volumes = {stem: 100 for stem in STEMS}
        self.stem_audio = {}
        self.stems_dir = None

        layout = QVBoxLayout()

        # Load file button
        self.load_btn = QPushButton("Load Audio File")
        self.load_btn.clicked.connect(self.load_audio)
        layout.addWidget(self.load_btn)

        # Sliders for each stem
        self.sliders = {}
        for stem in STEMS:
            layout.addWidget(QLabel(stem.capitalize()))
            slider = QSlider(Qt.Horizontal)
            slider.setMinimum(0)
            slider.setMaximum(200)  # up to +100% volume
            slider.setValue(100)    # default 100%
            slider.valueChanged.connect(lambda value, s=stem: self.set_volume(s, value))
            layout.addWidget(slider)
            self.sliders[stem] = slider

        # Save button
        save_btn = QPushButton("Save Mixed Audio")
        save_btn.clicked.connect(self.save_mix)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def load_audio(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Audio File", "", "Audio Files (*.mp3 *.wav *.flac)")
        if not file_path:
            return

        # Run Demucs
        QMessageBox.information(self, "Processing", "Separating stems with Demucs...\nThis may take a while.")
        self.stems_dir = self.run_demucs(file_path)
        
        # Load separated stems
        for stem in STEMS:
            stem_file = os.path.join(self.stems_dir, f"{stem}.wav")
            if os.path.exists(stem_file):
                self.stem_audio[stem] = AudioSegment.from_wav(stem_file)

        QMessageBox.information(self, "Done", "Stems loaded! Adjust sliders to mix.")

    def run_demucs(self, file_path):
        if not shutil.which("demucs"):
            QMessageBox.critical(self, "Error", "Demucs not installed. Run: pip install demucs")
            return None
        subprocess.run(["demucs", "-n", "htdemucs_6s", file_path], check=True)
        song_name = os.path.splitext(os.path.basename(file_path))[0]
        return os.path.join("separated", "htdemucs_6s", song_name)

    def set_volume(self, stem, value):
        self.stem_volumes[stem] = value

    def save_mix(self):
        if not self.stem_audio:
            QMessageBox.warning(self, "Error", "No stems loaded.")
            return

        # Apply volumes and mix
        mixed = None
        for stem, audio in self.stem_audio.items():
            adjusted = audio + (self.stem_volumes[stem] - 100)  # volume adjustment
            mixed = adjusted if mixed is None else mixed.overlay(adjusted)

        save_path, _ = QFileDialog.getSaveFileName(self, "Save Mixed Audio", "", "WAV Files (*.wav)")
        if save_path:
            mixed.export(save_path, format="wav")
            QMessageBox.information(self, "Saved", f"Mixed audio saved to {save_path}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StemMixer()
    window.show()
    sys.exit(app.exec_())


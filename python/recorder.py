import sounddevice as sd
import soundfile as sf

class AudioRecorder:

    def __init__(self):

        self.fs = 16000

        self.channels = 1

        self.frames = []

        self.stream = None

    def callback(self, indata, frames, time, status):

        self.frames.append(indata.copy())

    def start(self, filename):

        self.filename = filename

        self.frames = []

        self.stream = sd.InputStream(

            samplerate=self.fs,

            channels=self.channels,

            callback=self.callback

        )

        self.stream.start()

        print("Recording Started")

    def stop(self):

        self.stream.stop()

        self.stream.close()

        import numpy as np

        audio = np.concatenate(self.frames, axis=0)

        sf.write(

            self.filename,

            audio,

            self.fs
        )

        print("Recording Saved:", self.filename)
import serial


class SerialListener:

    def __init__(self, port, baud):

        self.serial = serial.Serial(

            port,

            baud,

            timeout=1
        )

        print(f"Connected to {port}")

    def read_line(self):

        try:

            line = self.serial.readline()

            return line.decode(

                "utf-8",

                errors="ignore"

            ).strip()

        except Exception:

            return ""
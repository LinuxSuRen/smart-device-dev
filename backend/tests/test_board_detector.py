import unittest
from types import SimpleNamespace
from unittest.mock import patch

from board_detector import detect_boards


class DetectBoardsTests(unittest.TestCase):
    def detect(self, description, vid, pid):
        port = SimpleNamespace(
            device="/dev/cu.usbserial-1420",
            description=description,
            manufacturer="USB-Serial",
            serial_number=None,
            hwid="USB VID:PID",
            vid=vid,
            pid=pid,
        )
        with patch("board_detector.serial.tools.list_ports.comports", return_value=[port]):
            return detect_boards()[0]

    def test_ch340_is_not_misidentified_as_an_arduino_board(self):
        board = self.detect("USB-SERIAL CH340", 0x1A86, 0x7523)

        self.assertEqual(board["board_name"], "USB Serial Device")
        self.assertIsNone(board["mcu"])

    def test_cp210x_is_not_misidentified_as_an_esp32(self):
        board = self.detect("CP210x USB to UART Bridge", 0x10C4, 0xEA60)

        self.assertEqual(board["board_name"], "USB Serial Device")
        self.assertIsNone(board["mcu"])

    def test_generic_usb_serial_description_is_not_left_unidentified(self):
        board = self.detect("USB Serial", 0x1A86, 0x7523)

        self.assertEqual(board["board_name"], "USB Serial Device")
        self.assertIsNone(board["mcu"])

    def test_explicit_esp8266_description_identifies_the_board(self):
        board = self.detect("NodeMCU ESP8266", None, None)

        self.assertEqual(board["board_name"], "NodeMCU (ESP8266)")
        self.assertEqual(board["mcu"], "ESP8266")


if __name__ == "__main__":
    unittest.main()

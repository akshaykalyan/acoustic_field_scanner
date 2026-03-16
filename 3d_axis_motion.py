## Written By Akshay Kalyan
## akshaykalyan2307@gmail.com
## akshaykalyan.net
import serial
import re
from time import sleep

ser = serial.Serial('COM3', 250000)

sleep(2)
print(ser.read_all())
MOVE = "G0"
HOME = "G28"
POSITION = "M114 R"
current_pos = [0, 0, 0]


def decode_coordinates(s):
    a = s.split(" ")
    a.remove("Count")
    t = []
    for x in a:
        t.append(x.split(":")[1])
    r = {
        "cor": [
            float(t[0]),
            float(t[1]),
            float(t[2]),
        ],
        "count": [
            int(t[4]),
            int(t[5]),
            int(t[6]),
        ]
    }
    return r


def encode_move_coordinates(x, y, z):
    return f"{MOVE} X{str(x)} Y{str(y)} Z{str(z)}\r\n".encode()


def find_coordinates(s):
    y = re.findall(r'X:.+Count.+\n', s)
    if y:
        return y[-1].strip("\n")
    else:
        return False


def encode_binary(s):
    return f"{s}\r\n".encode()


def send_pos_command():
    ser.write(encode_binary(POSITION))


def home():
    ser.write(encode_binary(HOME))
    t = ''
    c = ''
    send_pos_command()
    while c != [0, 0, 0]:
        t += ser.read_all().decode("utf-8")
        c = find_coordinates(t)
        if c:
            d = decode_coordinates(c)
            current_pos[0] = d['cor'][0]
            current_pos[1] = d['cor'][1]
            current_pos[2] = d['cor'][2]
            c = current_pos

    ser.flush()
    ser.read_all()


def move(x, y, z):
    command = encode_move_coordinates(x, y, z)

    ser.write(command)

    t = ''
    c = [0, 0, 0]
    send_pos_command()

    while c != [x, y, z]:
        t += ser.read_all().decode("utf-8")
        # t += ser.read_all().decode("utf-8")
        c = find_coordinates(t)
        if c:
            d = decode_coordinates(c)
            current_pos[0] = int(d['cor'][0])
            current_pos[1] = int(d['cor'][1])
            current_pos[2] = int(d['cor'][2])
            c = current_pos
    ser.write(f'M400 \r\n'.encode())

move(100, 100, 100)

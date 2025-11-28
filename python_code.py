from flask import Flask, request
import serial
import time
app = Flask(__name__)
arduino = serial.Serial('COM59', 9600) 
time.sleep(1) 
@app.route('/led', methods=['GET'])
def control_led():
    action = request.args.get('action')
    print("Received from n8n:", action)
    if action == 'on':
        arduino.write(b'1')
        time.sleep(0.5) 
        return 'LED turned on'
    elif action == 'off':
        arduino.write(b'0')
        time.sleep(0.5) 
        return 'LED turned off'
    else:
        return 'Invalid action'
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5678)
